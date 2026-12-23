"""
getNexiro — Sitemap and robots.txt views.
Generates 100% accurate multilingual sitemap.xml with xhtml:link alternates using dynamic reverse.
"""

from xml.sax.saxutils import escape as xml_escape

from django.http import HttpResponse
from django.utils import timezone
from django.conf import settings
from django.urls import reverse
from django.utils.translation import override
from django.views.decorators.cache import cache_page
from core.models import Service, Project, BlogPost, BlogCategory, CityServicePage, LegalPage, SiteConfig, Author, StoreItem


def robots_txt(request):
    """Serve robots.txt."""
    site_url = getattr(settings, 'SITE_URL', 'https://getnexiro.com').rstrip('/')
    content = f"""User-agent: *
Allow: /
Allow: /static/
Allow: /media/

# Disallow private, search, administrative and internal filter params
Disallow: /admin/
Disallow: /i18n/
Disallow: /*?search=*
Disallow: /*?q=*
Disallow: /*?subject=*
Disallow: /*?category=*
Disallow: /*/confirm/
Disallow: /*/unsubscribe/
Disallow: /*/quote/success/
Disallow: /*/booking/success/
Disallow: /*/store/track/
Disallow: /*/store/cart/
Disallow: /*/store/checkout/
Disallow: /*/store/order/
Disallow: /*/store/payment/
Disallow: /*/store/currency/

Sitemap: {site_url}/sitemap.xml
"""
    return HttpResponse(content.strip(), content_type='text/plain')


@override('en')
def llms_txt(request):
    """
    Serve /llms.txt: a concise, plain-markdown map of the site for AI assistants
    and answer engines (see llmstxt.org). Helps generative engines understand
    who getNexiro is and which pages to cite.
    """
    site_url = getattr(settings, 'SITE_URL', 'https://getnexiro.com').rstrip('/')
    config = SiteConfig.load()

    def u(name, **kwargs):
        return f"{site_url}{reverse(name, kwargs=kwargs or None)}"

    lines = [
        '# getNexiro',
        '',
        '> getNexiro is a web and mobile app development agency based in Tangier, Morocco. '
        'It designs and builds websites, e-commerce stores, custom web applications, SaaS platforms, '
        'mobile apps (iOS/Android), APIs and cloud infrastructure for businesses in Morocco and Europe, '
        'with full support for English, French and Arabic (RTL).',
        '',
        f'- Contact: {config.email or "contact@getnexiro.com"}' + (f' / {config.phone}' if config.phone else ''),
        '- Location: Tangier, Morocco (remote delivery worldwide)',
        '- Languages: English (/en/), French (/fr/), Arabic (/ar/)',
        '',
        '## Key pages',
        '',
        f'- [Home]({u("core:home")}): overview of the agency and services',
        f'- [Services]({u("core:services")}): all engineering and design services',
        f'- [Packages and pricing]({u("core:packages")}): transparent starting prices in MAD',
        f'- [Project cost estimator]({u("core:quote_wizard")}): interactive quote calculator',
        f'- [Projects]({u("core:projects")}): case studies and client work',
        f'- [About]({u("core:about")}): team, values and approach',
        f'- [Contact]({u("core:contact")}): contact form and studio details',
        '',
        '## Agency answers by language',
        '',
    ]
    for lang, label in [('en', 'English'), ('fr', 'Français'), ('ar', 'العربية')]:
        with override(lang):
            lines.append(f'- [Agency overview ({label})]({u("core:home")}#agency-overview)')
    lines += ['', '## Services', '']
    for svc in Service.objects.filter(noindex=False):
        lines.append(f'- [{svc.title_en}]({u("core:service_detail", slug=svc.slug)})')
    cities = CityServicePage.objects.filter(is_published=True, noindex=False).select_related('service')
    if cities:
        lines += ['', '## Local service pages', '']
        for cp in cities:
            lines.append(f'- [{cp.h1_en or cp.slug}]({u("core:city_service_page", service_slug=cp.service.slug, city_slug=cp.canonical_slug)})')
    posts = BlogPost.objects.filter(status='published', noindex=False).order_by('-published_at')[:40]
    if posts:
        lines += ['', '## Guides and articles', '']
        for post in posts:
            desc = (post.meta_description_en or post.excerpt_en or '').strip()
            lines.append(f'- [{post.title_en}]({u("core:blog_detail", slug=post.slug)})' + (f': {desc}' if desc else ''))
    lines += ['', '## Optional', '', f'- [Sitemap]({site_url}/sitemap.xml)', f'- [Blog RSS feed]({u("core:blog_rss_feed")})']
    return HttpResponse('\n'.join(lines) + '\n', content_type='text/plain; charset=utf-8')


def sitemap_xml(request):
    """
    Generate an accurate multilingual sitemap.xml with xhtml:link alternates.
    - One entry per indexable URL for all 3 languages
    - Excludes noindex items, utility pages, and drafts
    - Accurate lastmod from updated_at
    """
    site_url = getattr(settings, 'SITE_URL', 'https://getnexiro.com').rstrip('/')
    languages = ['en', 'fr', 'ar']

    url_entries = []

    def get_alternates(view_name, kwargs=None):
        alternates = []
        urls_by_lang = {}
        for lang in languages:
            with override(lang):
                rel_url = reverse(view_name, kwargs=kwargs)
            full_url = f"{site_url}{rel_url}"
            urls_by_lang[lang] = full_url
            alternates.append({'lang': lang, 'url': full_url})
        alternates.append({'lang': 'x-default', 'url': urls_by_lang['en']})
        return urls_by_lang, alternates

    def add_multilingual_page(view_name, kwargs=None, priority='0.8', changefreq='weekly', lastmod=None, images=None):
        urls_by_lang, alternates = get_alternates(view_name, kwargs)
        for lang in languages:
            url_entries.append({
                'loc': urls_by_lang[lang],
                'lastmod': lastmod,
                'changefreq': changefreq,
                'priority': priority,
                'alternates': alternates,
                'images': images or [],
            })

    # 1. Main Static Indexable Pages
    static_routes = [
        ('core:home', '1.0', 'weekly'),
        ('core:services', '0.9', 'weekly'),
        ('core:projects', '0.9', 'weekly'),
        ('core:about', '0.8', 'monthly'),
        ('core:blog', '0.8', 'daily'),
        ('core:packages', '0.8', 'monthly'),
        ('core:store', '0.9', 'daily'),
        ('core:quote_wizard', '0.8', 'monthly'),
        ('core:booking', '0.7', 'monthly'),
        ('core:lead_magnet', '0.7', 'monthly'),
        ('core:contact', '0.8', 'monthly'),
        ('core:client_dashboard_demo', '0.7', 'monthly'),
    ]
    for name, prio, freq in static_routes:
        add_multilingual_page(name, priority=prio, changefreq=freq)

    # 2. Legal Pages (Privacy Policy & Terms)
    for lp_name, lp_slug in [('core:privacy_policy', 'privacy-policy'), ('core:terms_of_service', 'terms-of-service')]:
        lp = LegalPage.objects.filter(slug=lp_slug, noindex=False).first()
        if lp:
            lm = lp.updated_at.strftime('%Y-%m-%d') if lp.updated_at else None
            add_multilingual_page(lp_name, priority='0.3', changefreq='yearly', lastmod=lm)

    # 3. Services (only indexable)
    for svc in Service.objects.filter(noindex=False):
        add_multilingual_page('core:service_detail', kwargs={'slug': svc.slug}, priority='0.9', changefreq='weekly')

    # 4. Projects (only indexable)
    for prj in Project.objects.filter(noindex=False):
        prj_date = getattr(prj, 'updated_at', None) or getattr(prj, 'created_at', None)
        lm = prj_date.strftime('%Y-%m-%d') if prj_date else None
        add_multilingual_page('core:project_detail', kwargs={'slug': prj.slug}, priority='0.8', changefreq='monthly', lastmod=lm)

    # 5. City Service Pages (only published and indexable)
    for cp in CityServicePage.objects.filter(is_published=True, noindex=False).select_related('service'):
        lm = cp.updated_at.strftime('%Y-%m-%d') if cp.updated_at else None
        add_multilingual_page(
            'core:city_service_page',
            kwargs={'service_slug': cp.service.slug, 'city_slug': cp.canonical_slug},
            priority='0.8',
            changefreq='monthly',
            lastmod=lm
        )

    # 6. Blog Posts (published, noindex=False, index_in_sitemap=True)
    for post in BlogPost.objects.filter(status='published', noindex=False, index_in_sitemap=True):
        lm = post.updated_at.strftime('%Y-%m-%d') if post.updated_at else (post.published_at.strftime('%Y-%m-%d') if post.published_at else None)
        images = []
        if post.featured_image:
            images.append(f"{site_url}{post.featured_image.url}")
        add_multilingual_page('core:blog_detail', kwargs={'slug': post.slug}, priority='0.7', changefreq='weekly', lastmod=lm, images=images)

    # 7. Blog Categories (only those with published, indexable posts)
    active_cats = BlogCategory.objects.filter(
        posts__status='published',
        posts__noindex=False,
        posts__index_in_sitemap=True
    ).distinct()
    for cat in active_cats:
        add_multilingual_page('core:blog_category_archive', kwargs={'slug': cat.slug}, priority='0.6', changefreq='weekly')

    # 8. Active Indexable Store Products
    for prod in StoreItem.objects.filter(is_active=True, noindex=False):
        if prod.slug:
            lm = prod.updated_at.strftime('%Y-%m-%d') if prod.updated_at else None
            add_multilingual_page('core:store_product', kwargs={'slug': prod.slug}, priority='0.8', changefreq='weekly', lastmod=lm)

    # 9. Published Authors with Articles
    for author in Author.objects.filter(is_active=True, posts__status='published', posts__noindex=False).distinct():
        if author.slug:
            add_multilingual_page('core:author_detail', kwargs={'slug': author.slug}, priority='0.5', changefreq='monthly')


    # Build XML
    xml_parts = ['<?xml version="1.0" encoding="UTF-8"?>']
    xml_parts.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"')
    xml_parts.append('        xmlns:xhtml="http://www.w3.org/1999/xhtml"')
    xml_parts.append('        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">')

    today = timezone.now().date().isoformat()
    for entry in url_entries:
        xml_parts.append('  <url>')
        xml_parts.append(f'    <loc>{entry["loc"]}</loc>')
        if entry["lastmod"] and entry["lastmod"] <= today:
            xml_parts.append(f'    <lastmod>{entry["lastmod"]}</lastmod>')
        xml_parts.append(f'    <changefreq>{entry["changefreq"]}</changefreq>')
        xml_parts.append(f'    <priority>{entry["priority"]}</priority>')
        for alt in entry.get('alternates', []):
            xml_parts.append(f'    <xhtml:link rel="alternate" hreflang="{alt["lang"]}" href="{alt["url"]}" />')
        for img_url in entry.get('images', []):
            xml_parts.append(f'    <image:image><image:loc>{xml_escape(img_url)}</image:loc></image:image>')
        xml_parts.append('  </url>')

    xml_parts.append('</urlset>')

    return HttpResponse('\n'.join(xml_parts), content_type='application/xml')
