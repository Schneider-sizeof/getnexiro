"""
Branded project visuals for getNexiro case studies.

Replaces random stock photos with on-brand, illustrative mockups that carry
the getNexiro logo: a homepage browser mockup (cover), a responsive
desktop + phone composition (gallery 1) and an analytics dashboard
(gallery 2). Colours follow the project category.

Images are committed to ``static/images/projects/<slug>[-interface|-dashboard].jpg``
so a deploy never depends on downloads or server fonts. ``seed_data`` and
``generate_project_images --install`` copy them into MEDIA_ROOT.

Regenerate with:
    python manage.py generate_project_images
"""
from pathlib import Path
from urllib.parse import urlparse

from django.conf import settings
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE_DIR = Path(settings.BASE_DIR)
FONT_DIR = BASE_DIR / 'core' / 'assets' / 'fonts'
LOGO_PATH = BASE_DIR / 'static' / 'images' / 'logo_transparent.png'
STATIC_PROJECT_DIR = BASE_DIR / 'static' / 'images' / 'projects'

W, H = 1200, 750          # 16:10, matches the project card ratio
S = 2                     # supersampling factor for smooth edges

VARIANTS = ('cover', 'interface', 'dashboard')

# (primary, secondary) accent per project category slug
CATEGORY_ACCENTS = {
    'healthtech': ((20, 184, 166), (14, 165, 233)),
    'agroexport': ((34, 197, 94), (163, 230, 53)),
    'medlab': ((59, 130, 246), (6, 182, 212)),
    'food': ((245, 158, 11), (239, 68, 68)),
    'saas': ((139, 92, 246), (99, 102, 241)),
    'local-business': ((236, 72, 153), (251, 146, 60)),
    'construction': ((249, 115, 22), (250, 204, 21)),
    'advertising': ((217, 70, 239), (244, 63, 94)),
    'events': ((14, 165, 233), (168, 85, 247)),
}
DEFAULT_ACCENT = ((14, 165, 233), (34, 211, 238))

WHITE = (248, 250, 252)
MUTED = (148, 163, 184)
WINDOW = (11, 17, 31)
WINDOW_BAR = (17, 25, 44)
CARD = (20, 30, 52)


def _font(size, weight='bold'):
    name = 'Inter-Bold.otf' if weight == 'bold' else 'Inter-Medium.otf'
    try:
        return ImageFont.truetype(str(FONT_DIR / name), int(size * S))
    except Exception:
        try:
            return ImageFont.load_default(size=int(size * S))
        except TypeError:  # Pillow < 10.1
            return ImageFont.load_default()


def _s(*vals):
    return tuple(int(v * S) for v in vals)


def _a(rgb, alpha):
    return (*rgb, int(alpha))


def _mix(c1, c2, t):
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


class Canvas:
    """Small drawing helper working in 1x coordinates on a 2x canvas."""

    def __init__(self, accent):
        self.p, self.q = accent
        self.img = Image.new('RGB', _s(W, H), (6, 9, 16))
        self.d = ImageDraw.Draw(self.img, 'RGBA')

    # primitives -----------------------------------------------------------
    def rect(self, x0, y0, x1, y1, r=0, fill=None, outline=None, width=1):
        self.d.rounded_rectangle(_s(x0, y0, x1, y1), radius=int(r * S),
                                 fill=fill, outline=outline, width=int(width * S))

    def ellipse(self, x0, y0, x1, y1, fill=None, outline=None, width=1):
        self.d.ellipse(_s(x0, y0, x1, y1), fill=fill, outline=outline, width=int(width * S))

    def bar(self, x, y, w, h=10, color=None, alpha=60):
        self.rect(x, y, x + w, y + h, r=h / 2, fill=_a(color or MUTED, alpha))

    def text(self, x, y, s, size, weight='bold', fill=WHITE, anchor='la'):
        self.d.text(_s(x, y), s, font=_font(size, weight), fill=fill, anchor=anchor)

    def textlen(self, s, size, weight='bold'):
        return self.d.textlength(s, font=_font(size, weight)) / S

    def wrap(self, s, size, max_w, max_lines, weight='bold'):
        words, lines, cur = s.split(), [], ''
        for w in words:
            trial = f'{cur} {w}'.strip()
            if self.textlen(trial, size, weight) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        if len(lines) > max_lines:
            lines = lines[:max_lines]
            last = lines[-1]
            while self.textlen(last + '…', size, weight) > max_w and ' ' in last:
                last = last.rsplit(' ', 1)[0]
            lines[-1] = last.rstrip(',:;—-&') + '…'
        return lines

    def gradient_rect(self, x0, y0, x1, y1, c0, c1, r=0, alpha=255, horizontal=True):
        w, h = int((x1 - x0) * S), int((y1 - y0) * S)
        if w <= 0 or h <= 0:
            return
        grad = Image.new('RGBA', (w, h))
        gd = ImageDraw.Draw(grad)
        steps = w if horizontal else h
        for i in range(steps):
            col = _mix(c0, c1, i / max(steps - 1, 1))
            if horizontal:
                gd.line([(i, 0), (i, h)], fill=(*col, alpha))
            else:
                gd.line([(0, i), (w, i)], fill=(*col, alpha))
        mask = Image.new('L', (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=int(r * S), fill=255)
        alpha_ch = Image.composite(grad.getchannel('A'), Image.new('L', (w, h), 0), mask)
        grad.putalpha(alpha_ch)
        self.img.paste(grad, _s(x0, y0), grad)

    def shadow(self, x0, y0, x1, y1, r=18, blur=40, alpha=170, dy=24):
        layer = Image.new('RGBA', self.img.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).rounded_rectangle(_s(x0, y0 + dy, x1, y1 + dy), radius=int(r * S),
                                                fill=(0, 0, 0, alpha))
        layer = layer.filter(ImageFilter.GaussianBlur(blur * S))
        self.img.paste(layer, (0, 0), layer)

    def glow(self, cx, cy, radius, color, alpha=120):
        layer = Image.new('RGBA', self.img.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).ellipse(_s(cx - radius, cy - radius, cx + radius, cy + radius),
                                      fill=(*color, alpha))
        layer = layer.filter(ImageFilter.GaussianBlur(radius * 0.55 * S))
        self.img.paste(layer, (0, 0), layer)

    # composite pieces -----------------------------------------------------
    def background(self):
        self.gradient_rect(0, 0, W, H, (6, 9, 18), _mix((6, 9, 18), self.p, 0.28), horizontal=False)
        self.glow(150, 90, 260, self.p, 110)
        self.glow(1080, 700, 300, self.q, 90)
        for gx in range(30, W, 34):           # subtle dot grid
            for gy in range(30, H, 34):
                self.ellipse(gx - 1, gy - 1, gx + 1, gy + 1, fill=(255, 255, 255, 18))

    def window(self, x0, y0, x1, y1, url, r=18):
        self.shadow(x0, y0, x1, y1, r=r)
        self.rect(x0, y0, x1, y1, r=r, fill=WINDOW, outline=_a(self.p, 90), width=1.5)
        self.rect(x0 + 1, y0 + 1, x1 - 1, y0 + 44, r=r, fill=WINDOW_BAR)
        self.d.rectangle(_s(x0 + 1, y0 + 30, x1 - 1, y0 + 44), fill=WINDOW_BAR)
        for i, col in enumerate(((248, 113, 113), (251, 191, 36), (52, 211, 153))):
            cx = x0 + 26 + i * 20
            self.ellipse(cx - 6, y0 + 16, cx + 6, y0 + 28, fill=col)
        uw = min(440, (x1 - x0) * 0.5)
        ux = (x0 + x1) / 2 - uw / 2
        self.rect(ux, y0 + 10, ux + uw, y0 + 34, r=12, fill=(8, 12, 22))
        self.ellipse(ux + 14, y0 + 18, ux + 22, y0 + 26, fill=_a(self.p, 230))
        url_size = 13
        shown = url
        while self.textlen(shown, url_size, 'medium') > uw - 50 and len(shown) > 8:
            shown = shown[:-2]
        if shown != url:
            shown = shown.rstrip('.-/') + '…'
        self.text(ux + 30, y0 + 22, shown, url_size, 'medium', fill=_a(MUTED, 255), anchor='lm')

    def brand_mark(self, x, y, size, letter):
        self.gradient_rect(x, y, x + size, y + size, self.p, self.q, r=size * 0.28)
        self.text(x + size / 2, y + size / 2 + 1, letter, size * 0.55, fill=WHITE, anchor='mm')

    def site_nav(self, x0, x1, y, brand, compact=False, burger=True):
        self.brand_mark(x0, y, 30, brand[:1].upper())
        max_brand = 200 if not compact else 120
        name = brand
        while self.textlen(name, 17) > max_brand and len(name) > 4:
            name = name[:-1]
        if name != brand:
            name = name.rstrip() + '…'
        self.text(x0 + 42, y + 15, name, 17, fill=WHITE, anchor='lm')
        if compact:
            if not burger:
                return
            for i in range(3):
                self.bar(x1 - 26, y + 6 + i * 8, 22, 4, WHITE, 170)
            return
        bx = x1 - 128
        self.rect(bx, y + 1, x1, y + 31, r=15, fill=_a(self.p, 255))
        self.bar(bx + 28, y + 12, 72, 8, WHITE, 230)
        mx = bx - 30
        for w in (54, 62, 48, 58):
            mx -= w + 22
            self.bar(mx, y + 11, w, 9, MUTED, 90)

    def badge(self, x1, y1):
        """'getNexiro' logo pill anchored at its bottom-right corner."""
        try:
            logo = Image.open(LOGO_PATH).convert('RGBA')
        except Exception:
            return
        lh = 40
        lw = int(logo.width * lh / logo.height)
        pw, ph = lw + 36, lh + 22
        x0, y0 = x1 - pw, y1 - ph
        self.shadow(x0, y0, x1, y1, r=ph / 2, blur=16, alpha=150, dy=8)
        self.rect(x0, y0, x1, y1, r=ph / 2, fill=(8, 12, 22, 238), outline=_a(self.q, 140), width=1.5)
        logo = logo.resize(_s(lw, lh), Image.LANCZOS)
        self.img.paste(logo, _s(x0 + 18, y0 + 11), logo)

    def finish(self, out_path):
        out_path = Path(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        self.img.resize((W, H), Image.LANCZOS).save(out_path, 'JPEG', quality=86,
                                                    optimize=True, progressive=True)
        return out_path


# ── layouts ───────────────────────────────────────────────────────────────

def _render_cover(c, info):
    x0, y0, x1, y1 = 100, 64, 1100, 812
    c.window(x0, y0, x1, y1, info['url'])
    c.site_nav(x0 + 44, x1 - 44, y0 + 70, info['brand'])
    c.d.line(_s(x0, y0 + 124, x1, y0 + 124), fill=(255, 255, 255, 14), width=S)

    # hero copy
    hx, hy = x0 + 50, y0 + 168
    kicker = info['category'].upper()
    kw = c.textlen(kicker, 12) + 28
    c.rect(hx, hy, hx + kw, hy + 28, r=14, fill=_a(c.p, 40), outline=_a(c.p, 120))
    c.text(hx + 14, hy + 14, kicker, 12, fill=_a(_mix(c.p, WHITE, 0.45), 255), anchor='lm')
    lines = c.wrap(info['headline'], 44, 440, 3)
    ty = hy + 52
    for line in lines:
        c.text(hx, ty, line, 44, fill=WHITE)
        ty += 54
    ty += 10
    c.bar(hx, ty, 400, 12, MUTED, 70)
    c.bar(hx, ty + 24, 330, 12, MUTED, 55)
    by = ty + 62
    c.gradient_rect(hx, by, hx + 170, by + 48, c.p, c.q, r=24)
    c.bar(hx + 40, by + 19, 90, 10, WHITE, 235)
    c.rect(hx + 186, by, hx + 340, by + 48, r=24, outline=_a(WHITE, 60), width=1.5)
    c.bar(hx + 220, by + 19, 86, 10, WHITE, 120)

    # hero illustration
    ix0, iy0, ix1, iy1 = x0 + 540, y0 + 160, x1 - 46, y0 + 500
    c.gradient_rect(ix0, iy0, ix1, iy1, _mix(c.p, WINDOW, 0.55), _mix(c.q, WINDOW, 0.6), r=22)
    c.ellipse(ix1 - 250, iy0 + 40, ix1 - 40, iy0 + 250, fill=_a(c.q, 70))
    c.ellipse(ix0 + 40, iy1 - 150, ix0 + 160, iy1 - 30, fill=_a(c.p, 80))
    # floating card with a line chart
    fx, fy = ix0 + 36, iy0 + 40
    c.rect(fx, fy, fx + 240, fy + 150, r=16, fill=(255, 255, 255, 235))
    c.bar(fx + 20, fy + 20, 90, 10, (30, 41, 59), 200)
    pts = [(0, 18), (35, 34), (70, 28), (105, 50), (140, 44), (175, 66), (200, 74)]
    poly = [(fx + 20 + px, fy + 110 - py) for px, py in pts]
    c.d.line([_s(*pt) for pt in poly], fill=_a(c.p, 255), width=4 * S, joint='curve')
    for pt in poly[-1:]:
        c.ellipse(pt[0] - 6, pt[1] - 6, pt[0] + 6, pt[1] + 6, fill=_a(c.q, 255))
    # floating stat card
    sx, sy = ix1 - 230, iy1 - 120
    c.rect(sx, sy, sx + 200, sy + 86, r=16, fill=(8, 12, 22, 230), outline=_a(c.q, 120))
    c.brand_mark(sx + 18, sy + 22, 42, info['brand'][:1].upper())
    c.bar(sx + 74, sy + 26, 100, 10, WHITE, 200)
    c.bar(sx + 74, sy + 48, 70, 10, c.q, 200)

    # feature cards row
    fy0 = y0 + 540
    cw = (x1 - x0 - 100 - 2 * 24) / 3
    for i in range(3):
        cx0 = x0 + 50 + i * (cw + 24)
        c.rect(cx0, fy0, cx0 + cw, fy0 + 150, r=16, fill=CARD, outline=(255, 255, 255, 16))
        c.rect(cx0 + 22, fy0 + 22, cx0 + 66, fy0 + 66, r=12, fill=_a(c.p if i != 1 else c.q, 60))
        c.ellipse(cx0 + 36, fy0 + 36, cx0 + 52, fy0 + 52, fill=_a(c.p if i != 1 else c.q, 255))
        c.bar(cx0 + 22, fy0 + 88, cw * 0.55, 11, WHITE, 170)
        c.bar(cx0 + 22, fy0 + 110, cw * 0.75, 9, MUTED, 70)

    c.badge(W - 34, H - 30)


def _render_interface(c, info):
    # desktop window (services / listing page)
    x0, y0, x1, y1 = 60, 84, 860, 690
    c.window(x0, y0, x1, y1, info['url'])
    c.site_nav(x0 + 34, x1 - 34, y0 + 64, info['brand'])
    c.gradient_rect(x0 + 34, y0 + 120, x1 - 34, y0 + 250, _mix(c.p, WINDOW, 0.45), _mix(c.q, WINDOW, 0.55), r=16)
    lines = c.wrap(info['headline'], 30, 470, 2)
    ty = y0 + 148
    for line in lines:
        c.text(x0 + 64, ty, line, 30, fill=WHITE)
        ty += 38
    c.bar(x0 + 64, ty + 8, 300, 10, WHITE, 120)
    cols, gap = 3, 20
    cw = (x1 - x0 - 68 - gap * (cols - 1)) / cols
    for row in range(2):
        for col in range(cols):
            cx0 = x0 + 34 + col * (cw + gap)
            cy0 = y0 + 276 + row * 160
            c.rect(cx0, cy0, cx0 + cw, cy0 + 140, r=14, fill=CARD, outline=(255, 255, 255, 14))
            accent = c.p if (row + col) % 2 == 0 else c.q
            c.gradient_rect(cx0 + 12, cy0 + 12, cx0 + cw - 12, cy0 + 70, _mix(accent, CARD, 0.35), _mix(accent, CARD, 0.75), r=10)
            c.bar(cx0 + 14, cy0 + 86, cw * 0.6, 10, WHITE, 160)
            c.bar(cx0 + 14, cy0 + 108, cw * 0.4, 9, accent, 170)

    # phone mockup
    px0, py0, px1, py1 = 890, 118, 1146, 652
    c.shadow(px0, py0, px1, py1, r=40, blur=30)
    c.rect(px0, py0, px1, py1, r=40, fill=(2, 4, 10), outline=_a(c.q, 120), width=2)
    sx0, sy0, sx1, sy1 = px0 + 12, py0 + 12, px1 - 12, py1 - 12
    c.rect(sx0, sy0, sx1, sy1, r=30, fill=WINDOW)
    c.rect((px0 + px1) / 2 - 40, sy0 + 10, (px0 + px1) / 2 + 40, sy0 + 30, r=10, fill=(2, 4, 10))
    c.site_nav(sx0 + 16, sx1 - 16, sy0 + 46, info['brand'], compact=True)
    c.gradient_rect(sx0 + 14, sy0 + 96, sx1 - 14, sy0 + 236, c.p, c.q, r=18, alpha=210)
    mlines = c.wrap(info['headline'], 19, sx1 - sx0 - 56, 3)
    my = sy0 + 118
    for line in mlines:
        c.text(sx0 + 28, my, line, 19, fill=WHITE)
        my += 25
    c.rect(sx0 + 28, sy0 + 192, sx0 + 128, sy0 + 222, r=15, fill=(255, 255, 255, 240))
    c.bar(sx0 + 46, sy0 + 203, 64, 8, (15, 23, 42), 220)
    for i in range(2):
        cy0 = sy0 + 256 + i * 112
        c.rect(sx0 + 14, cy0, sx1 - 14, cy0 + 96, r=14, fill=CARD)
        c.rect(sx0 + 28, cy0 + 18, sx0 + 88, cy0 + 78, r=12, fill=_a(c.q if i else c.p, 90))
        c.bar(sx0 + 102, cy0 + 28, 92, 10, WHITE, 170)
        c.bar(sx0 + 102, cy0 + 52, 64, 9, MUTED, 90)

    c.badge(W - 34, H - 24)


def _render_dashboard(c, info):
    x0, y0, x1, y1 = 80, 60, 1120, 800
    c.window(x0, y0, x1, y1, info['url'] + '/dashboard')
    # sidebar
    sb1 = x0 + 210
    c.d.rectangle(_s(x0 + 1, y0 + 45, sb1, y1 - 1), fill=(9, 14, 26))
    c.site_nav(x0 + 22, sb1 - 20, y0 + 70, info['brand'], compact=True, burger=False)
    for i in range(6):
        my = y0 + 140 + i * 46
        if i == 0:
            c.rect(x0 + 16, my - 10, sb1 - 16, my + 26, r=10, fill=_a(c.p, 45))
        c.rect(x0 + 30, my, x0 + 46, my + 16, r=5, fill=_a(c.p if i == 0 else MUTED, 230 if i == 0 else 90))
        c.bar(x0 + 58, my + 3, 90 - (i % 3) * 14, 10, WHITE if i == 0 else MUTED, 220 if i == 0 else 90)

    mx0, mx1 = sb1 + 30, x1 - 30
    c.text(mx0, y0 + 76, info['brand'], 24, fill=WHITE)
    c.bar(mx0, y0 + 112, 180, 10, MUTED, 80)
    c.rect(mx1 - 150, y0 + 72, mx1, y0 + 108, r=18, fill=_a(c.p, 255))
    c.bar(mx1 - 118, y0 + 85, 86, 9, WHITE, 230)

    # stat cards
    cw = (mx1 - mx0 - 3 * 18) / 4
    for i in range(4):
        sx = mx0 + i * (cw + 18)
        sy = y0 + 144
        accent = (c.p, c.q, (52, 211, 153), (251, 191, 36))[i]
        c.rect(sx, sy, sx + cw, sy + 110, r=14, fill=CARD, outline=(255, 255, 255, 14))
        c.rect(sx + 16, sy + 16, sx + 48, sy + 48, r=9, fill=_a(accent, 60))
        c.ellipse(sx + 26, sy + 26, sx + 38, sy + 38, fill=_a(accent, 255))
        c.bar(sx + 16, sy + 64, cw * 0.55, 14, WHITE, 200)
        c.bar(sx + 16, sy + 88, cw * 0.35, 8, accent, 180)

    # main chart
    gx0, gy0, gx1, gy1 = mx0, y0 + 278, mx0 + (mx1 - mx0) * 0.64, y0 + 560
    c.rect(gx0, gy0, gx1, gy1, r=16, fill=CARD, outline=(255, 255, 255, 14))
    c.bar(gx0 + 22, gy0 + 22, 150, 11, WHITE, 180)
    for k in range(4):
        ly = gy0 + 80 + k * 46
        c.d.line(_s(gx0 + 22, ly, gx1 - 22, ly), fill=(255, 255, 255, 14), width=S)
    vals = [0.35, 0.42, 0.38, 0.55, 0.5, 0.62, 0.58, 0.72, 0.68, 0.8, 0.76, 0.9]
    cx0, cx1, cyb, cyt = gx0 + 30, gx1 - 30, gy1 - 30, gy0 + 70
    step = (cx1 - cx0) / (len(vals) - 1)
    pts = [(cx0 + i * step, cyb - v * (cyb - cyt)) for i, v in enumerate(vals)]
    area = Image.new('RGBA', c.img.size, (0, 0, 0, 0))
    ImageDraw.Draw(area).polygon([_s(*p) for p in pts] + [_s(cx1, cyb), _s(cx0, cyb)], fill=(*c.p, 70))
    c.img.paste(area, (0, 0), area)
    c.d.line([_s(*p) for p in pts], fill=_a(c.p, 255), width=4 * S, joint='curve')
    bw = step * 0.45
    for i, v in enumerate(vals):
        bx = cx0 + i * step - bw / 2
        c.rect(bx, cyb - v * 0.45 * (cyb - cyt), bx + bw, cyb, r=4, fill=_a(c.q, 70))

    # donut
    dx0, dy0, dx1, dy1 = gx1 + 18, gy0, mx1, gy1
    c.rect(dx0, dy0, dx1, dy1, r=16, fill=CARD, outline=(255, 255, 255, 14))
    c.bar(dx0 + 22, dy0 + 22, 110, 11, WHITE, 180)
    ccx, ccy, rr = (dx0 + dx1) / 2, dy0 + 150, 76
    box = _s(ccx - rr, ccy - rr, ccx + rr, ccy + rr)
    c.d.arc(box, 0, 360, fill=(255, 255, 255, 22), width=22 * S)
    c.d.arc(box, -90, 160, fill=_a(c.p, 255), width=22 * S)
    c.d.arc(box, 166, 240, fill=_a(c.q, 255), width=22 * S)
    for k, col in enumerate((c.p, c.q)):
        ly = dy0 + 248 + k * 0
        lx = dx0 + 26 + k * 110
        c.ellipse(lx, ly, lx + 12, ly + 12, fill=_a(col, 255))
        c.bar(lx + 20, ly + 1, 60, 9, MUTED, 110)

    # table rows
    ty0 = y0 + 580
    c.rect(mx0, ty0, mx1, y1 + 40, r=16, fill=CARD, outline=(255, 255, 255, 14))
    for r_ in range(3):
        ry = ty0 + 28 + r_ * 44
        c.ellipse(mx0 + 22, ry - 2, mx0 + 48, ry + 24, fill=_a(c.p if r_ % 2 == 0 else c.q, 120))
        c.bar(mx0 + 64, ry + 6, 160, 10, WHITE, 150)
        c.bar(mx0 + 300, ry + 6, 120, 10, MUTED, 80)
        c.bar(mx0 + 480, ry + 6, 90, 10, MUTED, 80)
        c.rect(mx1 - 110, ry, mx1 - 24, ry + 22, r=11, fill=_a((52, 211, 153), 60))
        c.bar(mx1 - 94, ry + 7, 54, 8, (52, 211, 153), 230)

    c.badge(W - 34, H - 26)


_LAYOUTS = {'cover': _render_cover, 'interface': _render_interface, 'dashboard': _render_dashboard}


# ── public API ────────────────────────────────────────────────────────────

def project_info(project):
    """Collect the text a mockup needs from a Project instance."""
    title = (getattr(project, 'title_en', None) or project.title or '').strip()
    brand = title.split(' — ')[0].split(' - ')[0].strip() or 'Project'
    if brand.isupper() and len(brand) > 12:
        brand = brand.title()
    if ' — ' not in title and len(brand) > 16:
        brand = brand.split()[0]
    headline = title.split(' — ')[1].strip() if ' — ' in title else title
    if headline.isupper():
        headline = headline.title()
    category = ''
    if getattr(project, 'category', None):
        category = (getattr(project.category, 'name_en', None) or project.category.name or '').strip()
    url = ''
    live = (project.live_url or '').strip()
    host = urlparse(live).netloc.lower().removeprefix('www.') if live else ''
    if host and 'github.com' not in host:
        url = host
    else:
        url = f'getnexiro.com/work/{project.slug}'
    return {
        'brand': brand,
        'headline': headline,
        'category': category or 'Case Study',
        'url': url,
        'cat_slug': project.category.slug if getattr(project, 'category', None) else '',
    }


def static_path(slug, variant='cover'):
    suffix = '' if variant == 'cover' else f'-{variant}'
    return STATIC_PROJECT_DIR / f'{slug}{suffix}.jpg'


def render_project_image(project, variant, out_path=None):
    info = project_info(project)
    canvas = Canvas(CATEGORY_ACCENTS.get(info['cat_slug'], DEFAULT_ACCENT))
    canvas.background()
    _LAYOUTS[variant](canvas, info)
    return canvas.finish(out_path or static_path(project.slug, variant))


def branded_image_file(slug, variant='cover'):
    """Return a ContentFile of the committed branded image, or None."""
    from django.core.files.base import ContentFile

    path = static_path(slug, variant)
    if path.exists() and path.stat().st_size > 0:
        return ContentFile(path.read_bytes(), name=path.name)
    return None


# ── client wordmarks ──────────────────────────────────────────────────────

STATIC_CLIENT_DIR = BASE_DIR / 'static' / 'images' / 'clients'

CLIENT_ACCENTS = {
    'medicenters': 'healthtech',
    'capersmed': 'agroexport',
    'laboratoire': 'medlab',
    'vinaigre': 'food',
}


def render_client_logo(name, out_path, accent_key=''):
    """Clean wordmark (transparent PNG) for the 'Trusted by' strip.

    Dark navy text so it reads on the white logo tiles; replace with the
    client's real logo in the admin whenever one is available.
    """
    p, q = CATEGORY_ACCENTS.get(accent_key, DEFAULT_ACCENT)
    w, h = 560, 160
    img = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, 'RGBA')

    def f(size, weight='bold'):
        name_ = 'Inter-Bold.otf' if weight == 'bold' else 'Inter-Medium.otf'
        try:
            return ImageFont.truetype(str(FONT_DIR / name_), size * 2)
        except Exception:
            return ImageFont.load_default()

    # gradient mark
    m = 112
    mark = Image.new('RGBA', (m * 2, m * 2))
    md = ImageDraw.Draw(mark)
    for i in range(m * 2):
        md.line([(i, 0), (i, m * 2)], fill=(*_mix(p, q, i / (m * 2 - 1)), 255))
    mask = Image.new('L', (m * 2, m * 2), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, m * 2 - 1, m * 2 - 1), radius=60, fill=255)
    mark.putalpha(mask)
    ImageDraw.Draw(mark).text((m, m + 4), name[:1].upper(), font=f(64), fill=(255, 255, 255, 255), anchor='mm')
    img.paste(mark, (8, (h * 2 - m * 2) // 2), mark)

    words = name.split()
    first, rest = (words[0], ' '.join(words[1:])) if len(name) > 12 and len(words) > 1 else (name, '')
    tx = m * 2 + 40
    size = 64
    while d.textlength(first, font=f(size)) > (w * 2 - tx - 10) and size > 30:
        size -= 2
    navy = (15, 23, 42, 255)
    if rest:
        d.text((tx, h - 8), first, font=f(size), fill=navy, anchor='ls')
        d.text((tx + 2, h + 22), rest.upper(), font=f(26, 'medium'), fill=(*_mix(p, (15, 23, 42), 0.35), 255), anchor='lt')
    else:
        d.text((tx, h + 4), first, font=f(size), fill=navy, anchor='lm')
    img = img.crop(img.getbbox()) if img.getbbox() else img
    img.thumbnail((w, h), Image.LANCZOS)
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, 'PNG', optimize=True)
    return out_path


def branded_client_logo(name, filename):
    """ContentFile for a client logo: committed wordmark, rendered on demand."""
    from django.core.files.base import ContentFile

    stem = Path(filename).stem
    path = STATIC_CLIENT_DIR / f'{stem}.png'
    if not path.exists():
        try:
            render_client_logo(name, path, CLIENT_ACCENTS.get(stem, ''))
        except Exception:
            return None
    return ContentFile(path.read_bytes(), name=path.name)
