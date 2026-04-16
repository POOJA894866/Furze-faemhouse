from wagtail.models import Page
from home.models import HomePage

root = Page.objects.get(pk=1)
print('root', root.title, root.content_type.model)
page = Page.objects.filter(depth=2).first()
print('page', page.title, page.content_type.model, type(page))
print('is HomePage', isinstance(page, HomePage))
print('fields', [f.name for f in page._meta.get_fields() if f.name in ['title','body']])
