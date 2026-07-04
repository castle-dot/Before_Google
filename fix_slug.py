import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "before_google.settings")
django.setup()

from django.utils.text import slugify
from core.models import Category 


for c in Category.objects.all():
    base_slug = slugify(c.name)
    slug = base_slug

    counter = 1
    while Category.objects.filter(slug=slug).exclude(id=c.id).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1

    c.slug = slug
    c.save()

print("Done fixing slugs")