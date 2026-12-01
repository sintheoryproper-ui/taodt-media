import sys
sys.path.insert(0, "/home/claude/work")
from gfx import *
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import os

OUT = "/home/claude/work/out/img"
os.makedirs(OUT, exist_ok=True)
D = "20261201"
W, H = 1080, 1350


# ---------- Quote card 1: soil-black typographic, ember accent (Q17, Wren, SAFE) ----------
def quote_soil():
    im = gradient((W, H), (24, 22, 20), SOIL)
    d = ImageDraw.Draw(im)
    q = "Rage was loud, and loud got you buried."
    f = corm(128, 600)
    lines = wrap(d, q, f, W - 220)
    total = 60 + len(lines) * 140 + 90
    y = (H - total) // 2 - 40
    d.text((110, y), "CHAPTER SIX", font=bebas(38), fill=EMBER)
    rule(d, 110 + 35, y + 50, 70)
    y += 110
    for ln in lines:
        d.text((110, y), ln, font=f, fill=BLOSSOM)
        y += 140
    d.text((110, y + 40), "Wren Delmonte", font=cormi(52, 500), fill=GOLD)
    footer(d, W, H - 110)
    im = grain(vignette(im, 0.4))
    im.save(f"{OUT}/Q{D}_01.jpg", quality=92)


# ---------- Quote card 2: case-file / evidence look (Q24, Sam, SAFE) ----------
def quote_file():
    im = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(im)
    # paper sheet
    paper = Image.new("RGB", (860, 980), (233, 224, 205))
    pd = ImageDraw.Draw(paper)
    for i in range(0, 980, 46):
        pd.line((0, i, 860, i), fill=(222, 212, 192), width=1)
    pd.text((60, 60), "CASE FILE  ·  AURLAND", font=courierb(34), fill=(60, 52, 44))
    pd.text((60, 108), "SUBJECT: STONE, SAMUEL", font=courier(30), fill=(90, 80, 70))
    pd.line((60, 160, 800, 160), fill=(120, 108, 95), width=2)
    q = "“Money fixes everything. It always has.”"
    y = 250
    fq = courierb(62)
    for ln in wrap(pd, q, fq, 740):
        pd.text((60, y), ln, font=fq, fill=(28, 26, 24))
        y += 84
    # stamp
    st = Image.new("RGBA", (470, 140), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rectangle((4, 4, 466, 136), outline=EMBER + (230,), width=8)
    fs = bebas(110)
    tw = sd.textlength("INACTIVE", font=fs)
    sd.text(((470 - tw) / 2, 10), "INACTIVE", font=fs, fill=EMBER + (230,))
    st = st.rotate(-12, expand=True, resample=Image.BICUBIC)
    paper = paper.convert("RGBA")
    paper.alpha_composite(st, (330, 700))
    paper = paper.convert("RGB")
    # shadow + place
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((120, 150, 120 + 860, 150 + 980), fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    base = im.convert("RGBA")
    base.alpha_composite(sh)
    paper = paper.rotate(1.2, expand=True, resample=Image.BICUBIC, fillcolor=INK)
    base = base.convert("RGB")
    base.paste(paper, (100, 120))
    d = ImageDraw.Draw(base)
    footer(d, W, H - 105, fill=(190, 184, 200))
    base = grain(vignette(base, 0.35))
    base.save(f"{OUT}/Q{D}_02.jpg", quality=92)


# ---------- Carousel: "How a town makes a woman disappear" (The Machine, MILD) ----------
def car_bg(seed):
    a = art().resize((W, int(W * 650 / 840)))
    bg = a.resize((W, H)).filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.38)
    return grain(vignette(bg, 0.5), seed=seed)


def car_slide(n, kicker, title, quote=None, who=None):
    im = car_bg(n)
    d = ImageDraw.Draw(im)
    ft, fq = bebas(150), cormi(70)
    th = text_h(d, title, ft, W - 200, 1.0); qh = text_h(d, quote, fq, W - 260)
    y = (H - (90 + th + 70 + qh + 70)) // 2 - 30
    d.text((100, y), kicker, font=bebas(46), fill=EMBER)
    rule(d, 135, y + 58, 70)
    y = block(d, title, ft, 0, y + 100, W - 200, BLOSSOM, spacing=1.0, align="left", x0=100)
    y += 60
    d.rectangle((100, y + 10, 107, y + qh - 10), fill=GOLD)
    y2 = block(d, quote, fq, 0, y, W - 260, (232, 226, 214), align="left", x0=145)
    d.text((145, y2 + 20), who, font=bebas(38), fill=MUTED)
    d.text((W - 150, H - 120), f"{n}/5", font=bebas(40), fill=MUTED)
    footer(d, W, H - 112, size=28) if n == 1 else None
    im.save(f"{OUT}/K{D}_01_{n}.jpg", quality=92)


def carousel():
    # slide 1 hook
    im = car_bg(11)
    d = ImageDraw.Draw(im)
    a = art().resize((700, int(700 * 650 / 840)))
    im.paste(a, ((W - 700) // 2, 170))
    y = block(d, "HOW A TOWN MAKES A WOMAN DISAPPEAR", bebas(120), W / 2, 170 + a.height + 70, W - 180, BLOSSOM, spacing=1.0)
    d.text(((W - d.textlength("Three people. One cover-up. Swipe.", font=cormi(50))) / 2, y + 30),
           "Three people. One cover-up. Swipe.", font=cormi(50), fill=GOLD)
    d.text((W - 150, H - 120), "1/5", font=bebas(40), fill=MUTED)
    im.save(f"{OUT}/K{D}_01_1.jpg", quality=92)
    car_slide(2, "THE DEPUTY", "BURIES THE FILE.",
              "what the work was, was making a true thing untrue.", "DONNIE FRENCH · CHAPTER FIVE")
    car_slide(3, "THE NEWS ANCHOR", "IS PAID TO KILL THE STORY.",
              "Stories don't close doors. People close doors.", "STEPHANIE MEYERS · CHAPTER FOUR")
    car_slide(4, "THE FIXER", "MOVES THE MONEY.",
              "Money fixes everything. It always has.", "SAM STONE · CHAPTER NINE")
    # slide 5 close
    im = car_bg(15)
    d = ImageDraw.Draw(im)
    d.text((100, 150), "AND THE WOMAN THEY BURIED", font=bebas(40), fill=EMBER)
    rule(d, 135, 205, 70)
    y = block(d, "SPENDS A YEAR MAPPING ALL OF IT.", bebas(118), 0, 300, W - 200, BLOSSOM, spacing=1.0, align="left", x0=100)
    y = block(d, "Presumed dead. Perfectly positioned.", cormi(58), 0, y + 50, W - 200, GOLD, align="left", x0=100)
    d.rectangle((100, H - 420, W - 100, H - 418), fill=(90, 84, 100))
    d.text((100, H - 380), "THE ART OF DYING TWICE", font=bebas(84), fill=BLOSSOM)
    d.text((100, H - 290), "Morgan Asta  ·  A revenge thriller  ·  On Amazon", font=corm(46, 600), fill=(220, 214, 204))
    d.text((100, H - 225), "Free with Kindle Unlimited", font=corm(46, 600), fill=GOLD)
    d.text((W - 150, H - 120), "5/5", font=bebas(40), fill=MUTED)
    im.save(f"{OUT}/K{D}_01_5.jpg", quality=92)


# ---------- Pinterest pin 1000x1500 ----------
def pin():
    PW, PH = 1000, 1500
    im = gradient((PW, PH), INK, SOIL)
    d = ImageDraw.Draw(im)
    y = block(d, "REVENGE THRILLER BOOKS YOU CAN FINISH IN ONE NIGHT", bebas(112), PW / 2, 110, PW - 140, BLOSSOM, spacing=1.0)
    rule(d, PW / 2, y + 20, 90)
    a = art().resize((740, int(740 * 650 / 840)))
    top = y + 60
    im.paste(a, ((PW - 740) // 2, top))
    d = ImageDraw.Draw(im)
    yy = top + a.height + 45
    yy = block(d, "She woke up in a shallow grave. Then she stayed dead.", cormi(52), PW / 2, yy, PW - 160, (230, 224, 212))
    d.text(((PW - d.textlength("THE ART OF DYING TWICE  ·  MORGAN ASTA", font=bebas(46))) / 2, PH - 150),
           "THE ART OF DYING TWICE  ·  MORGAN ASTA", font=bebas(46), fill=GOLD)
    d.text(((PW - d.textlength("A two-hour read  ·  On Amazon", font=corm(40, 600))) / 2, PH - 90),
           "A two-hour read  ·  On Amazon", font=corm(40, 600), fill=(200, 194, 186))
    im = grain(im)
    im.save(f"{OUT}/P{D}_01.jpg", quality=92)


quote_soil(); quote_file(); carousel(); pin()
print(sorted(os.listdir(OUT)))
