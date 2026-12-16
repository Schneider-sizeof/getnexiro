"""
Render branded 1200x630 blog banners (with the getNexiro logo) into
static/images/blog/<slug>.jpg, ready to be committed.

    python manage.py generate_blog_banners            # guides + posts without an image
    python manage.py generate_blog_banners --slug my-post --force
"""
from django.core.management.base import BaseCommand
from django.db.models import Q

from core.blog_banners import render_banner, static_banner_path
from core.blog_guides import ALL_GUIDE_POSTS
from core.blog_seeds import ALL_BLOG_CATEGORIES
from core.models import BlogPost


class Command(BaseCommand):
    help = 'Generate branded blog banners with the getNexiro logo into static/images/blog/.'

    def add_arguments(self, parser):
        parser.add_argument('--slug', action='append', help='Only render these slugs (repeatable).')
        parser.add_argument('--force', action='store_true', help='Overwrite existing banners.')

    def handle(self, *args, **opts):
        cat_names = {c['slug']: c['name_en'] for c in ALL_BLOG_CATEGORIES}
        jobs = {}
        for p in ALL_GUIDE_POSTS:
            jobs[p['slug']] = (p['title_en'], p['category_slug'], cat_names.get(p['category_slug'], ''))
        guide_slugs = set(jobs)
        no_image = BlogPost.objects.filter(Q(featured_image='') | Q(featured_image__isnull=True)).select_related('category')
        for post in no_image:
            if post.slug and post.slug not in jobs:
                cat = post.category
                jobs[post.slug] = (post.title_en, cat.slug if cat else '', cat.name_en if cat else 'Blog')

        if opts.get('slug'):
            wanted = set(opts['slug'])
            for post in BlogPost.objects.filter(slug__in=wanted).select_related('category'):
                cat = post.category
                jobs.setdefault(post.slug, (post.title_en, cat.slug if cat else '', cat.name_en if cat else 'Blog'))
            jobs = {k: v for k, v in jobs.items() if k in wanted}

        made = 0
        for slug, (title, cat_slug, cat_name) in jobs.items():
            out = static_banner_path(slug)
            if out.exists() and not opts['force']:
                continue
            render_banner(title, cat_slug, cat_name, out)
            made += 1
            self.stdout.write(f'  [banner] {out.relative_to(out.parents[3])}')
        self.stdout.write(self.style.SUCCESS(f'Generated {made} banner(s); {len(guide_slugs)} guide posts known.'))
