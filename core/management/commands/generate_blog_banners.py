"""
Render branded 1200x630 blog banners (with the getNexiro logo) into
static/images/blog/, one per language, ready to be committed:

    <slug>.jpg      English (also the BlogPost.featured_image)
    <slug>-fr.jpg   French
    <slug>-ar.jpg   Arabic (right-to-left layout)

    python manage.py generate_blog_banners                 # every post, missing files only
    python manage.py generate_blog_banners --force         # re-render everything
    python manage.py generate_blog_banners --slug my-post --lang fr
"""
from django.core.management.base import BaseCommand

from core.blog_banners import render_banner, static_banner_path
from core.models import BlogPost

LANGS = ('en', 'fr', 'ar')


class Command(BaseCommand):
    help = 'Generate branded, localized blog banners into static/images/blog/.'

    def add_arguments(self, parser):
        parser.add_argument('--slug', action='append', help='Only render these slugs (repeatable).')
        parser.add_argument('--lang', action='append', choices=LANGS, help='Only these languages.')
        parser.add_argument('--force', action='store_true', help='Overwrite existing banners.')

    def handle(self, *args, **opts):
        posts = BlogPost.objects.select_related('category').order_by('pk')
        if opts.get('slug'):
            posts = posts.filter(slug__in=opts['slug'])
        langs = opts.get('lang') or LANGS
        made = 0
        for post in posts:
            cat = post.category
            for lang in langs:
                out = static_banner_path(post.slug, lang)
                if out.exists() and not opts['force']:
                    continue
                title = (getattr(post, f'title_{lang}', '') or post.title_en or '').strip()
                cat_name = ((getattr(cat, f'name_{lang}', '') or cat.name_en) if cat else 'Blog')
                render_banner(title, cat.slug if cat else '', cat_name, out, lang=lang)
                made += 1
                self.stdout.write(f'  [banner] {out.name}')
        self.stdout.write(self.style.SUCCESS(f'Generated {made} banner(s).'))
