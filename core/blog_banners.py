"""
Branded blog banner generator for getNexiro.

Renders 1200x630 featured images (ideal for Open Graph, Twitter cards and
Google Discover) that carry the getNexiro logo, the post category and title.

Pre-rendered banners are committed to ``static/images/blog/<slug>.jpg`` so a
deploy never depends on server fonts. ``install_blog_banner`` copies the
committed file into ``MEDIA_ROOT/blog/`` (where the BlogPost ImageField points)
and only falls back to rendering when no committed banner exists.

Regenerate the committed files with:
    python manage.py generate_blog_banners
"""
import filecmp
import shutil
import textwrap
from pathlib import Path

from django.conf import settings
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE_DIR = Path(settings.BASE_DIR)
FONT_DIR = BASE_DIR / 'core' / 'assets' / 'fonts'
LOGO_PATH = BASE_DIR / 'static' / 'images' / 'logo_transparent.png'
STATIC_BANNER_DIR = BASE_DIR / 'static' / 'images' / 'blog'

WIDTH, HEIGHT = 1200, 630

# Accent colours per category (primary, light)
CATEGORY_ACCENTS = {
    'engineering': ((14, 165, 233), (125, 211, 252)),
    'design': ((168, 85, 247), (216, 180, 254)),
    'business-strategy': ((245, 158, 11), (252, 211, 77)),
    'ai-automation': ((20, 184, 166), (94, 234, 212)),
    'money-income': ((16, 185, 129), (110, 231, 183)),
    'tech-opinions': ((244, 63, 94), (253, 164, 175)),
    'culture-lifestyle': ((168, 85, 247), (216, 180, 254)),
    'industry-insights': ((245, 158, 11), (252, 211, 77)),
}
DEFAULT_ACCENT = ((14, 165, 233), (125, 211, 252))


ARABIC_FONT = FONT_DIR / 'Cairo-Variable.ttf'

FOOTER_TAGLINES = {
    'en': 'Web & App Development  •  Tangier, Morocco',
    'fr': 'Développement web & mobile  •  Tanger, Maroc',
    'ar': 'تطوير المواقع والتطبيقات  •  طنجة، المغرب',
}


def _font(size, weight='bold', lang='en'):
    if lang == 'ar':
        try:
            font = ImageFont.truetype(str(ARABIC_FONT), size)
            try:
                font.set_variation_by_axes([800 if weight == 'bold' else 600, 0])
            except Exception:
                pass
            return font
        except Exception:
            pass
    name = 'Inter-Bold.otf' if weight == 'bold' else 'Inter-Medium.otf'
    path = FONT_DIR / name
    try:
        return ImageFont.truetype(str(path), size)
    except Exception:
        try:
            return ImageFont.load_default(size=size)
        except TypeError:  # Pillow < 10.1
            return ImageFont.load_default()


def _tl(draw, text, font, lang):
    if lang == 'ar':
        try:
            return draw.textlength(text, font=font, direction='rtl', language='ar')
        except Exception:
            pass
    return draw.textlength(text, font=font)


def _wrap_title(draw, title, font, max_width, max_lines, lang='en'):
    """Wrap a title to fit max_width using real glyph metrics."""
    words = title.split()
    lines, current = [], ''
    for word in words:
        trial = f'{current} {word}'.strip()
        if _tl(draw, trial, font, lang) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while _tl(draw, last + '…', font, lang) > max_width and ' ' in last:
            last = last.rsplit(' ', 1)[0]
        lines[-1] = last.rstrip(',:;—-') + '…'
    return lines


def render_banner(title, category_slug, category_name, out_path, kicker=None, lang='en'):
    """Render a branded 1200x630 JPEG banner to out_path (mirrored for Arabic)."""
    rtl = lang == 'ar'
    tkw = {'direction': 'rtl', 'language': 'ar'} if rtl else {}
    primary, light = CATEGORY_ACCENTS.get(category_slug, DEFAULT_ACCENT)

    # 1. Background: deep navy vertical gradient
    img = Image.new('RGB', (WIDTH, HEIGHT), (8, 11, 16))
    bg = ImageDraw.Draw(img)
    for y in range(HEIGHT):
        t = y / HEIGHT
        bg.line([(0, y), (WIDTH, y)], fill=(int(8 + 6 * t), int(12 + 10 * t), int(20 + 26 * t)))

    # 2. Subtle grid
    grid = Image.new('RGBA', (WIDTH, HEIGHT), (0, 0, 0, 0))
    g = ImageDraw.Draw(grid)
    for x in range(0, WIDTH, 40):
        g.line([(x, 0), (x, HEIGHT)], fill=(148, 163, 184, 10))
    for y in range(0, HEIGHT, 40):
        g.line([(0, y), (WIDTH, y)], fill=(148, 163, 184, 10))
    img.paste(grid, (0, 0), grid)

    # 3. Ambient glows (category accent + brand cyan)
    glow = Image.new('RGBA', (WIDTH, HEIGHT), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([760, -220, 1320, 340], fill=primary + (70,))
    gd.ellipse([-200, 420, 320, 860], fill=(34, 211, 238, 40))
    glow = glow.filter(ImageFilter.GaussianBlur(110))
    img.paste(glow, (0, 0), glow)

    draw = ImageDraw.Draw(img)

    # 4. Rounded glowing frame (matches the site's og-image)
    frame = Image.new('RGBA', (WIDTH, HEIGHT), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    fd.rounded_rectangle([24, 24, WIDTH - 24, HEIGHT - 24], radius=26, outline=(34, 211, 238, 150), width=2)
    frame_glow = frame.filter(ImageFilter.GaussianBlur(6))
    img.paste(frame_glow, (0, 0), frame_glow)
    img.paste(frame, (0, 0), frame)
    draw = ImageDraw.Draw(img)

    # 5. Logo (top-left)
    try:
        logo = Image.open(LOGO_PATH).convert('RGBA')
        logo_w = 270
        logo_h = int(logo.height * logo_w / logo.width)
        logo = logo.resize((logo_w, logo_h), Image.LANCZOS)
        img.paste(logo, (WIDTH - 64 - logo_w if rtl else 64, 52), logo)
    except Exception:
        draw.text((64, 60), 'getNexiro', fill=(34, 211, 238), font=_font(40))

    # 6. Category pill (top-right; top-left for Arabic)
    font_pill = _font(19, lang=lang) if not rtl else _font(20, 'medium', lang)
    pill_text = (kicker or category_name)
    pill_text = pill_text if rtl else pill_text.upper()
    tw = _tl(draw, pill_text, font_pill, lang)
    pill_w = int(tw + 44)
    if rtl:
        px1 = 64
        px2 = px1 + pill_w
    else:
        px2 = WIDTH - 64
        px1 = px2 - pill_w
    draw.rounded_rectangle([px1, 72, px2, 114], radius=21, fill=(15, 23, 42), outline=primary, width=2)
    if rtl:
        draw.text(((px1 + px2) / 2, 93), pill_text, fill=light, font=font_pill, anchor='mm', **tkw)
    else:
        draw.text((px1 + 22, 82), pill_text, fill=light, font=font_pill)

    # 7. Title (auto-size to fit 3 lines)
    max_text_w = WIDTH - 128
    sizes = (52, 48, 44, 40, 37) if rtl else (58, 54, 50, 46, 42)
    for size in sizes:
        font_title = _font(size, lang=lang)
        lines = _wrap_title(draw, title, font_title, max_text_w, 3, lang)
        if len(lines) <= 3 and not lines[-1].endswith('…'):
            break
    line_h = int(size * (1.5 if rtl else 1.22))
    block_h = line_h * len(lines)
    y = (190 if rtl else 200) + max(0, (3 * line_h - block_h) // 2)
    for line in lines:
        if rtl:
            draw.text((WIDTH - 64, y), line, fill=(248, 250, 252), font=font_title, anchor='ra', **tkw)
        else:
            draw.text((64, y), line, fill=(248, 250, 252), font=font_title)
        y += line_h

    # 8. Accent bar + footer
    if rtl:
        draw.rounded_rectangle([WIDTH - 224, 486, WIDTH - 64, 492], radius=3, fill=primary)
    else:
        draw.rounded_rectangle([64, 486, 224, 492], radius=3, fill=primary)
    draw.line([64, 520, WIDTH - 64, 520], fill=(51, 65, 85), width=1)
    font_footer = _font(22)
    font_footer_sm = _font(20 if rtl else 19, weight='medium', lang=lang)
    right = FOOTER_TAGLINES.get(lang, FOOTER_TAGLINES['en'])
    if rtl:
        dw = draw.textlength('getnexiro.com', font=font_footer)
        draw.ellipse([WIDTH - 78, 549, WIDTH - 66, 561], fill=(34, 197, 94))
        draw.text((WIDTH - 92 - dw, 540), 'getnexiro.com', fill=(56, 189, 248), font=font_footer)
        draw.text((64, 555), right, fill=(148, 163, 184), font=font_footer_sm, anchor='lm', **tkw)
    else:
        draw.ellipse([66, 549, 78, 561], fill=(34, 197, 94))
        draw.text((92, 540), 'getnexiro.com', fill=(56, 189, 248), font=font_footer)
        rw = _tl(draw, right, font_footer_sm, lang)
        draw.text((WIDTH - 64 - rw, 543), right, fill=(148, 163, 184), font=font_footer_sm)

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(out_path), 'JPEG', quality=82, optimize=True, progressive=True)
    return out_path


def static_banner_path(slug, lang='en'):
    suffix = '' if lang in ('en', '', None) else f'-{lang}'
    return STATIC_BANNER_DIR / f'{slug}{suffix}.jpg'


_BANNER_CACHE = {}


def localized_banner_static(slug, lang):
    """Static path ('images/blog/<slug>-fr.jpg') of a committed localized banner, or None."""
    if not slug or not lang or lang == 'en':
        return None
    key = (slug, lang)
    if key not in _BANNER_CACHE:
        path = static_banner_path(slug, lang)
        _BANNER_CACHE[key] = f'images/blog/{path.name}' if path.exists() else None
    return _BANNER_CACHE[key]


def install_blog_banner(slug, title=None, category_slug=None, category_name=None):
    """
    Ensure MEDIA_ROOT/blog/<slug>.jpg exists and matches the committed
    branded banner. Returns the relative media path, or None if no banner
    could be provided.
    """
    rel_path = f'blog/{slug}.jpg'
    media_file = Path(settings.MEDIA_ROOT) / rel_path
    media_file.parent.mkdir(parents=True, exist_ok=True)
    committed = static_banner_path(slug)

    try:
        if committed.exists():
            if not media_file.exists() or not filecmp.cmp(committed, media_file, shallow=False):
                shutil.copyfile(committed, media_file)
            return rel_path
        if media_file.exists() and media_file.stat().st_size > 1000:
            return rel_path
        if title:
            render_banner(title, category_slug or '', category_name or '', media_file)
            return rel_path
    except Exception as exc:  # never break a deploy because of an image
        print(f'Warning: could not install banner for {slug}: {exc}')
    return None
