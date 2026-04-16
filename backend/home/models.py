from django.db import models
from wagtail.models import Page
from wagtail.fields import StreamField
from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock
from wagtail.admin.panels import FieldPanel

# Custom blocks for each section type

class HeroBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock()
    image = ImageChooserBlock()
    primary_cta_text = blocks.CharBlock(max_length=100, required=False)
    primary_cta_url = blocks.URLBlock(required=False)
    secondary_cta_text = blocks.CharBlock(max_length=100, required=False)
    secondary_cta_url = blocks.URLBlock(required=False)

    class Meta:
        template = "blocks/hero_block.html"
        icon = "image"
        label = "Hero Section"


class FeatureRowBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    body = blocks.TextBlock()
    image = ImageChooserBlock()
    cta_text = blocks.CharBlock(max_length=100, required=False)
    cta_url = blocks.URLBlock(required=False)

    class Meta:
        icon = "doc-full"
        label = "Feature Row"


class FeatureListBlock(blocks.StructBlock):
    rows = blocks.ListBlock(FeatureRowBlock())

    class Meta:
        template = "blocks/feature_list_block.html"
        icon = "list-ul"
        label = "Feature List"


class SplitFeatureBlock(blocks.StructBlock):
    section_type = blocks.ChoiceBlock(choices=[
        ("retreat", "Retreat"),
        ("family", "Family"),
        ("escape", "Escape"),
        ("place", "Place"),
    ])
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock()
    image = ImageChooserBlock()
    background_color = blocks.ChoiceBlock(choices=[
        ("white", "White"),
        ("light-blue", "Light Blue"),
        ("blue", "Blue"),
    ], default="white")

    class Meta:
        template = "blocks/split_feature_block.html"
        icon = "horizontalrule"
        label = "Split Feature Section"


class StepCardBlock(blocks.StructBlock):
    image = ImageChooserBlock()
    number = blocks.IntegerBlock()
    heading = blocks.CharBlock(max_length=100)
    subline = blocks.TextBlock()

    class Meta:
        icon = "doc-quarter"
        label = "Step Card"


class StepsGridBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    steps = blocks.ListBlock(StepCardBlock(), min_num=3, max_num=3)

    class Meta:
        template = "blocks/steps_grid_block.html"
        icon = "list-ol"
        label = "Steps Grid"


class AmenityBlock(blocks.StructBlock):
    name = blocks.CharBlock(max_length=100)
    description = blocks.TextBlock(required=False)

    class Meta:
        icon = "star"
        label = "Amenity"


class AmenitiesGridBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    amenities = blocks.ListBlock(AmenityBlock())

    class Meta:
        template = "blocks/amenities_grid_block.html"
        icon = "grip"
        label = "Amenities Grid"


class CardBlock(blocks.StructBlock):
    image = ImageChooserBlock()
    heading = blocks.CharBlock(max_length=150)
    body = blocks.TextBlock(required=False)

    class Meta:
        icon = "doc-quarter"
        label = "Card"


class CardsGridBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    cards = blocks.ListBlock(CardBlock())

    class Meta:
        template = "blocks/cards_grid_block.html"
        icon = "grip"
        label = "Cards Grid"


class HostingSplitBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    image = ImageChooserBlock()

    class Meta:
        template = "blocks/hosting_split_block.html"
        icon = "horizontalrule"
        label = "Hosting Split"


class StatBlock(blocks.StructBlock):
    value = blocks.CharBlock(max_length=50)
    label = blocks.CharBlock(max_length=100)
    description = blocks.TextBlock(required=False)

    class Meta:
        icon = "plus"
        label = "Stat"


class StatsListBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    stats = blocks.ListBlock(StatBlock(), min_num=3, max_num=3)

    class Meta:
        template = "blocks/stats_list_block.html"
        icon = "plus"
        label = "Stats List"


class FAQItemBlock(blocks.StructBlock):
    question = blocks.CharBlock(max_length=200)
    answer = blocks.TextBlock()

    class Meta:
        icon = "help"
        label = "FAQ Item"


class FaqAccordionBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    faq_items = blocks.ListBlock(FAQItemBlock())
    footer_heading = blocks.CharBlock(max_length=200, required=False)
    footer_body = blocks.TextBlock(required=False)

    class Meta:
        template = "blocks/faq_accordion_block.html"
        icon = "help"
        label = "FAQ Accordion"


class CtaHeroBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    image = ImageChooserBlock()
    primary_cta_text = blocks.CharBlock(max_length=100, required=False)
    primary_cta_url = blocks.URLBlock(required=False)

    class Meta:
        template = "blocks/cta_hero_block.html"
        icon = "image"
        label = "CTA Hero"


class ContactItemBlock(blocks.StructBlock):
    label = blocks.CharBlock(max_length=100)
    content = blocks.TextBlock()

    class Meta:
        icon = "link"
        label = "Contact Item"


class ContactSplitBlock(blocks.StructBlock):
    tag = blocks.CharBlock(max_length=50, required=False)
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    contact_items = blocks.ListBlock(ContactItemBlock())
    map_embed_url = blocks.URLBlock(required=False)

    class Meta:
        template = "blocks/contact_split_block.html"
        icon = "link"
        label = "Contact Split"


class NewsletterBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200)
    subtitle = blocks.TextBlock(required=False)
    placeholder = blocks.CharBlock(max_length=100, default="Enter your email")
    button_text = blocks.CharBlock(max_length=50, default="Subscribe")

    class Meta:
        template = "blocks/newsletter_block.html"
        icon = "mail"
        label = "Newsletter"


class ImageSectionBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200, required=False)
    image = ImageChooserBlock()
    caption = blocks.TextBlock(required=False)
    alignment = blocks.ChoiceBlock(
        choices=[
            ("left", "Left"),
            ("center", "Center"),
            ("right", "Right"),
        ],
        default="center",
    )

    class Meta:
        template = "blocks/image_section_block.html"
        icon = "image"
        label = "Image Section"


class RollingGalleryRowBlock(blocks.StructBlock):
    images = blocks.ListBlock(ImageChooserBlock(), min_num=1)

    class Meta:
        icon = "image"
        label = "Gallery Row"


class RollingGalleryBlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=200, required=False)
    subtitle = blocks.TextBlock(required=False)
    alignment = blocks.ChoiceBlock(
        choices=[
            ("left", "Left"),
            ("center", "Center"),
            ("right", "Right"),
        ],
        default="center",
    )
    rows = blocks.ListBlock(RollingGalleryRowBlock(), min_num=2, max_num=2)

    class Meta:
        template = "blocks/rolling_gallery_block.html"
        icon = "image"
        label = "Rolling Gallery"


class HomePage(Page):
    body = StreamField(
        [
            ("hero", HeroBlock()),
            ("feature_list", FeatureListBlock()),
            ("image_section", ImageSectionBlock()),
            ("rolling_gallery", RollingGalleryBlock()),
            ("split_feature", SplitFeatureBlock()),
            ("steps_grid", StepsGridBlock()),
            ("amenities_grid", AmenitiesGridBlock()),
            ("cards_grid", CardsGridBlock()),
            ("hosting_split", HostingSplitBlock()),
            ("stats_list", StatsListBlock()),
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


