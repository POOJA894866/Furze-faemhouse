from django.db import models
from wagtail.models import Page
from wagtail.fields import StreamField
from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock
from wagtail.admin.panels import FieldPanel


# ─────────────────────────────────────────────────────────────────
# REUSABLE MINI-BLOCKS
# ─────────────────────────────────────────────────────────────────

class CtaBlock(blocks.StructBlock):
    """A single call-to-action button (label + href + style)."""
    label = blocks.CharBlock(max_length=100)
    href = blocks.CharBlock(max_length=255, default="#")
    style = blocks.ChoiceBlock(
        choices=[
            ("primary", "Primary (nav)"),
            ("primary-blue", "Primary Blue"),
            ("outline-dark", "Outline Dark"),
            ("outline-white", "Outline White"),
            ("text-arrow", "Text Arrow"),
            ("text-arrow-white", "Text Arrow White"),
            ("text-arrow-dark", "Text Arrow Dark"),
        ],
        default="outline-dark",
    )

    class Meta:
        icon = "link"
        label = "CTA Button"


# ─────────────────────────────────────────────────────────────────
# SECTION 1 · HERO
# ─────────────────────────────────────────────────────────────────

class HeroBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200)
    body = blocks.TextBlock()
    image = ImageChooserBlock(required=False)
    ctas = blocks.ListBlock(CtaBlock(), min_num=0, label="CTA Buttons")

    class Meta:
        icon = "image"
        label = "Section 1 – Hero"


# ─────────────────────────────────────────────────────────────────
# SECTION 2 · FEATURE LIST
# ─────────────────────────────────────────────────────────────────

class FeatureItemBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    body = blocks.TextBlock()
    image = ImageChooserBlock(required=False)
    ctas = blocks.ListBlock(CtaBlock(), min_num=0, label="CTA Buttons")

    class Meta:
        icon = "doc-full"
        label = "Feature Row"


class FeatureListBlock(blocks.StructBlock):
    items = blocks.ListBlock(FeatureItemBlock(), min_num=1, label="Feature Rows")

    class Meta:
        icon = "list-ul"
        label = "Section 2 – Feature List"


# ─────────────────────────────────────────────────────────────────
# SECTION 3 · RETREAT  (split-feature-bg, light-blue, text-left)
# ─────────────────────────────────────────────────────────────────

class SubFeatureBlock(blocks.StructBlock):
    icon = blocks.ChoiceBlock(
        choices=[
            ("hot-tub", "Hot Tub"),
            ("garden", "Garden"),
            ("kitchen", "Kitchen"),
            ("outdoor", "Outdoor"),
            ("location", "Location"),
            ("room", "Room"),
        ],
        required=False,
    )
    label = blocks.CharBlock(max_length=100)
    description = blocks.TextBlock(required=False)

    class Meta:
        icon = "star"
        label = "Sub Feature"


class RetreatBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    body = blocks.TextBlock()
    sub_features = blocks.ListBlock(SubFeatureBlock(), min_num=0, label="Sub Features")
    image = ImageChooserBlock(required=False)
    ctas = blocks.ListBlock(CtaBlock(), min_num=0, label="CTA Buttons")

    class Meta:
        icon = "horizontalrule"
        label = "Section 3 – Retreat (light-blue, text-left/image-right)"


# ─────────────────────────────────────────────────────────────────
# SECTION 4 · STEPS GRID
# ─────────────────────────────────────────────────────────────────

class StepBlock(blocks.StructBlock):
    number = blocks.CharBlock(max_length=20, help_text="e.g. One, Two, Three")
    heading = blocks.CharBlock(max_length=200)
    subline = blocks.CharBlock(max_length=200, required=False)
    image = ImageChooserBlock(required=False)
    cta_label = blocks.CharBlock(max_length=100, default="Learn More", required=False)
    cta_href = blocks.CharBlock(max_length=255, default="#learn-more", required=False)

    class Meta:
        icon = "doc-quarter"
        label = "Step Card"


class StepsGridBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    steps = blocks.ListBlock(StepBlock(), min_num=3, max_num=3, label="Steps (exactly 3)")

    class Meta:
        icon = "list-ol"
        label = "Section 4 – Steps Grid"


# ─────────────────────────────────────────────────────────────────
# SECTION 5 · AMENITIES GRID
# ─────────────────────────────────────────────────────────────────

class AmenityItemBlock(blocks.StructBlock):
    icon = blocks.ChoiceBlock(
        choices=[
            ("kitchen", "Kitchen"),
            ("outdoor", "Outdoor"),
            ("location", "Location"),
            ("room", "Room"),
            ("hot-tub", "Hot Tub"),
            ("garden", "Garden"),
        ],
        required=False,
    )
    heading = blocks.CharBlock(max_length=200)
    body = blocks.TextBlock(required=False)
    note = blocks.TextBlock(required=False, help_text="Italic accessibility or info note")
    cta = blocks.StructBlock([
        ("label", blocks.CharBlock(max_length=100, required=False)),
        ("href", blocks.CharBlock(max_length=255, required=False, default="#")),
        ("style", blocks.CharBlock(max_length=50, required=False, default="outline-white")),
    ], required=False)

    class Meta:
        icon = "star"
        label = "Amenity Item"


class AmenitiesGridBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    amenities = blocks.ListBlock(AmenityItemBlock(), min_num=1, label="Amenity Items")
    footer_cta = blocks.StructBlock([
        ("label", blocks.CharBlock(max_length=100, required=False)),
        ("href", blocks.CharBlock(max_length=255, required=False, default="#")),
        ("style", blocks.CharBlock(max_length=50, required=False, default="text-arrow-white")),
    ], required=False)

    class Meta:
        icon = "grip"
        label = "Section 5 – Amenities Grid (blue bg)"


# ─────────────────────────────────────────────────────────────────
# SECTION 6 · FAMILY (split-feature-bg, light-blue, image-left)
# ─────────────────────────────────────────────────────────────────

class StatItemBlock(blocks.StructBlock):
    value = blocks.CharBlock(max_length=20)
    label = blocks.CharBlock(max_length=200)

    class Meta:
        icon = "plus"
        label = "Stat"


class FamilyBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    body = blocks.TextBlock()
    stats = blocks.ListBlock(StatItemBlock(), min_num=0, label="Stats")
    image = ImageChooserBlock(required=False)
    ctas = blocks.ListBlock(CtaBlock(), min_num=0, label="CTA Buttons")

    class Meta:
        icon = "horizontalrule"
        label = "Section 6 – Family (light-blue, image-left/text-right)"


# ─────────────────────────────────────────────────────────────────
# SECTION 7 · CARDS GRID (Activities)
# ─────────────────────────────────────────────────────────────────

class CardItemBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200)
    body = blocks.TextBlock(required=False)
    image = ImageChooserBlock(required=False)

    class Meta:
        icon = "doc-quarter"
        label = "Activity Card"


class CardsGridBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    cards = blocks.ListBlock(CardItemBlock(), min_num=1, label="Activity Cards")
    footer_cta = blocks.StructBlock([
        ("label", blocks.CharBlock(max_length=100, required=False)),
        ("href", blocks.CharBlock(max_length=255, required=False, default="#")),
        ("style", blocks.CharBlock(max_length=50, required=False, default="outline-dark")),
    ], required=False)

    class Meta:
        icon = "grip"
        label = "Section 7 – Cards Grid (Activities)"


# ─────────────────────────────────────────────────────────────────
# SECTION 8 · HOSTING SPLIT
# ─────────────────────────────────────────────────────────────────

class AccordionItemBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200)
    body = blocks.TextBlock()

    class Meta:
        icon = "collapse-down"
        label = "Accordion Item"


class HostingSplitBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    image = ImageChooserBlock(required=False)
    ctas = blocks.ListBlock(CtaBlock(), min_num=0, label="CTA Buttons")
    accordion_items = blocks.ListBlock(AccordionItemBlock(), min_num=0, label="Accordion Items")

    class Meta:
        icon = "horizontalrule"
        label = "Section 8 – Hosting Split (blue bg)"


# ─────────────────────────────────────────────────────────────────
# SECTION 9 · ESCAPE SPLIT
# ─────────────────────────────────────────────────────────────────

class ListItemBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200)
    body = blocks.TextBlock()

    class Meta:
        icon = "list-ul"
        label = "List Item"


class EscapeSplitBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    image = ImageChooserBlock(required=False)
    ctas = blocks.ListBlock(CtaBlock(), min_num=0, label="CTA Buttons")
    list_items = blocks.ListBlock(ListItemBlock(), min_num=0, label="Divider List Items")

    class Meta:
        icon = "horizontalrule"
        label = "Section 9 – Escape Split (white bg)"


# ─────────────────────────────────────────────────────────────────
# SECTION 10 · STATS GRID (Details)
# ─────────────────────────────────────────────────────────────────

class StatBoxBlock(blocks.StructBlock):
    value = blocks.CharBlock(max_length=20)
    label = blocks.CharBlock(max_length=100)
    description = blocks.TextBlock(required=False)

    class Meta:
        icon = "plus"
        label = "Stat Box"


class StatsGridBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    stats = blocks.ListBlock(StatBoxBlock(), min_num=1, label="Stat Boxes")
    cta = blocks.StructBlock([
        ("label", blocks.CharBlock(max_length=100, required=False)),
        ("href", blocks.CharBlock(max_length=255, required=False, default="#")),
        ("style", blocks.CharBlock(max_length=50, required=False, default="outline-white")),
    ], required=False)

    class Meta:
        icon = "plus"
        label = "Section 10 – Stats Grid (Details, blue bg)"


# ─────────────────────────────────────────────────────────────────
# SECTION 11 · PLACE / NEWBURGH
# ─────────────────────────────────────────────────────────────────

class LocationItemBlock(blocks.StructBlock):
    name = blocks.CharBlock(max_length=100)
    address = blocks.CharBlock(max_length=200)
    link_label = blocks.CharBlock(max_length=100, required=False)
    link_href = blocks.CharBlock(max_length=255, required=False, default="#")

    class Meta:
        icon = "site"
        label = "Location"


class PlaceSplitBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    locations = blocks.ListBlock(LocationItemBlock(), min_num=0, label="Locations")
    image = ImageChooserBlock(required=False)

    class Meta:
        icon = "site"
        label = "Section 11 – Place / Newburgh (light-blue bg)"


# ─────────────────────────────────────────────────────────────────
# SECTION 12 · FAQ ACCORDION
# ─────────────────────────────────────────────────────────────────

class FaqItemBlock(blocks.StructBlock):
    question = blocks.CharBlock(max_length=300)
    answer = blocks.TextBlock()
    default_open = blocks.BooleanBlock(required=False, default=False)

    class Meta:
        icon = "help"
        label = "FAQ Item"


class FaqAccordionBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    items = blocks.ListBlock(FaqItemBlock(), min_num=1, label="FAQ Items")
    footer_heading = blocks.CharBlock(max_length=200, required=False)
    footer_body = blocks.TextBlock(required=False)
    footer_cta = blocks.StructBlock([
        ("label", blocks.CharBlock(max_length=100, required=False)),
        ("href", blocks.CharBlock(max_length=255, required=False, default="#")),
        ("style", blocks.CharBlock(max_length=50, required=False, default="primary-blue")),
    ], required=False)

    class Meta:
        icon = "help"
        label = "Section 12 – FAQ Accordion"


# ─────────────────────────────────────────────────────────────────
# SECTION 13 · CTA HERO
# ─────────────────────────────────────────────────────────────────

class CtaHeroBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    image = ImageChooserBlock(required=False)
    ctas = blocks.ListBlock(CtaBlock(), min_num=0, label="CTA Buttons")

    class Meta:
        icon = "image"
        label = "Section 13 – CTA Hero (light-blue bg)"


# ─────────────────────────────────────────────────────────────────
# SECTION 14 · CONTACT SPLIT
# ─────────────────────────────────────────────────────────────────

class ContactItemBlock(blocks.StructBlock):
    icon = blocks.ChoiceBlock(
        choices=[
            ("email", "Email"),
            ("phone", "Phone"),
            ("location", "Location"),
        ],
        default="email",
    )
    label = blocks.CharBlock(max_length=100)
    sub = blocks.CharBlock(max_length=200, required=False)
    value = blocks.CharBlock(max_length=300, required=False)
    href = blocks.CharBlock(max_length=500, required=False)
    cta_label = blocks.CharBlock(max_length=100, required=False)
    cta_href = blocks.CharBlock(max_length=500, required=False)
    cta_style = blocks.CharBlock(max_length=50, required=False, default="outline-white")

    class Meta:
        icon = "link"
        label = "Contact Item"


class ContactSplitBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    contact_items = blocks.ListBlock(ContactItemBlock(), min_num=0, label="Contact Items")
    map_embed_url = blocks.URLBlock(required=False, help_text="Google Maps embed URL (iframe src)")
    map_alt = blocks.CharBlock(max_length=200, required=False, default="Map")

    class Meta:
        icon = "link"
        label = "Section 14 – Contact Split (blue bg)"


# ─────────────────────────────────────────────────────────────────
# SECTION 15 · NEWSLETTER
# ─────────────────────────────────────────────────────────────────

class NewsletterBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=300)
    subtitle = blocks.TextBlock(required=False)
    input_placeholder = blocks.CharBlock(max_length=100, default="Enter your email")
    submit_label = blocks.CharBlock(max_length=50, default="Sign up")
    disclaimer = blocks.TextBlock(required=False)

    class Meta:
        icon = "mail"
        label = "Section 15 – Newsletter"


# ─────────────────────────────────────────────────────────────────
# HOME PAGE MODEL
# ─────────────────────────────────────────────────────────────────

class HomePage(Page):
    body = StreamField(
        [
            ("hero", HeroBlock()),
            ("feature_list", FeatureListBlock()),
            ("retreat", RetreatBlock()),
            ("steps_grid", StepsGridBlock()),
            ("amenities_grid", AmenitiesGridBlock()),
            ("family", FamilyBlock()),
            ("cards_grid", CardsGridBlock()),
            ("hosting_split", HostingSplitBlock()),
            ("escape_split", EscapeSplitBlock()),
            ("stats_grid", StatsGridBlock()),
            ("place_split", PlaceSplitBlock()),
            ("faq_accordion", FaqAccordionBlock()),
            ("cta_hero", CtaHeroBlock()),
            ("contact_split", ContactSplitBlock()),
            ("newsletter", NewsletterBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    content_panels = Page.content_panels + [
        FieldPanel("body", classname="full"),
    ]

    class Meta:
        verbose_name = "Home Page"
