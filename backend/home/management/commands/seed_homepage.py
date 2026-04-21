"""
Management command: seed_homepage

Reads content.json from the frontend and creates/updates the Wagtail
HomePage with all 15 sections so the admin is pre-populated and ready
to edit immediately.

Usage:
    python manage.py seed_homepage --settings=mysite.settings.dev
"""
import json
import uuid
from pathlib import Path

from django.core.management.base import BaseCommand
from wagtail.models import Page, Site


CONTENT_JSON_PATH = (
    Path(__file__).resolve().parents[4]  # Furze-farmhouse root
    / "frontend" / "src" / "data" / "content.json"
)


def uid():
    """Generate a random UUID string for Wagtail block IDs."""
    return str(uuid.uuid4())


def item(value):
    """Wrap a value as a Wagtail ListBlock item (requires unique id)."""
    return {"type": "item", "id": uid(), "value": value}


def block(block_type, value):
    """Wrap a value as a top-level StreamField block (requires unique id)."""
    return {"type": block_type, "id": uid(), "value": value}


def cta_val(c):
    return {"label": c.get("label", ""), "href": c.get("href", "#"), "style": c.get("style", "outline-dark")}


def ctas(cta_list, default_style="outline-dark"):
    return [
        item({
            "label": c.get("label", ""),
            "href": c.get("href", "#"),
            "style": c.get("style", default_style),
        })
        for c in (cta_list or [])
        if c.get("label")
    ]


class Command(BaseCommand):
    help = "Seed the Wagtail HomePage with data from frontend/src/data/content.json"

    def handle(self, *args, **options):
        # ── Load content.json ─────────────────────────────────────────────
        if not CONTENT_JSON_PATH.exists():
            self.stderr.write(f"content.json not found at {CONTENT_JSON_PATH}")
            return
        with open(CONTENT_JSON_PATH, encoding="utf-8") as f:
            content = json.load(f)

        sections = content.get("sections", [])
        self.stdout.write(f"Loaded {len(sections)} sections from content.json")

        # ── Get or create HomePage ────────────────────────────────────────
        from home.models import HomePage
        root_page = Page.objects.filter(depth=1).first()
        if not root_page:
            self.stderr.write("No root page found!")
            return

        existing = HomePage.objects.first()
        if existing:
            home = existing
            self.stdout.write(f"Found existing HomePage (id={home.id}), updating...")
        else:
            home = HomePage(title="Home", slug="home")
            root_page.add_child(instance=home)
            self.stdout.write("Created new HomePage")

        # ── Build StreamField body ────────────────────────────────────────
        stream_data = []
        for section in sections:
            stype = section.get("type", "")
            handler = SECTION_HANDLERS.get(stype)
            if handler:
                blk = handler(section)
                if blk:
                    stream_data.append(blk)
            else:
                self.stdout.write(f"  [WARN] No handler for section type '{stype}' - skipped")

        self.stdout.write(f"Built {len(stream_data)} blocks")

        # ── Save via revision so it is published ───────────────────────────
        home.body = json.dumps(stream_data)
        revision = home.save_revision()
        revision.publish()
        home.refresh_from_db()

        # ── Ensure a default site points to this HomePage ─────────────────
        if not Site.objects.filter(is_default_site=True).exists():
            Site.objects.create(
                hostname="localhost",
                port=8000,
                root_page=home,
                is_default_site=True,
                site_name="Furze Farmhouse",
            )
            self.stdout.write("Created default Site pointing to HomePage")

        self.stdout.write(self.style.SUCCESS(
            f"[OK] Done! HomePage id={home.id} populated with {len(stream_data)} blocks."
        ))
        self.stdout.write("Open http://localhost:8000/admin/ and navigate to the HomePage to edit.")


# ─────────────────────────────────────────────────────────────────
# Per-section handlers
# Each returns a top-level stream block dict.
# ─────────────────────────────────────────────────────────────────

def handle_hero(s):
    return block("hero", {
        "heading": s.get("heading", ""),
        "body": s.get("body", ""),
        "image": None,
        "ctas": ctas(s.get("ctas", []), "outline-white"),
    })


def handle_feature_list(s):
    items_data = []
    for row in s.get("items", []):
        items_data.append(item({
            "tag": row.get("tag", ""),
            "heading": row.get("heading", ""),
            "body": row.get("body", ""),
            "image": None,
            "ctas": ctas(row.get("ctas", []), "outline-dark"),
        }))
    return block("feature_list", {"items": items_data})


def handle_split_feature_bg(s):
    if s.get("imagePosition", "right") == "left":
        # Family block
        stats_data = [
            item({"value": st.get("value", ""), "label": st.get("label", "")})
            for st in s.get("stats", [])
        ]
        return block("family", {
            "tag": s.get("tag", ""),
            "heading": s.get("heading", ""),
            "body": s.get("body", ""),
            "stats": stats_data,
            "image": None,
            "ctas": ctas(s.get("ctas", []), "text-arrow-dark"),
        })
    else:
        # Retreat block
        sub_feats = [
            item({
                "icon": sf.get("icon", ""),
                "label": sf.get("label", ""),
                "description": sf.get("description", ""),
            })
            for sf in s.get("subFeatures", [])
        ]
        return block("retreat", {
            "tag": s.get("tag", ""),
            "heading": s.get("heading", ""),
            "body": s.get("body", ""),
            "sub_features": sub_feats,
            "image": None,
            "ctas": ctas(s.get("ctas", []), "outline-dark"),
        })


def handle_steps_grid(s):
    steps_data = [
        item({
            "number": st.get("number", ""),
            "heading": st.get("heading", ""),
            "subline": st.get("subline", ""),
            "image": None,
            "cta_label": st.get("cta", {}).get("label", "Learn More"),
            "cta_href": st.get("cta", {}).get("href", "#learn-more"),
        })
        for st in s.get("steps", [])
    ]
    return block("steps_grid", {
        "tag": s.get("tag", ""),
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "steps": steps_data,
    })


def handle_amenities_grid(s):
    amenities_data = []
    for a in s.get("amenities", []):
        cta_raw = a.get("cta") or {}
        amenities_data.append(item({
            "icon": a.get("icon", ""),
            "heading": a.get("heading", ""),
            "body": a.get("body", ""),
            "note": a.get("note", ""),
            "cta": {
                "label": cta_raw.get("label", ""),
                "href": cta_raw.get("href", "#"),
                "style": cta_raw.get("style", "outline-white"),
            },
        }))
    fc = s.get("footerCta") or {}
    return block("amenities_grid", {
        "tag": s.get("tag", ""),
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "amenities": amenities_data,
        "footer_cta": {
            "label": fc.get("label", ""),
            "href": fc.get("href", "#"),
            "style": fc.get("style", "text-arrow-white"),
        },
    })


def handle_cards_grid(s):
    cards_data = [
        item({"heading": c.get("heading", ""), "body": c.get("body", ""), "image": None})
        for c in s.get("cards", [])
    ]
    fc = s.get("footerCta") or {}
    return block("cards_grid", {
        "tag": s.get("tag", ""),
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "cards": cards_data,
        "footer_cta": {
            "label": fc.get("label", ""),
            "href": fc.get("href", "#"),
            "style": fc.get("style", "outline-dark"),
        },
    })


def handle_hosting_split(s):
    accordion_data = [
        item({"heading": a.get("heading", ""), "body": a.get("body", "")})
        for a in s.get("accordionItems", [])
    ]
    return block("hosting_split", {
        "tag": s.get("tag", ""),
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "image": None,
        "ctas": ctas(s.get("ctas", []), "outline-white"),
        "accordion_items": accordion_data,
    })


def handle_escape_split(s):
    list_items_data = [
        item({"heading": li.get("heading", ""), "body": li.get("body", "")})
        for li in s.get("listItems", [])
    ]
    return block("escape_split", {
        "tag": s.get("tag", ""),
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "image": None,
        "ctas": ctas(s.get("ctas", []), "outline-dark"),
        "list_items": list_items_data,
    })


def handle_stats_grid(s):
    stats_data = [
        item({
            "value": st.get("value", ""),
            "label": st.get("label", ""),
            "description": st.get("description", ""),
        })
        for st in s.get("stats", [])
    ]
    cta_raw = s.get("cta") or {}
    return block("stats_grid", {
        "tag": s.get("tag", ""),
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "stats": stats_data,
        "cta": {
            "label": cta_raw.get("label", ""),
            "href": cta_raw.get("href", "#"),
            "style": cta_raw.get("style", "outline-white"),
        },
    })


def handle_place_split(s):
    locations_data = [
        item({
            "name": loc.get("name", ""),
            "address": loc.get("address", ""),
            "link_label": loc.get("linkLabel", ""),
            "link_href": loc.get("linkHref", "#"),
        })
        for loc in s.get("locations", [])
    ]
    return block("place_split", {
        "tag": s.get("tag", ""),
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "locations": locations_data,
        "image": None,
    })


def handle_faq_accordion(s):
    faq_items = [
        item({
            "question": q.get("question", ""),
            "answer": q.get("answer", ""),
            "default_open": bool(q.get("defaultOpen", False)),
        })
        for q in s.get("items", [])
    ]
    fc = s.get("footerCta") or {}
    cta_raw = fc.get("cta") or {}
    return block("faq_accordion", {
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "items": faq_items,
        "footer_heading": fc.get("heading", ""),
        "footer_body": fc.get("body", ""),
        "footer_cta": {
            "label": cta_raw.get("label", ""),
            "href": cta_raw.get("href", "#"),
            "style": cta_raw.get("style", "primary-blue"),
        },
    })


def handle_cta_hero(s):
    return block("cta_hero", {
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "image": None,
        "ctas": ctas(s.get("ctas", []), "primary-blue"),
    })


def handle_contact_split(s):
    contact_items_data = []
    for ci in s.get("contactItems", []):
        cta_raw = ci.get("cta") or {}
        contact_items_data.append(item({
            "icon": ci.get("icon", ""),
            "label": ci.get("label", ""),
            "sub": ci.get("sub", ""),
            "value": ci.get("value", ""),
            "href": ci.get("href", ""),
            "cta_label": cta_raw.get("label", ""),
            "cta_href": cta_raw.get("href", ""),
            "cta_style": cta_raw.get("style", "outline-white"),
        }))
    map_data = s.get("map") or {}
    return block("contact_split", {
        "tag": s.get("tag", ""),
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "contact_items": contact_items_data,
        "map_embed_url": map_data.get("embedUrl", ""),
        "map_alt": map_data.get("alt", "Map"),
    })


def handle_newsletter(s):
    return block("newsletter", {
        "heading": s.get("heading", ""),
        "subtitle": s.get("subtitle", ""),
        "input_placeholder": s.get("inputPlaceholder", "Enter your email"),
        "submit_label": s.get("submitLabel", "Sign up"),
        "disclaimer": s.get("disclaimer", ""),
    })


SECTION_HANDLERS = {
    "hero": handle_hero,
    "feature-list": handle_feature_list,
    "split-feature-bg": handle_split_feature_bg,
    "steps-grid": handle_steps_grid,
    "amenities-grid": handle_amenities_grid,
    "cards-grid": handle_cards_grid,
    "hosting-split": handle_hosting_split,
    "escape-split": handle_escape_split,
    "stats-grid": handle_stats_grid,
    "place-split": handle_place_split,
    "faq-accordion": handle_faq_accordion,
    "cta-hero": handle_cta_hero,
    "contact-split": handle_contact_split,
    "newsletter": handle_newsletter,
}
