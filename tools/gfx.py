"""Graphics helpers for The Art of Dying Twice content (brand palette + fonts from kb/main voice)."""
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

import os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts") + "/"
INK = (27, 36, 64)
VIOLET = (74, 63, 107)
EMBER = (224, 101, 58)
GOLD = (242, 181, 68)
SOIL = (14, 13, 12)
BLOSSOM = (243, 238, 230)
MUTED = (165, 158, 150)


def font(name, size, wght=None):
    f = ImageFont.truetype(F + name, size)
    if wght is not None:
        try:
            f.set_variation_by_axes([wght])
        except Exception:
            pass
    return f


def bebas(s): return font("BebasNeue.ttf", s)
def corm(s, w=500): return font("Cormorant.ttf", s, w)
def cormi(s, w=500): return font("CormorantItalic.ttf", s, w)
def courier(s): return font("Courier.ttf", s)
def courierb(s): return font("CourierBold.ttf", s)


def art():
    """Clean cover art panel (from P02)."""
    return Image.open("/home/claude/work/src/P02.jpg").convert("RGB").crop((80, 590, 920, 1240))


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(draw, text, fnt, cx, y, maxw, fill, spacing=1.18, align="center", x0=None, tracking=0):
    """Draw wrapped text; returns bottom y."""
    lines = wrap(draw, text, fnt, maxw)
    asc, desc = fnt.getmetrics()
    lh = int((asc + desc) * spacing)
    for ln in lines:
        w = draw.textlength(ln, font=fnt)
        x = cx - w / 2 if align == "center" else x0
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def text_h(draw, text, fnt, maxw, spacing=1.18):
    asc, desc = fnt.getmetrics()
    return len(wrap(draw, text, fnt, maxw)) * int((asc + desc) * spacing)


def grain(im, amount=10, seed=1):
    rnd = random.Random(seed)
    n = Image.effect_noise(im.size, 40).convert("L")
    n = n.point(lambda v: 128 + (v - 128) * amount // 40)
    return Image.blend(im, Image.merge("RGB", (n, n, n)), 0.06)


def vignette(im, strength=0.65):
    w, h = im.size
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    d.ellipse((-w * 0.25, -h * 0.15, w * 1.25, h * 1.15), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(w // 5))
    dark = Image.new("RGB", (w, h), SOIL)
    return Image.composite(im, Image.blend(im, dark, strength), m)


def gradient(size, top, bottom):
    w, h = size
    g = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / (h - 1)
        g.putpixel((0, y), tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return g.resize((w, h))


def petals(im, n=14, seed=3, color=BLOSSOM, alpha=110, area=None):
    """Scatter soft dogwood-petal shapes."""
    rnd = random.Random(seed)
    w, h = im.size
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = area or (0, 0, w, h)
    for _ in range(n):
        s = rnd.randint(10, 26)
        x, y = rnd.randint(x0, x1), rnd.randint(y0, y1)
        p = Image.new("RGBA", (s * 2, s), (0, 0, 0, 0))
        ImageDraw.Draw(p).ellipse((0, 0, s * 2 - 1, s - 1), fill=color + (alpha,))
        p = p.rotate(rnd.randint(0, 180), expand=True)
        layer.alpha_composite(p, (x, y))
    layer = layer.filter(ImageFilter.GaussianBlur(1.2))
    out = im.convert("RGBA")
    out.alpha_composite(layer)
    return out.convert("RGB")


def footer(draw, w, y, text="THE ART OF DYING TWICE  ·  MORGAN ASTA", fill=MUTED, size=30):
    f = bebas(size)
    tw = draw.textlength(text, font=f)
    draw.text(((w - tw) / 2, y), text, font=f, fill=fill)


def rule(draw, cx, y, w=70, fill=EMBER, t=3):
    draw.rectangle((cx - w / 2, y, cx + w / 2, y + t), fill=fill)
