"""
Normalize CityServicePage slugs to the canonical short city slug.

Rows stored with legacy long slugs (e.g. "web-development-meknes") caused an
infinite redirect loop: the view 301s the long slug to "/meknes/", then found
the page with slug "web-development-meknes" and redirected back.
"""
from django.db import migrations


def normalize_slugs(apps, schema_editor):
    CityServicePage = apps.get_model('core', 'CityServicePage')
    for page in CityServicePage.objects.select_related('service'):
        city = page.city
        slug = (page.slug or '').strip()
        service_slug = page.service.slug if page.service_id else ''
        if not slug or slug.endswith(f'-{city}'):
            target = city
        elif service_slug and slug.startswith(f'{service_slug}-'):
            target = slug[len(service_slug) + 1:] or city
        else:
            continue
        if target == slug:
            continue
        clash = CityServicePage.objects.filter(service_id=page.service_id, slug=target).exclude(pk=page.pk).exists()
        if not clash:
            page.slug = target
            page.save(update_fields=['slug'])


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0038_real_dropship_catalog_images'),
    ]

    operations = [
        migrations.RunPython(normalize_slugs, migrations.RunPython.noop),
    ]
