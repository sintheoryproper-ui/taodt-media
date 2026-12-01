import sys, os, subprocess
sys.path.insert(0, "/home/claude/work")
from gfx import *
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920
TMP = "/home/claude/work/tmp"; OUT = "/home/claude/work/out/v"
os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True)
D = "20261201"
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", "-r", "30"]


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def end_card(path):
    im = gradient((W, H), INK, SOIL)
    d = ImageDraw.Draw(im)
    a = art().resize((780, int(780 * 650 / 840)))
    im.paste(a, ((W - 780) // 2, 420))
    y = 420 + a.height + 80
    for txt, f, c in [("THE ART OF DYING TWICE", bebas(110), BLOSSOM), ("Morgan Asta", cormi(66), GOLD)]:
        d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=c); y += 125
    for txt in ["A revenge thriller  ·  On Amazon", "Free with Kindle Unlimited"]:
        f = corm(52, 600)
        d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=(220, 214, 204)); y += 70
    grain(im).save(path)


def hook_png(path, big, small):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fb, fs = bebas(132), cormi(64)
    hb = text_h(d, big, fb, W - 160, 1.0); hs = text_h(d, small, fs, W - 200)
    panel_h = 1000
    pad = gradient((W, panel_h), INK, SOIL).convert("RGBA")
    mask = Image.new("L", (W, panel_h), 255)
    ImageDraw.Draw(mask).rectangle((0, panel_h - 120, W, panel_h), fill=0)
    mask = mask.filter(ImageFilter.GaussianBlur(40))
    pad.putalpha(mask)
    im.alpha_composite(pad, (0, 0))
    top = (panel_h - (hb + 45 + hs)) // 2 - 20
    y = block(d, big, fb, W / 2, top, W - 160, BLOSSOM, spacing=1.0)
    rule(d, W / 2, y + 10, 80)
    block(d, small, fs, W / 2, y + 35, W - 200, GOLD)
    im.save(path)


# ---------- Video 1: V01 variation (push-in, grade, new hook, end card) ----------
def video1():
    hook_png(f"{TMP}/h1.png", "THEY BURIED HER SHALLOW.", "That was their first mistake.")
    end_card(f"{TMP}/end.png")
    src = "/home/claude/work/src/V01.mp4"
    dur = 15.5  # trim: start at 0.6s, 15.5s body
    run(["ffmpeg", "-y", "-ss", "0.6", "-t", str(dur), "-i", src, "-i", f"{TMP}/h1.png",
         "-filter_complex",
         f"[0:v]scale={W}:{H},zoompan=z='min(1+0.0009*on,1.14)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps=30,"
         "eq=contrast=1.06:saturation=1.12:gamma_r=1.03[v];"
         "[1:v]format=rgba,fade=t=out:st=2.8:d=0.3:alpha=1[h];"
         "[v][h]overlay=0:0:enable='lte(t,3.1)'[o]",
         "-map", "[o]", "-map", "0:a", *ENC, "-c:a", "aac", "-b:a", "128k", f"{TMP}/body1.mp4"])
    run(["ffmpeg", "-y", "-loop", "1", "-t", "2", "-i", f"{TMP}/end.png", "-f", "lavfi", "-t", "2", "-i", "anullsrc=r=44100:cl=stereo",
         "-vf", "fade=t=in:st=0:d=0.35", *ENC, "-c:a", "aac", "-b:a", "128k", "-shortest", f"{TMP}/end1.mp4"])
    concat(f"{TMP}/body1.mp4", f"{TMP}/end1.mp4", f"{OUT}/S{D}_01.mp4")


def concat(a, b, out):
    run(["ffmpeg", "-y", "-i", a, "-i", b, "-filter_complex",
         "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]",
         *ENC, "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out])


# ---------- Video 2: new motion graphic "the case file" (Q15, Donnie, SAFE) ----------
def video2():
    fps, secs = 30, 10
    n = fps * secs
    lines = ["AURLAND", "CASE FILE", "", "SUBJECT: DELMONTE, WREN"]
    quote = "“the soft gray word that buries more people than any shovel ever has. Inactive.”"
    fq = cormi(80)
    base = Image.new("RGB", (W, H), SOIL)
    # paper
    paper = Image.new("RGB", (900, 900), (233, 224, 205))
    pd = ImageDraw.Draw(paper)
    for i in range(0, 900, 56):
        pd.line((0, i, 900, i), fill=(222, 212, 192))
    stamp = Image.new("RGBA", (560, 170), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rectangle((5, 5, 555, 165), outline=EMBER + (235,), width=10)
    fs = bebas(138)
    sd.text(((560 - sd.textlength("INACTIVE", font=fs)) / 2, 10), "INACTIVE", font=fs, fill=EMBER + (235,))
    stamp = stamp.rotate(-11, expand=True, resample=Image.BICUBIC)
    full = "\n".join(lines)
    for i in range(n):
        t = i / fps
        im = base.copy()
        p = paper.copy(); d = ImageDraw.Draw(p)
        # typewriter: 0.3s..3.0s
        k = int(max(0, min(1, (t - 0.3) / 2.7)) * len(full))
        y = 80
        for j, ln in enumerate(full[:k].split("\n")):
            d.text((70, y), ln, font=courierb(70) if j < 2 else courier(50), fill=(40, 36, 32)); y += 88
        if t >= 3.0:
            d.text((70, 520), "STATUS:", font=courierb(70), fill=(40, 36, 32))
        p = p.convert("RGBA")
        if t >= 3.4:  # stamp slam
            s = max(1.0, 1.6 - (t - 3.4) * 3)
            st = stamp.resize((int(stamp.width * s), int(stamp.height * s)))
            p.alpha_composite(st, (int(470 - st.width / 2 + 60), int(760 - st.height / 2)))
        p = p.convert("RGB").rotate(1.0, expand=True, resample=Image.BICUBIC, fillcolor=SOIL)
        shake = 6 if 3.4 <= t < 3.55 else 0
        im.paste(p, ((W - p.width) // 2 + shake, 200 - shake))
        d2 = ImageDraw.Draw(im)
        if t >= 4.6:  # quote fades in under the file
            a = min(1, (t - 4.6) / 0.8)
            col = tuple(int(SOIL[c] + (BLOSSOM[c] - SOIL[c]) * a) for c in range(3))
            block(d2, quote, fq, W / 2, 1230, W - 160, col)
        if t >= 7.6:
            a = min(1, (t - 7.6) / 0.6)
            col = tuple(int(SOIL[c] + (MUTED[c] - SOIL[c]) * a) for c in range(3))
            txt = "DONNIE FRENCH  ·  CHAPTER FIVE"
            d2.text(((W - d2.textlength(txt, font=bebas(48))) / 2, 1580), txt, font=bebas(48), fill=col)
        im.save(f"{TMP}/f2_{i:04d}.jpg", quality=90)
    run(["ffmpeg", "-y", "-framerate", "30", "-i", f"{TMP}/f2_%04d.jpg", "-ss", "0", "-t", str(secs),
         "-i", "/home/claude/work/src/V05.mp4", "-map", "0:v", "-map", "1:a", "-vf", "vignette=PI/5",
         *ENC, "-c:a", "aac", "-b:a", "128k", "-af", f"afade=t=out:st={secs-0.6}:d=0.6", "-shortest", f"{TMP}/body2.mp4"])
    run(["ffmpeg", "-y", "-loop", "1", "-t", "2", "-i", f"{TMP}/end.png", "-f", "lavfi", "-t", "2", "-i", "anullsrc=r=44100:cl=stereo",
         "-vf", "fade=t=in:st=0:d=0.35", *ENC, "-c:a", "aac", "-b:a", "128k", "-shortest", f"{TMP}/end2.mp4"])
    concat(f"{TMP}/body2.mp4", f"{TMP}/end2.mp4", f"{OUT}/S{D}_02.mp4")


video1(); video2()
for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(f"{OUT}/{f}"))
