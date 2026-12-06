"""The Dragon's Egg's pictures, drawn from code so they stay alike.

    python tools/draw.py            writes pictures/<name>.svg

Rooms are 800 x 500, things 100 x 100 (adventure.json "at" is the top left
corner and the size). The dragon is a voice: dragon_on (its eye glowing red)
while it speaks, dragon_off (the eye shut) while it is quiet. The egg is the
OpenVoiceOS egg logo (CC0, from OpenVoiceOS/ovos_assets), redrawn in plain
shapes. Plain SVG: no scripts, no animation, no images inside - so they show
on every screen.
"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "pictures"
random.seed(9)                      # the same pictures every time
EGG = "M50 4 C76 4 92 44 92 64 C92 86 74 98 50 98 C26 98 8 86 8 64 C8 44 24 4 50 4 Z"


def svg(w, h, *parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            + "".join(parts) + "</svg>\n")


def gradient(id_, top, bottom):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>')


def place(x, y, size, *parts):
    """Draw 100 x 100 parts at x, y in the given size."""
    return f'<g transform="translate({x} {y}) scale({size / 100})">' + "".join(parts) + "</g>"


def ovos_egg(cracked=False):
    """The OVOS egg: black, a red sound wave across it and O V O S on four white bubbles."""
    wave = " ".join(f"{x},{60 + (random.choice([-1, 1]) * random.uniform(2, 13) if 14 < x < 86 else 0):.0f}" for x in range(8, 94, 4))
    letters = "".join(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#d9d9d9"/>'
                      f'<text x="{cx}" y="{cy + 5}" font-family="sans-serif" font-size="15" font-weight="bold" fill="#111" text-anchor="middle">{t}</text>'
                      for cx, cy, t in ((34, 62, "O"), (50, 52, "V"), (66, 62, "O"), (50, 74, "S")))
    crack = ('<path d="M8 50 L22 42 L32 54 L44 40 L56 54 L68 40 L80 52 L92 46" fill="none" stroke="#ffd54f" stroke-width="5"/>' if cracked else "")
    return (f'<path d="{EGG}" fill="#0d0d0d"/><path d="M30 18 Q22 30 20 44" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="4" stroke-linecap="round"/>'
            f'<polyline points="{wave}" fill="none" stroke="#ff4040" stroke-width="3"/>' + letters + crack)


def trees(n, y0, y1, colours=("#2e7d32", "#388e3c", "#1b5e20")):
    out = []
    for _ in range(n):
        x, y, s = random.randint(-20, 820), random.randint(y0, y1), random.uniform(0.6, 1.4)
        c = random.choice(colours)
        out.append(f'<rect x="{x - 6 * s:.0f}" y="{y:.0f}" width="{12 * s:.0f}" height="{40 * s:.0f}" fill="#5d4037"/>'
                   f'<path d="M{x} {y - 90 * s:.0f} L{x + 40 * s:.0f} {y + 6} L{x - 40 * s:.0f} {y + 6} Z" fill="{c}"/>')
    return "".join(out)


def house(x, y, w, h, wall, roof):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}"/><path d="M{x - 10} {y} L{x + w / 2} {y - h * 0.6} L{x + w + 10} {y} Z" fill="{roof}"/>'
            f'<rect x="{x + w * 0.4}" y="{y + h * 0.45}" width="{w * 0.22}" height="{h * 0.55}" fill="#6d4c41"/>'
            f'<rect x="{x + w * 0.1}" y="{y + h * 0.25}" width="{w * 0.2}" height="{w * 0.18}" fill="#fff59d"/>'
            f'<rect x="{x + w * 0.7}" y="{y + h * 0.25}" width="{w * 0.2}" height="{w * 0.18}" fill="#fff59d"/>')


# ---- rooms ------------------------------------------------------------------

def village():
    return svg(800, 500, gradient("sky", "#ffcc80", "#fff3e0"), '<rect width="800" height="500" fill="url(#sky)"/>',
               '<path d="M420 140 L540 20 L660 140 Z" fill="#8d6e63" fill-opacity="0.5"/>',
               house(20, 220, 200, 160, "#ffe0b2", "#a1887f"), house(600, 220, 180, 160, "#c8e6c9", "#795548"),
               house(300, 250, 150, 130, "#ffccbc", "#6d4c41"),
               '<rect x="260" y="160" width="12" height="60" fill="#795548"/><path d="M262 160 q-10 -20 6 -40 q10 -10 0 -24" fill="none" stroke="#bdbdbd" stroke-width="6" stroke-opacity="0.6"/>',
               '<rect y="380" width="800" height="120" fill="#a1887f"/><ellipse cx="520" cy="420" rx="50" ry="18" fill="#757575"/><rect x="470" y="390" width="100" height="30" fill="#9e9e9e"/>',
               '<path d="M480 390 V340 H560 V390" fill="none" stroke="#5d4037" stroke-width="6"/>')


def workshop():
    cogs = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#8d6e63" stroke-width="{r // 3}" stroke-dasharray="{r // 2} {r // 3}"/>'
                   for x, y, r in ((130, 120, 40), (210, 90, 26), (640, 110, 34), (700, 170, 22)))
    return svg(800, 500, gradient("wall", "#bcaaa4", "#8d6e63"), '<rect width="800" height="500" fill="url(#wall)"/>', cogs,
               '<rect x="330" y="60" width="140" height="120" fill="#fff9c4"/><path d="M400 60 V180 M330 120 H470" stroke="#5d4037" stroke-width="6"/>',
               '<rect x="460" y="330" width="300" height="20" fill="#6d4c41"/><rect x="480" y="350" width="16" height="70" fill="#5d4037"/><rect x="720" y="350" width="16" height="70" fill="#5d4037"/>',
               '<rect y="420" width="800" height="80" fill="#6d4c41"/>',
               "".join(f'<rect x="{x}" y="250" width="8" height="{h}" fill="#9e9e9e"/>' for x, h in ((620, 60), (640, 70), (660, 50))))


def forest():
    return svg(800, 500, gradient("sky", "#1b5e20", "#4e6e3a"), '<rect width="800" height="500" fill="url(#sky)"/>',
               trees(30, 120, 300, ("#1b5e20", "#2e7d32", "#33691e")), '<rect y="380" width="800" height="120" fill="#3e2723"/>',
               '<path d="M360 500 Q400 430 430 380 L470 380 Q460 440 480 500 Z" fill="#6d4c41"/>',
               "".join(f'<ellipse cx="{random.randint(0, 800)}" cy="{random.randint(140, 360)}" rx="{random.randint(80, 160)}" ry="20" fill="#cfd8dc" fill-opacity="0.15"/>' for _ in range(8)))


def lake():
    reeds = "".join(f'<path d="M{x} 420 q{random.randint(-8, 8)} -40 {random.randint(-10, 10)} -{random.randint(60, 110)}" fill="none" stroke="#558b2f" stroke-width="4"/>'
                    for x in list(range(10, 200, 14)) + list(range(640, 800, 14)))
    return svg(800, 500, gradient("sky", "#b3e5fc", "#e1f5fe"), '<rect width="800" height="500" fill="url(#sky)"/>',
               trees(14, 200, 250), '<rect y="270" width="800" height="230" fill="#4fc3f7"/>',
               "".join(f'<path d="M{x} {y} h{random.randint(30, 80)}" stroke="#e1f5fe" stroke-width="3"/>' for x, y in ((random.randint(0, 760), random.randint(290, 400)) for _ in range(16))),
               '<rect y="420" width="800" height="80" fill="#8bc34a"/>', reeds)


def mountain():
    return svg(800, 500, gradient("sky", "#90a4ae", "#cfd8dc"), '<rect width="800" height="500" fill="url(#sky)"/>',
               '<path d="M0 500 L0 260 L180 80 L330 200 L470 30 L800 300 L800 500 Z" fill="#6d4c41"/>',
               '<path d="M470 30 L520 90 L490 80 L460 100 L430 80 Z" fill="#eceff1"/>',
               '<path d="M560 160 q-10 -40 20 -70 q20 -20 0 -50" fill="none" stroke="#bdbdbd" stroke-width="10" stroke-opacity="0.6"/>',
               '<path d="M0 430 Q300 380 800 420 V500 H0 Z" fill="#8d6e63"/>')


def lair():
    gold = "".join(f'<circle cx="{random.randint(420, 790)}" cy="{random.randint(380, 470)}" r="{random.randint(6, 14)}" fill="{random.choice(["#ffd54f", "#ffca28", "#ffb300"])}"/>' for _ in range(70))
    gems = "".join(f'<path d="M{x} {y} l8 -12 l8 12 l-8 10 Z" fill="{c}"/>' for x, y, c in ((470, 380, "#e53935"), (600, 410, "#43a047"), (720, 390, "#1e88e5"), (680, 440, "#8e24aa")))
    return svg(800, 500, gradient("rock", "#3e2723", "#1b0f0b"), '<rect width="800" height="500" fill="url(#rock)"/>',
               '<path d="M0 0 H800 V60 Q700 120 600 70 Q500 30 400 90 Q300 140 200 70 Q100 20 0 80 Z" fill="#2b1a14"/>',
               "".join(f'<path d="M{x} 60 l12 {random.randint(40, 90)} l12 -{random.randint(40, 90)} Z" fill="#4e342e"/>' for x in range(20, 800, 70)),
               '<rect y="400" width="800" height="100" fill="#4e342e"/>', '<ellipse cx="600" cy="420" rx="200" ry="50" fill="#ffb300" fill-opacity="0.35"/>', gold, gems)


def home():
    voices = "".join(f'<text x="{random.randint(40, 740)}" y="{random.randint(60, 220)}" font-family="serif" font-size="{random.randint(22, 34)}" fill="#e65100">♪</text>' for _ in range(18))
    people = "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="{random.choice(["#ffcc99", "#d2a679", "#8d5524", "#f1c27d"])}"/>'
                     f'<rect x="{x - 15}" y="{y + 15}" width="30" height="42" rx="12" fill="{random.choice(["#e53935", "#1e88e5", "#43a047", "#fdd835", "#8e24aa"])}"/>'
                     for x, y in ((120, 380), (190, 395), (270, 380), (540, 385), (620, 398), (700, 380)))
    return svg(800, 500, gradient("sky", "#ffe082", "#fff8e1"), '<rect width="800" height="500" fill="url(#sky)"/>',
               house(20, 220, 200, 160, "#ffe0b2", "#a1887f"), house(600, 220, 180, 160, "#c8e6c9", "#795548"),
               '<rect y="380" width="800" height="120" fill="#a1887f"/>', voices, place(350, 300, 100, ovos_egg(cracked=True)), people)


# ---- things -----------------------------------------------------------------

def key(colour, stroke, extra=""):
    return svg(100, 100, f'<circle cx="30" cy="50" r="20" fill="none" stroke="{colour}" stroke-width="10"/>',
               f'<path d="M48 50 H92 M78 50 V66 M88 50 V62" stroke="{colour}" stroke-width="10" stroke-linecap="round"/>',
               f'<circle cx="30" cy="50" r="20" fill="none" stroke="{stroke}" stroke-width="2"/>' + extra)


def lantern():
    return svg(100, 100, '<circle cx="50" cy="56" r="46" fill="#ffe082" fill-opacity="0.35"/><path d="M40 10 Q50 0 60 10" fill="none" stroke="#8d6e63" stroke-width="5"/>',
               '<rect x="30" y="14" width="40" height="12" rx="3" fill="#b8860b"/><rect x="32" y="26" width="36" height="52" fill="#fff59d" stroke="#b8860b" stroke-width="5"/>',
               '<path d="M50 40 q-8 14 0 24 q8 -10 0 -24" fill="#ff9800"/><rect x="28" y="78" width="44" height="10" rx="3" fill="#b8860b"/>')


def baker():
    return svg(100, 100, '<rect x="18" y="64" width="64" height="36" rx="14" fill="#fff"/><rect x="34" y="70" width="32" height="30" fill="#ffccbc"/>',
               '<circle cx="50" cy="42" r="22" fill="#f1c27d"/><ellipse cx="50" cy="20" rx="24" ry="12" fill="#fff"/>',
               '<circle cx="42" cy="44" r="3" fill="#000"/><circle cx="58" cy="44" r="3" fill="#000"/><circle cx="50" cy="50" r="3" fill="#fff"/>',
               '<path d="M44 56 Q50 60 56 56" fill="none" stroke="#000" stroke-width="2"/>')


def bread():
    return svg(100, 100, '<ellipse cx="50" cy="60" rx="42" ry="28" fill="#d7a35b"/><ellipse cx="50" cy="54" rx="38" ry="22" fill="#e6b873"/>',
               "".join(f'<path d="M{x} 42 q6 12 0 24" fill="none" stroke="#a1724a" stroke-width="4"/>' for x in (34, 50, 66)))


def toolbox():
    return svg(100, 100, '<path d="M30 30 V18 H70 V30" fill="none" stroke="#5d4037" stroke-width="6"/><rect x="8" y="30" width="84" height="62" rx="6" fill="#a1887f"/>',
               "".join(f'<rect x="14" y="{y}" width="72" height="14" rx="2" fill="#8d6e63"/><circle cx="50" cy="{y + 7}" r="3" fill="#ffd54f"/>' for y in (38, 56, 74)))


def glasskey():
    return key("#b3e5fc", "#0288d1")


def musicbox():
    return svg(100, 100, '<rect x="12" y="40" width="76" height="50" rx="6" fill="#8e24aa"/><path d="M12 40 L22 18 H78 L88 40 Z" fill="#ab47bc"/>',
               '<path d="M88 60 H96 M96 54 V66" stroke="#ffd54f" stroke-width="5"/>',
               '<text x="50" y="76" font-family="serif" font-size="26" fill="#ffd54f" text-anchor="middle">♫</text>')


def oak():
    return svg(100, 100, '<rect x="38" y="44" width="24" height="56" fill="#5d4037"/><ellipse cx="50" cy="66" rx="7" ry="10" fill="#1b0f0b"/>',
               '<circle cx="30" cy="34" r="22" fill="#2e7d32"/><circle cx="70" cy="34" r="22" fill="#2e7d32"/><circle cx="50" cy="20" r="22" fill="#388e3c"/>',
               '<path d="M38 98 q-14 0 -22 2 M62 98 q14 0 22 2" stroke="#5d4037" stroke-width="5"/>')


def shadowkey():
    return key("#263238", "#90a4ae")


def heron():
    return svg(100, 100, '<path d="M50 96 V64 M58 96 V66" stroke="#616161" stroke-width="3"/>',
               '<ellipse cx="56" cy="54" rx="22" ry="14" fill="#9e9e9e"/><path d="M40 50 Q30 30 38 14" fill="none" stroke="#9e9e9e" stroke-width="7"/>',
               '<circle cx="40" cy="12" r="7" fill="#bdbdbd"/><path d="M34 12 L14 16 L34 15 Z" fill="#ffb300"/><circle cx="41" cy="10" r="1.6" fill="#000"/>',
               '<circle cx="51" cy="80" r="4" fill="#ffd54f"/>')


def featherkey():
    return key("#fff8e1", "#bcaaa4", '<path d="M14 26 Q30 10 40 20 Q26 22 14 26 Z" fill="#fff" stroke="#bcaaa4" stroke-width="1.5"/>')


def door():
    return svg(100, 100, '<path d="M8 100 V40 Q50 -4 92 40 V100 Z" fill="#757575"/><path d="M16 100 V44 Q50 6 84 44 V100 Z" fill="#616161"/>',
               '<circle cx="34" cy="62" r="6" fill="#b3e5fc"/><path d="M50 56 q6 6 0 12 q-6 -6 0 -12" fill="#fff8e1"/><circle cx="66" cy="62" r="6" fill="#111"/>',
               "".join(f'<path d="M16 {y} H84" stroke="#545454" stroke-width="2"/>' for y in (54, 74, 90)))


def dragon():
    scales = "".join(f'<circle cx="{random.randint(20, 80)}" cy="{random.randint(48, 86)}" r="3" fill="#b71c1c"/>' for _ in range(20))
    return svg(100, 100, '<path d="M4 90 Q10 60 34 56 Q60 50 82 66 Q98 80 90 92 Z" fill="#d32f2f"/>', scales,
               '<path d="M30 58 Q22 30 40 24 L58 22 Q70 22 72 32 Q74 42 60 44 L46 46 Z" fill="#e53935"/>',
               '<path d="M40 24 L36 8 L46 22 M52 22 L54 6 L60 22" stroke="#b71c1c" stroke-width="4" fill="#b71c1c"/>',
               '<path d="M50 34 Q56 30 62 34" stroke="#3e0000" stroke-width="3" fill="none"/>',
               '<path d="M60 60 Q70 40 92 42 Q80 52 74 64 Z" fill="#c62828"/><path d="M70 40 L92 30 L84 44" fill="#ef9a9a" fill-opacity="0.5"/>')


def egg():
    return svg(100, 100, ovos_egg())


def dragon_eye(on):
    """The dragon's eye: glowing red while it speaks, shut while it is quiet."""
    if on:
        eye = ('<circle cx="50" cy="50" r="48" fill="#ff1744" fill-opacity="0.25"/><circle cx="50" cy="50" r="36" fill="#ff1744" fill-opacity="0.3"/>'
               '<ellipse cx="50" cy="50" rx="34" ry="22" fill="#ffca28"/><ellipse cx="50" cy="50" rx="7" ry="20" fill="#3e0000"/>'
               '<circle cx="42" cy="44" r="4" fill="#fff" fill-opacity="0.8"/>')
    else:
        eye = '<path d="M16 50 Q50 70 84 50" fill="none" stroke="#5d1010" stroke-width="6" stroke-linecap="round"/>'
    return svg(100, 100, '<ellipse cx="50" cy="50" rx="44" ry="30" fill="#7f1d1d"/>', eye,
               '<path d="M10 30 Q50 6 90 30" fill="none" stroke="#5d1010" stroke-width="5"/>')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    drawings = {"village": village, "workshop": workshop, "forest": forest, "lake": lake, "mountain": mountain, "lair": lair, "home": home,
                "lantern": lantern, "baker": baker, "bread": bread, "toolbox": toolbox, "glasskey": glasskey, "musicbox": musicbox,
                "oak": oak, "shadowkey": shadowkey, "heron": heron, "featherkey": featherkey, "door": door, "dragon": dragon, "egg": egg,
                "dragon_on": lambda: dragon_eye(True), "dragon_off": lambda: dragon_eye(False)}
    for name, draw in drawings.items():
        (OUT / f"{name}.svg").write_text(draw(), encoding="utf-8")
        print(name, end=" ")
