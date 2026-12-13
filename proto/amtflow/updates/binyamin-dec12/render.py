"""Silent portrait story. Run on tosh: nice uv run --with pillow==13.0.0 render.py"""
from functools import lru_cache
from math import sin, cos, exp, pi, tanh
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 900, 1600, 24
PAPER, INK, MINT, GOLD, DIM = "#fff1d8", "#10262d", "#7fe4cc", "#ffb375", "#a4beba"
RULE = "#365057"
ROOT = Path(__file__).resolve().parent
cards = [
    (7, "FOR BINYAMIN", "One continuum.\nWhat stays?",
     "Tom’s question: if you disturb a\nmedium at rest, can matter form\nwithout putting particles in first?"),
    (8, "YOUR AMT FRAMEWORK", "Seven channels\naudited.",
     "We traced all seven through the\nmath. We don’t yet have a law\nthat evolves them together."),
    (7, "OUR PROPOSED RELATIVISTIC MODEL", "A simpler test:\ncompression.",
     "Take a small planar pulse. As it\nsteepens, the smooth equations\ncan reach their limit."),
    (8, "OUR PROPOSED RELATIVISTIC MODEL", "Where does the\nenergy go?",
     "At a weak compression shock,\nenergy balance requires extra\nheat. Our proposal includes it."),
    (10, "INDEPENDENT REVIEW", "Following the\nsame pulse.",
     "Review supported continuation\nfor small planar variations over\na fixed time. That leaves 3D and\nuniqueness open."),
    (8, "COMPARISON ONLY", "What did we\nadd?",
     "We added two fields, a doublet,\nfor comparison only. That’s our\nassumption. We didn’t derive it\nfrom AMT."),
    (9, "THE NEXT QUESTION", "Can the tensor\ndo it alone?",
     "We’re still ramping up, looking for\na tensor-only evolution law. We\nhaven’t shown that particles form\nspontaneously."),
]


@lru_cache(None)
def font(size, face):
    return ImageFont.truetype("/usr/share/fonts/noto/Noto" + face + ".ttf", size)


def ease(x):
    x = min(1, max(0, x))
    return x*x*(3-2*x)


def frame(i, t):
    length, tag, title, body = cards[i]
    im = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(im)

    def text(x, y, s, size=30, color=DIM, face="Sans-Bold", anchor="lm"):
        f = font(size, face)
        box = d.textbbox((x, y), s, font=f, anchor=anchor)
        assert box[0] >= 35 and box[2] <= W-35, (s, box)
        d.text((x, y), s, fill=color, font=f, anchor=anchor)

    def line(points, c=RULE, w=3):
        d.line(points, fill=c, width=w, joint="curve")

    def dot(x, y, r, c):
        d.ellipse((x-r, y-r, x+r, y+r), fill=c)

    def label(s):
        text(450, 968, s, 28, DIM, anchor="mm")

    for k in range(len(cards)):
        x = 70+110*k
        line([(x, 107), (x+100, 107)], RULE, 5)
        if k <= i:
            line([(x, 107), (x+100*(t/length if k == i else 1), 107)], MINT, 5)
    text(70, 172, "CONTINUUM   /   12 DEC", 27)
    text(830, 172, f"0{i+1}   /   07", 27, anchor="rm")
    text(70, 282, tag, 30, GOLD)
    for j, s in enumerate(title.splitlines()):
        text(65, 392+j*106+34*(1-ease((t-j*.1)/.65)), s, 88,
             PAPER if not j else MINT, "Sans-Bold" if not j else "Serif-Italic")

    a = ease(t/4)
    if i == 0:
        for j in range(-7, 8):
            pts = []
            for x in range(76, 826, 3):
                r = ((x-450)**2+(j*34)**2)**.5
                dy = 47*sin(.038*r-4*t)*exp(-((r-62*t)/108)**2)*ease(t*2)
                pts.append((x, 756+j*20+dy))
            line(pts, MINT if j%3 == 0 else "#458f89", 4)
        label("AT REST" if t < .5 else "DISTURBANCE" if t < 3 else "DRIVE OFF   /   WHAT PERSISTS?")
    elif i == 1:
        for j in range(7):
            y = 620+j*45
            x = 130+430*ease((t-j*.35)/1.5)
            line([(130, y), (560, y)])
            line([(130, y), (x, y)], MINT, 5)
            dot(x, y, 9, MINT)
            if x == 560:
                line([(586, y), (596, y+9), (615, y-12)], MINT, 5)
        text(731, 745, "?", 115, GOLD, "Serif-Italic", "mm")
        label("AUDITED                         COUPLED?")
    elif i in (2, 3):
        front = 335+220*t/length
        width = 110*(1-a)+6 if i == 2 else 2
        pts = [(x, 873-213*ease((x-80)/190)*(1-tanh((x-front)/width))/2)
               for x in range(80, 821, 2)]
        line([(80, 875), (820, 875)])
        line(pts, MINT, 7)
        if i == 3:
            for j in range(16):
                p = (t*.38+j/16)%1
                dot(front-17-p*126, 764+57*sin(j*7+p*4), 9*(1-p)+2, GOLD)
            text(front+30, 735, "+ heat", 41, GOLD)
        label("COMPRESSION PROFILE   /   SCHEMATIC")
    elif i == 4:
        text(95, 635, "Smooth solution", 34, PAPER)
        text(95, 785, "Weak continuation", 34, MINT)
        for y, end, c in [(700, 505, PAPER), (850, 803, MINT)]:
            x = min(end, 95+708*a)
            line([(95, y), (x, y)], c, 8)
            dot(x, y, 12, c)
        for y in range(612, 885, 20):
            line([(505, y), (505, y+9)], GOLD)
        label("SAME LAUNCH     /     TIME MOVES RIGHT")
    else:
        cx = 259 if i == 5 else 450
        for j in range(4):
            for k in range(4):
                x, y = cx-99+j*66, 661+k*66
                d.rounded_rectangle((x-26, y-26, x+26, y+26), 9, outline=RULE, width=3)
                dot(x, y, 11+5*sin(t*2+j+k), MINT)
        if i == 5:
            text(450, 753, "+", 65, GOLD, anchor="mm")
            for j in (-1, 1):
                line([(x, 757+j*68+36*sin(.028*x-2*t+j)) for x in range(520, 800)], GOLD, 6)
            label("TENSOR                   TWO EXTRA FIELDS")
        else:
            for j in (-1, 1):
                x = cx+j*175
                line([(x-j*25, 605), (x, 605), (x, 910), (x-j*25, 910)], PAPER, 5)
            label("TENSOR-ONLY CLOSURE   /   OPEN")

    line([(70, 1040), (830, 1040)])
    for j, s in enumerate(body.splitlines()):
        text(70, 1130+j*65+22*(1-ease((t-.2)/.55)), s, 44, PAPER, "Sans-Regular")
    fade = min(ease(t/.26) if i else 1, ease((length-t)/.3) if i < 6 else 1)
    return Image.blend(Image.new("RGB", im.size, INK), im, fade) if fade < 1 else im


if __name__ == "__main__":
    with subprocess.Popen([
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
        "-threads", "2", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(ROOT / "binyamin-dec12.mp4")
    ], stdin=subprocess.PIPE) as encoder:
        for i, (seconds, *_) in enumerate(cards):
            for n in range(seconds*FPS):
                encoder.stdin.write(frame(i, n/FPS).tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise SystemExit(encoder.returncode)
