"""
Seed data definitions for 20 viral, high-converting, proof-driven blog posts.
Includes full multilingual content (EN, FR, AR) and automatic luxury dark banner generation.
"""
import os
import textwrap
from pathlib import Path
import re
from datetime import datetime, time, timedelta
from PIL import Image, ImageDraw, ImageFont
from django.conf import settings
from django.utils import timezone
from core.models import Author, BlogCategory, BlogPost
from core.blog_data import ALL_20_BLOG_POSTS
from core.blog_guides import ALL_GUIDE_POSTS
from core.blog_banners import install_blog_banner

# Fixed anchor so seeded publish dates stay stable across deploys
# (a datePublished that shifts on every deploy is a negative freshness signal).
BLOG_ANCHOR_DATE = (2026, 12, 7)

CATEGORY_COLORS = {
    'ai-automation': ((14, 165, 233), (56, 189, 248)),       # Cyan
    'money-income': ((16, 185, 129), (52, 211, 153)),        # Emerald
    'tech-opinions': ((244, 63, 94), (251, 113, 133)),       # Rose
    'culture-lifestyle': ((168, 85, 247), (192, 132, 252)),  # Purple
    'industry-insights': ((245, 158, 11), (251, 191, 36)),   # Amber
    'engineering': ((14, 165, 233), (56, 189, 248)),
    'design': ((168, 85, 247), (192, 132, 252)),
    'business-strategy': ((245, 158, 11), (251, 191, 36)),
}

def get_font(size, bold=False):
    font_file = 'segoeuib.ttf' if bold else 'segoeui.ttf'
    candidates = [
        f'C:/Windows/Fonts/{font_file}',
        'C:/Windows/Fonts/arialbd.ttf' if bold else 'C:/Windows/Fonts/arial.ttf',
        str(Path(settings.BASE_DIR) / 'core' / 'assets' / 'fonts' / ('Inter-Bold.otf' if bold else 'Inter-Medium.otf')),
    ]
    for full_path in candidates:
        if os.path.exists(full_path):
            try:
                return ImageFont.truetype(full_path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def ensure_blog_banner(slug, category_slug, category_name, title):
    media_dir = Path(settings.MEDIA_ROOT) / 'blog'
    media_dir.mkdir(parents=True, exist_ok=True)
    out_file = media_dir / f"{slug}.jpg"
    rel_path = f"blog/{slug}.jpg"

    if out_file.exists() and out_file.stat().st_size > 1000:
        return rel_path

    try:
        width, height = 1200, 630
        img = Image.new('RGB', (width, height), color=(8, 11, 16))
        draw = ImageDraw.Draw(img)

        primary_col, light_col = CATEGORY_COLORS.get(category_slug, ((14, 165, 233), (56, 189, 248)))

        # Top accent line
        draw.rectangle([0, 0, width, 6], fill=primary_col)

        # Ambient glow
        for r in range(240, 0, -20):
            glow_col = (primary_col[0] // 5, primary_col[1] // 5, primary_col[2] // 5)
            draw.ellipse([920 - r, 120 - r, 920 + r, 120 + r], fill=glow_col)

        # Category Pill
        font_cat = get_font(20, bold=True)
        pill_text = f"•  {category_name.upper()}  •"
        bbox = draw.textbbox((0, 0), pill_text, font=font_cat)
        pill_w = bbox[2] - bbox[0] + 40
        draw.rounded_rectangle([80, 80, 80 + pill_w, 124], radius=22, fill=(15, 23, 42), outline=primary_col, width=2)
        draw.text((100, 91), pill_text, fill=light_col, font=font_cat)

        # Title text
        font_title = get_font(44, bold=True)
        lines = textwrap.wrap(title, width=34)[:4]

        y = 175
        line_height = 58
        for line in lines:
            draw.text((80, y), line, fill=(248, 250, 252), font=font_title)
            y += line_height

        # Decorative line
        draw.line([80, 520, 280, 520], fill=primary_col, width=3)

        # Brand watermark
        font_footer = get_font(20, bold=False)
        draw.text((80, 545), "getNexiro  /  Software Engineering & Digital Studio  —  Tangier, Morocco", fill=(148, 163, 184), font=font_footer)

        img.save(str(out_file), 'JPEG', quality=92, optimize=True)
    except Exception as e:
        print(f"Warning: Failed to generate banner for {slug}: {e}")

    return rel_path

ALL_BLOG_CATEGORIES = [
    {
        'slug': 'ai-automation',
        'name_en': 'AI & Automation',
        'name_fr': 'IA & Automatisation',
        'name_ar': 'الذكاء الاصطناعي والأتمتة',
    },
    {
        'slug': 'money-income',
        'name_en': 'Money & Income',
        'name_fr': 'Finance & Revenus',
        'name_ar': 'المال والدخل',
    },
    {
        'slug': 'tech-opinions',
        'name_en': 'Tech Opinions',
        'name_fr': 'Débats & Opinions',
        'name_ar': 'آراء ونقاشات تقنية',
    },
    {
        'slug': 'culture-lifestyle',
        'name_en': 'Culture & Lifestyle',
        'name_fr': 'Culture & Mode de Vie',
        'name_ar': 'الثقافة ونمط الحياة',
    },
    {
        'slug': 'industry-insights',
        'name_en': 'Industry & Insights',
        'name_fr': 'Industrie & Coulisses',
        'name_ar': 'رؤى محلية وصناعية',
    },
    {
        'slug': 'engineering',
        'name_en': 'Engineering',
        'name_fr': 'Ingénierie',
        'name_ar': 'الهندسة البرمجية',
    },
    {
        'slug': 'design',
        'name_en': 'Design',
        'name_fr': 'Design',
        'name_ar': 'التصميم وتجربة المستخدم',
    },
    {
        'slug': 'business-strategy',
        'name_en': 'Business & Strategy',
        'name_fr': 'Business & Stratégie',
        'name_ar': 'الأعمال والاستراتيجية',
    },
]

def _aware(d):
    return timezone.make_aware(datetime.combine(d, time(9, 0)))


def _reading_time(html):
    words = len(re.sub(r'<[^>]+>', ' ', html or '').split())
    return max(3, round(words / 200))


def _is_team_byline(name):
    name = (name or '').lower()
    return not name or 'getnexiro' in name or 'team' in name


def get_default_author():
    author, _ = Author.objects.get_or_create(
        slug='getnexiro-engineering-team',
        defaults={
            'name': 'getNexiro Engineering Studio',
            'role_en': 'Lead Software Architect & Engineering Team',
            'role_fr': 'Architecte Logiciel Principal & Équipe Ingénierie',
            'role_ar': 'كبير مهندسي البرمجيات وفريق التطوير',
            'bio_en': 'Senior software architects at getNexiro in Tangier, Morocco, specializing in Python/Django, Next.js, and cloud systems.',
            'bio_fr': 'Architectes logiciels seniors chez getNexiro à Tanger, spécialisés en Python/Django, Next.js et architectures cloud.',
            'bio_ar': 'كبار مهندسي البرمجيات في جيت نكسيرو بطنجة، متخصصون في بايثون/دجانغو ونكست والحوسبة السحابية.',
            'is_active': True,
        },
    )
    return author


def _post_fields(pdata, cat, author, pub_date, featured_image, reading_time):
    return {
        'title_en': pdata['title_en'],
        'title_fr': pdata['title_fr'],
        'title_ar': pdata['title_ar'],
        'excerpt_en': pdata['excerpt_en'],
        'excerpt_fr': pdata['excerpt_fr'],
        'excerpt_ar': pdata['excerpt_ar'],
        'body_en': pdata['body_en'],
        'body_fr': pdata['body_fr'],
        'body_ar': pdata['body_ar'],
        'meta_title_en': pdata['meta_title_en'],
        'meta_title_fr': pdata['meta_title_fr'],
        'meta_title_ar': pdata['meta_title_ar'],
        'meta_description_en': pdata['meta_description_en'],
        'meta_description_fr': pdata['meta_description_fr'],
        'meta_description_ar': pdata['meta_description_ar'],
        'meta_keywords': pdata.get('tags', ''),
        'category': cat,
        'author': author,
        'author_name': author.name if author else pdata.get('author_name', 'getNexiro Team'),
        'reading_time_minutes': reading_time,
        'tags': pdata.get('tags', ''),
        'status': 'published',
        'is_featured': pdata.get('is_featured', False),
        'published_at': pub_date,
        'featured_image': featured_image or '',
        'featured_image_alt': pdata['title_en'],
        'noindex': False,
        'index_in_sitemap': True,
    }


def _upsert(slug, fields, modified_at=None):
    post, created = BlogPost.objects.get_or_create(slug=slug, defaults=fields)
    if not created:
        for k, v in fields.items():
            setattr(post, k, v)
        post.save()
    # Seeded content is re-saved on every deploy; pin updated_at (which feeds
    # dateModified, article:modified_time and sitemap lastmod) to the real
    # content date instead of the deploy time. .update() bypasses auto_now.
    BlogPost.objects.filter(pk=post.pk).update(updated_at=modified_at or fields['published_at'])
    return post


def seed_all_blogs(stdout=None):
    category_map = {}
    for cat_data in ALL_BLOG_CATEGORIES:
        cat, created = BlogCategory.objects.get_or_create(
            slug=cat_data['slug'],
            defaults=cat_data
        )
        if not created:
            for k, v in cat_data.items():
                setattr(cat, k, v)
            cat.save()
        category_map[cat.slug] = cat

    author = get_default_author()
    anchor = _aware(datetime(*BLOG_ANCHOR_DATE).date())
    count = 0

    # 1. Original 20 posts (stable dates relative to a fixed anchor)
    for pdata in ALL_20_BLOG_POSTS:
        slug = pdata['slug']
        cat_slug = pdata['category_slug']
        cat = category_map[cat_slug]

        banner_rel = install_blog_banner(slug) or ensure_blog_banner(slug, cat_slug, cat.name_en, pdata['title_en'])
        pub_date = anchor - timedelta(days=pdata.get('days_ago', 1))
        byline = pdata.get('author_name', author.name)
        # Keep personal bylines; link generic team bylines to the studio profile
        post_author = author if _is_team_byline(byline) else None
        fields = _post_fields(pdata, cat, post_author, pub_date, banner_rel, pdata.get('reading_time_minutes', 6))
        fields['author_name'] = byline
        _upsert(slug, fields)
        count += 1

    # 2. Practical guides (fixed publish dates + branded logo banners)
    for pdata in ALL_GUIDE_POSTS:
        slug = pdata['slug']
        cat = category_map[pdata['category_slug']]
        banner_rel = install_blog_banner(slug, pdata['title_en'], cat.slug, cat.name_en)
        pub_date = _aware(datetime.strptime(pdata['published'], '%Y-%m-%d').date())
        fields = _post_fields(pdata, cat, author, pub_date, banner_rel, _reading_time(pdata['body_en']))
        modified = pdata.get('updated')
        modified_at = _aware(datetime.strptime(modified, '%Y-%m-%d').date()) if modified else None
        _upsert(slug, fields, modified_at)
        count += 1

    # 3. Attach author + branded banners to any other post missing them
    for post in BlogPost.objects.filter(author__isnull=True):
        if _is_team_byline(post.author_name):
            post.author = author
            post.save(update_fields=['author'])
    from django.db.models import Q
    for post in BlogPost.objects.filter(Q(featured_image='') | Q(featured_image__isnull=True)):
        rel = install_blog_banner(post.slug)
        if rel:
            post.featured_image = rel
            if not post.featured_image_alt:
                post.featured_image_alt = post.title_en
            post.save(update_fields=['featured_image', 'featured_image_alt'])

    if stdout:
        stdout.write(f'  [OK] Seeded {count} blog posts across {len(category_map)} categories')
    return count
