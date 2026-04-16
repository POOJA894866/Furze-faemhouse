from django.db import models
from wagtail.models import Page
from wagtail.fields import StreamField
from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock

class GalleryPage(Page):
    body = StreamField(
        [
            ("gallery", blocks.ListBlock(
                ImageChooserBlock()
            )),
        ],
        use_json_field=True,
        blank=True,
    )

    content_panels = Page.content_panels + [
        StreamFieldPanel("body"),
    ]
