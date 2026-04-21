from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from wagtail.images.models import Image

from .models import HomePage


# ─────────────────────────────────────────────────────────────────
# IMAGE HELPER
# ─────────────────────────────────────────────────────────────────

def get_image_data(image_obj, request=None):
    """
    Convert a Wagtail Image object to a plain dict with a full URL.
    Returns None if image_obj is falsy.
    """
    if not image_obj:
        return None
    try:
        rendition = image_obj.get_rendition("original")
        url = rendition.url
        # Make the URL absolute so the frontend can load it cross-origin
        if request and not url.startswith("http"):
            url = request.build_absolute_uri(url)
        return {
            "src": url,
            "alt": image_obj.title,
            "width": rendition.width,
            "height": rendition.height,
        }
    except Exception as e:
        print(f"[api] image rendition error: {e}")
        return {"src": "", "alt": getattr(image_obj, "title", "")}


# ─────────────────────────────────────────────────────────────────
# BLOCK SERIALISERS  (one per block type)
# ─────────────────────────────────────────────────────────────────

def serialize_cta(cta):
    if not cta:
        return None
    return {
        "label": cta.get("label", ""),
        "href": cta.get("href", "#"),
        "style": cta.get("style", "outline-dark"),
    }


def serialize_ctas(cta_list):
    return [serialize_cta(c) for c in (cta_list or [])]


def serialize_hero(value, request):
    return {
        "type": "hero",
        "heading": value.get("heading", ""),
        "body": value.get("body", ""),
        "image": get_image_data(value.get("image"), request),
        "ctas": serialize_ctas(value.get("ctas", [])),
    }


def serialize_feature_list(value, request):
    items = []
    for item in value.get("items", []):
        items.append({
            "tag": item.get("tag", ""),
            "heading": item.get("heading", ""),
            "body": item.get("body", ""),
            "image": get_image_data(item.get("image"), request),
            "ctas": serialize_ctas(item.get("ctas", [])),
        })
    return {
        "type": "feature-list",
        "items": items,
    }


def serialize_retreat(value, request):
    sub_features = []
    for sf in value.get("sub_features", []):
        sub_features.append({
            "icon": sf.get("icon", ""),
            "label": sf.get("label", ""),
            "description": sf.get("description", ""),
        })
    return {
        "type": "split-feature-bg",
        "background": "light-blue",
        "imagePosition": "right",
        "tag": value.get("tag", ""),
        "heading": value.get("heading", ""),
        "body": value.get("body", ""),
        "subFeatures": sub_features,
        "image": get_image_data(value.get("image"), request),
        "ctas": serialize_ctas(value.get("ctas", [])),
    }


def serialize_steps_grid(value, request):
    steps = []
    for step in value.get("steps", []):
        steps.append({
            "number": step.get("number", ""),
            "heading": step.get("heading", ""),
            "subline": step.get("subline", ""),
            "image": get_image_data(step.get("image"), request),
            "cta": {
                "label": step.get("cta_label", "Learn More"),
                "href": step.get("cta_href", "#learn-more"),
            },
        })
    return {
        "type": "steps-grid",
        "background": "white",
        "tag": value.get("tag", ""),
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "steps": steps,
    }


def serialize_amenities_grid(value, request):
    amenities = []
    for a in value.get("amenities", []):
        cta_raw = a.get("cta")
        cta = None
        if cta_raw and cta_raw.get("label"):
            cta = {
                "label": cta_raw.get("label", ""),
                "href": cta_raw.get("href", "#"),
                "style": cta_raw.get("style", "outline-white"),
            }
        amenities.append({
            "icon": a.get("icon", ""),
            "heading": a.get("heading", ""),
            "body": a.get("body", ""),
            "note": a.get("note", ""),
            "cta": cta,
        })
    footer_raw = value.get("footer_cta")
    footer_cta = None
    if footer_raw and footer_raw.get("label"):
        footer_cta = {
            "label": footer_raw.get("label", ""),
            "href": footer_raw.get("href", "#"),
            "style": footer_raw.get("style", "text-arrow-white"),
        }
    return {
        "type": "amenities-grid",
        "background": "blue",
        "tag": value.get("tag", ""),
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "amenities": amenities,
        "footerCta": footer_cta,
    }


def serialize_family(value, request):
    stats = [
        {"value": s.get("value", ""), "label": s.get("label", "")}
        for s in value.get("stats", [])
    ]
    return {
        "type": "split-feature-bg",
        "background": "light-blue",
        "imagePosition": "left",
        "tag": value.get("tag", ""),
        "heading": value.get("heading", ""),
        "body": value.get("body", ""),
        "stats": stats,
        "image": get_image_data(value.get("image"), request),
        "ctas": serialize_ctas(value.get("ctas", [])),
    }


def serialize_cards_grid(value, request):
    cards = []
    for card in value.get("cards", []):
        cards.append({
            "heading": card.get("heading", ""),
            "body": card.get("body", ""),
            "image": get_image_data(card.get("image"), request),
        })
    footer_raw = value.get("footer_cta")
    footer_cta = None
    if footer_raw and footer_raw.get("label"):
        footer_cta = {
            "label": footer_raw.get("label", ""),
            "href": footer_raw.get("href", "#"),
            "style": footer_raw.get("style", "outline-dark"),
        }
    return {
        "type": "cards-grid",
        "background": "white",
        "tag": value.get("tag", ""),
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "cards": cards,
        "footerCta": footer_cta,
    }


def serialize_hosting_split(value, request):
    accordion = [
        {"heading": item.get("heading", ""), "body": item.get("body", "")}
        for item in value.get("accordion_items", [])
    ]
    return {
        "type": "hosting-split",
        "background": "blue",
        "tag": value.get("tag", ""),
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "image": get_image_data(value.get("image"), request),
        "ctas": serialize_ctas(value.get("ctas", [])),
        "accordionItems": accordion,
    }


def serialize_escape_split(value, request):
    list_items = [
        {"heading": item.get("heading", ""), "body": item.get("body", "")}
        for item in value.get("list_items", [])
    ]
    return {
        "type": "escape-split",
        "background": "white",
        "tag": value.get("tag", ""),
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "image": get_image_data(value.get("image"), request),
        "ctas": serialize_ctas(value.get("ctas", [])),
        "listItems": list_items,
    }


def serialize_stats_grid(value, request):
    stats = [
        {
            "value": s.get("value", ""),
            "label": s.get("label", ""),
            "description": s.get("description", ""),
        }
        for s in value.get("stats", [])
    ]
    cta_raw = value.get("cta")
    cta = None
    if cta_raw and cta_raw.get("label"):
        cta = {
            "label": cta_raw.get("label", ""),
            "href": cta_raw.get("href", "#"),
            "style": cta_raw.get("style", "outline-white"),
        }
    return {
        "type": "stats-grid",
        "background": "blue",
        "tag": value.get("tag", ""),
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "stats": stats,
        "cta": cta,
    }


def serialize_place_split(value, request):
    locations = []
    for loc in value.get("locations", []):
        locations.append({
            "name": loc.get("name", ""),
            "address": loc.get("address", ""),
            "linkLabel": loc.get("link_label", ""),
            "linkHref": loc.get("link_href", "#"),
        })
    return {
        "type": "place-split",
        "background": "light-blue",
        "tag": value.get("tag", ""),
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "locations": locations,
        "image": get_image_data(value.get("image"), request),
    }


def serialize_faq_accordion(value, request):
    items = []
    for item in value.get("items", []):
        items.append({
            "question": item.get("question", ""),
            "answer": item.get("answer", ""),
            "defaultOpen": bool(item.get("default_open", False)),
        })
    footer_raw = value.get("footer_cta")
    footer_cta = None
    if footer_raw and footer_raw.get("label"):
        footer_cta = {
            "label": footer_raw.get("label", ""),
            "href": footer_raw.get("href", "#"),
            "style": footer_raw.get("style", "primary-blue"),
        }
    return {
        "type": "faq-accordion",
        "background": "white",
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "items": items,
        "footerCta": {
            "heading": value.get("footer_heading", ""),
            "body": value.get("footer_body", ""),
            "cta": footer_cta,
        },
    }


def serialize_cta_hero(value, request):
    return {
        "type": "cta-hero",
        "background": "light-blue",
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "image": get_image_data(value.get("image"), request),
        "ctas": serialize_ctas(value.get("ctas", [])),
    }


def serialize_contact_split(value, request):
    items = []
    for item in value.get("contact_items", []):
        cta = None
        if item.get("cta_label"):
            cta = {
                "label": item.get("cta_label", ""),
                "href": item.get("cta_href", "#"),
                "style": item.get("cta_style", "outline-white"),
                "size": "sm",
            }
        items.append({
            "icon": item.get("icon", ""),
            "label": item.get("label", ""),
            "sub": item.get("sub", ""),
            "value": item.get("value", ""),
            "href": item.get("href", ""),
            "cta": cta,
        })
    return {
        "type": "contact-split",
        "background": "blue",
        "tag": value.get("tag", ""),
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "contactItems": items,
        "map": {
            "embedUrl": str(value.get("map_embed_url", "") or ""),
            "alt": value.get("map_alt", "Map"),
        },
    }


def serialize_newsletter(value, request):
    return {
        "type": "newsletter",
        "background": "white",
        "heading": value.get("heading", ""),
        "subtitle": value.get("subtitle", ""),
        "inputPlaceholder": value.get("input_placeholder", "Enter your email"),
        "submitLabel": value.get("submit_label", "Sign up"),
        "disclaimer": value.get("disclaimer", ""),
    }


# ─────────────────────────────────────────────────────────────────
# BLOCK TYPE → SERIALISER MAP
# ─────────────────────────────────────────────────────────────────

BLOCK_SERIALIZERS = {
    "hero": serialize_hero,
    "feature_list": serialize_feature_list,
    "retreat": serialize_retreat,
    "steps_grid": serialize_steps_grid,
    "amenities_grid": serialize_amenities_grid,
    "family": serialize_family,
    "cards_grid": serialize_cards_grid,
    "hosting_split": serialize_hosting_split,
    "escape_split": serialize_escape_split,
    "stats_grid": serialize_stats_grid,
    "place_split": serialize_place_split,
    "faq_accordion": serialize_faq_accordion,
    "cta_hero": serialize_cta_hero,
    "contact_split": serialize_contact_split,
    "newsletter": serialize_newsletter,
}


# ─────────────────────────────────────────────────────────────────
# API VIEW
# ─────────────────────────────────────────────────────────────────

@require_http_methods(["GET"])
def homepage_api(request):
    """
    Return the Wagtail HomePage as structured JSON that the React
    frontend can consume directly without any additional transforms.
    """
    try:
        homepage = HomePage.objects.live().public().first()
        if not homepage:
            return JsonResponse({"error": "No homepage found. Create one in the Wagtail admin."}, status=404)

        sections = []
        if homepage.body:
            for block in homepage.body:
                serializer_fn = BLOCK_SERIALIZERS.get(block.block_type)
                if serializer_fn:
                    try:
                        # block.value is already a dict-like StructValue
                        section_data = serializer_fn(block.value, request)
                        section_data["id"] = f"section-{block.id or block.block_type}"
                        sections.append(section_data)
                    except Exception as e:
                        import traceback
                        print(f"[api] error serializing '{block.block_type}': {e}")
                        traceback.print_exc()
                else:
                    print(f"[api] no serializer for block type: {block.block_type}")

        return JsonResponse({
            "id": homepage.id,
            "title": homepage.title,
            "slug": homepage.slug,
            "live": homepage.live,
            "sections": sections,
        })

    except Exception as e:
        import traceback
        traceback.print_exc()
        return JsonResponse({"error": str(e)}, status=500)
