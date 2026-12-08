"""
Generates the romantic cartoon illustrations used by the site
(assets/images/cartoon/*.svg). Run:  python tools/make-cartoons.py

Everything is hand-built SVG: two chibi characters (her & him) plus
scenery helpers, composed into 9 scenes.
"""
import math
import os
import random

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "images", "cartoon")

# ---------------------------------------------------------------- palette
SKIN = "#f2c3a0"
SKIN_SHADE = "#e3a882"
HAIR = "#3a2320"
HAIR_HI = "#5a3630"
LINE = "#6b3a44"
BLUSH = "#ff7f9d"
EYE = "#2b1717"
MOUTH = "#b8324f"

HER_DRESS = "#f48fb1"
HER_DRESS_DARK = "#e06c95"
HIS_SHIRT = "#9db8ec"
HIS_SHIRT_DARK = "#7c9bd6"
HIS_PANTS = "#4b4f7a"


# ---------------------------------------------------------------- basics
def svg(w, h, body, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<defs><clipPath id="frame"><rect width="{w}" height="{h}"/></clipPath>{defs}</defs>'
        f'<g clip-path="url(#frame)">{body}</g></svg>'
    )


def lin(id_, stops, x1=0, y1=0, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rad(id_, stops, cx=0.5, cy=0.5, r=0.5):
    s = "".join(
        f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops
    )
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">{s}</radialGradient>'


HEART_D = (
    "M0,0.9 C-0.6,0.45 -1,0.1 -1,-0.35 C-1,-0.75 -0.7,-1 -0.45,-1 "
    "C-0.2,-1 -0.05,-0.85 0,-0.7 C0.05,-0.85 0.2,-1 0.45,-1 "
    "C0.7,-1 1,-0.75 1,-0.35 C1,0.1 0.6,0.45 0,0.9 Z"
)


def heart(x, y, s, fill="#e0486f", op=1, rot=0, stroke=None):
    st = (
        f' stroke="{stroke}" stroke-width="3" vector-effect="non-scaling-stroke"'
        if stroke
        else ""
    )
    return (
        f'<path d="{HEART_D}" fill="{fill}" opacity="{op}"{st} '
        f'transform="translate({x} {y}) rotate({rot}) scale({s})"/>'
    )


def sparkle(x, y, s, fill="#fff", op=1):
    d = "M0,-1 C0.12,-0.12 0.12,-0.12 1,0 C0.12,0.12 0.12,0.12 0,1 C-0.12,0.12 -0.12,0.12 -1,0 C-0.12,-0.12 -0.12,-0.12 0,-1 Z"
    return f'<path d="{d}" fill="{fill}" opacity="{op}" transform="translate({x} {y}) scale({s})"/>'


def stars(rng, n, w, h, color="#fff", maxr=2.4):
    out = []
    for _ in range(n):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        if rng.random() < 0.15:
            out.append(sparkle(x, y, rng.uniform(5, 10), color, rng.uniform(0.6, 1)))
        else:
            out.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rng.uniform(0.6, maxr):.1f}" fill="{color}" opacity="{rng.uniform(0.4, 1):.2f}"/>'
            )
    return "".join(out)


def floating_hearts(rng, n, x0, y0, x1, y1, colors=("#e0486f", "#f48fb1", "#ff9ab4"), smin=8, smax=18):
    return "".join(
        heart(
            rng.uniform(x0, x1),
            rng.uniform(y0, y1),
            rng.uniform(smin, smax),
            rng.choice(colors),
            rng.uniform(0.55, 0.95),
            rng.uniform(-25, 25),
        )
        for _ in range(n)
    )


def bokeh(rng, n, w, h, colors, rmin=10, rmax=50):
    return "".join(
        f'<circle cx="{rng.uniform(0, w):.0f}" cy="{rng.uniform(0, h):.0f}" r="{rng.uniform(rmin, rmax):.0f}" '
        f'fill="{rng.choice(colors)}" opacity="{rng.uniform(0.15, 0.4):.2f}"/>'
        for _ in range(n)
    )


def cloud(x, y, s=1, fill="#fff", op=0.95):
    return (
        f'<g transform="translate({x} {y}) scale({s})" fill="{fill}" opacity="{op}">'
        '<ellipse cx="0" cy="0" rx="60" ry="26"/><circle cx="-22" cy="-16" r="26"/>'
        '<circle cx="16" cy="-24" r="32"/><circle cx="44" cy="-6" r="20"/></g>'
    )


def moon(x, y, r, glow=True):
    g = f'<circle cx="{x}" cy="{y}" r="{r * 2.2}" fill="url(#moonGlow)"/>' if glow else ""
    return (
        g
        + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fdf3d0"/>'
        + f'<circle cx="{x - r * 0.3}" cy="{y - r * 0.2}" r="{r * 0.16}" fill="#f1e2b0"/>'
        + f'<circle cx="{x + r * 0.35}" cy="{y + r * 0.3}" r="{r * 0.11}" fill="#f1e2b0"/>'
    )


MOON_DEFS = rad("moonGlow", [(0, "#fff6d8", 0.55), (1, "#fff6d8", 0)])


def petal_field(rng, n, w, h, color="#ffc2d4"):
    out = []
    for _ in range(n):
        x, y, a = rng.uniform(0, w), rng.uniform(0, h), rng.uniform(0, 180)
        out.append(
            f'<ellipse cx="0" cy="0" rx="6" ry="3.5" fill="{color}" opacity="{rng.uniform(0.6, 1):.2f}" '
            f'transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})"/>'
        )
    return "".join(out)


def flowers(rng, n, x0, x1, y0, y1, colors=("#f48fb1", "#fff", "#cdbdf0", "#f3e1b5")):
    out = []
    for _ in range(n):
        x, y, c = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.choice(colors)
        s = rng.uniform(0.7, 1.3)
        out.append(
            f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.2f})">'
            + "".join(
                f'<circle cx="{6 * math.cos(a):.1f}" cy="{6 * math.sin(a):.1f}" r="5" fill="{c}"/>'
                for a in [i * math.pi * 2 / 5 for i in range(5)]
            )
            + '<circle r="3.5" fill="#f5c542"/></g>'
        )
    return "".join(out)


def balloon(x, y, color, s=1, string_to=None):
    sx, sy = string_to if string_to else (x, y + 120 * s)
    return (
        f'<path d="M{x} {y + 44 * s} Q{x - 14 * s} {(y + sy) / 2 + 20} {sx} {sy}" stroke="#8a6a70" stroke-width="2" fill="none"/>'
        f'<ellipse cx="{x}" cy="{y}" rx="{32 * s}" ry="{40 * s}" fill="{color}"/>'
        f'<path d="M{x - 6 * s} {y + 46 * s} L{x + 6 * s} {y + 46 * s} L{x} {y + 38 * s} Z" fill="{color}"/>'
        f'<ellipse cx="{x - 11 * s}" cy="{y - 14 * s}" rx="{7 * s}" ry="{12 * s}" fill="#fff" opacity=".45" transform="rotate(-20 {x - 11 * s} {y - 14 * s})"/>'
    )


def heart_balloon(x, y, s, color="#e0486f", string_to=None):
    sx, sy = string_to if string_to else (x, y + 130)
    return (
        f'<path d="M{x} {y + 0.9 * s} Q{x + 18} {(y + sy) / 2} {sx} {sy}" stroke="#8a6a70" stroke-width="2" fill="none"/>'
        + heart(x, y, s, color)
        + f'<ellipse cx="{x - s * 0.45}" cy="{y - s * 0.55}" rx="{s * 0.14}" ry="{s * 0.24}" fill="#fff" opacity=".45" transform="rotate(-30 {x - s * 0.45} {y - s * 0.55})"/>'
    )


def bunting(x0, x1, y, sag=40, colors=("#f48fb1", "#cdbdf0", "#f3e1b5", "#e0486f")):
    n = int((x1 - x0) / 46)
    out = [f'<path d="M{x0} {y} Q{(x0 + x1) / 2} {y + sag * 2} {x1} {y}" stroke="#b07a86" stroke-width="2" fill="none"/>']
    for i in range(n):
        t = (i + 0.5) / n
        px = x0 + (x1 - x0) * t
        py = (1 - t) ** 2 * y + 2 * (1 - t) * t * (y + sag * 2) + t * t * y
        c = colors[i % len(colors)]
        out.append(f'<path d="M{px - 15:.0f} {py:.0f} L{px + 15:.0f} {py:.0f} L{px:.0f} {py + 30:.0f} Z" fill="{c}"/>')
    return "".join(out)


def string_lights(x0, x1, y, sag=30, colors=("#ffe08a", "#ffb3c7", "#fff3c4")):
    n = int((x1 - x0) / 34)
    out = [f'<path d="M{x0} {y} Q{(x0 + x1) / 2} {y + sag * 2} {x1} {y}" stroke="#5c4450" stroke-width="1.5" fill="none"/>']
    for i in range(n):
        t = (i + 0.5) / n
        px = x0 + (x1 - x0) * t
        py = (1 - t) ** 2 * y + 2 * (1 - t) * t * (y + sag * 2) + t * t * y
        c = colors[i % len(colors)]
        out.append(
            f'<circle cx="{px:.0f}" cy="{py + 6:.0f}" r="14" fill="{c}" opacity=".25"/>'
            f'<circle cx="{px:.0f}" cy="{py + 6:.0f}" r="5" fill="{c}"/>'
        )
    return "".join(out)


# ---------------------------------------------------------------- faces
def eyes(kind, hy, look=(0, 0), girl=True):
    lx, ly = look
    out = []
    for side in (-1, 1):
        ex, ey = side * 22, hy + 6
        k = kind[0] if side == -1 else kind[1]
        if k == "happy":
            out.append(
                f'<path d="M{ex - 10} {ey + 2} Q{ex} {ey - 11} {ex + 10} {ey + 2}" stroke="{EYE}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
            )
        elif k == "closed":
            out.append(
                f'<path d="M{ex - 10} {ey - 3} Q{ex} {ey + 7} {ex + 10} {ey - 3}" stroke="{EYE}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            )
            if girl:
                out.append(
                    f'<path d="M{ex + side * 10} {ey - 3} l{side * 5} -3" stroke="{EYE}" stroke-width="3" stroke-linecap="round"/>'
                )
        elif k == "heart":
            out.append(heart(ex, ey, 10, "#e0486f"))
            out.append(f'<circle cx="{ex - 4}" cy="{ey - 4}" r="2" fill="#fff"/>')
        elif k == "wink":
            out.append(
                f'<path d="M{ex - 9} {ey} L{ex + 9} {ey - 4}" stroke="{EYE}" stroke-width="4.5" stroke-linecap="round"/>'
            )
        elif k == "squint":
            out.append(
                f'<path d="M{ex - 9} {ey - 6} L{ex + 6} {ey} L{ex - 9} {ey + 6}" transform="{"scale(-1 1) translate(%d 0)" % (-2 * ex) if side == 1 else ""}" stroke="{EYE}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            )
        else:  # open
            out.append(f'<ellipse cx="{ex + lx}" cy="{ey + ly}" rx="7.5" ry="10" fill="{EYE}"/>')
            out.append(f'<circle cx="{ex + lx - 2.5}" cy="{ey + ly - 4}" r="3" fill="#fff"/>')
            out.append(f'<circle cx="{ex + lx + 2.5}" cy="{ey + ly + 3.5}" r="1.4" fill="#fff"/>')
            if girl:
                out.append(
                    f'<path d="M{ex + side * 7} {ey - 7} l{side * 6} -4" stroke="{EYE}" stroke-width="3" stroke-linecap="round"/>'
                )
    return "".join(out)


def mouth(kind, hy):
    my = hy + 30
    if kind == "laugh":
        return (
            f'<path d="M-13 {my - 4} Q0 {my + 18} 13 {my - 4} Z" fill="{MOUTH}" stroke="{LINE}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<path d="M-6 {my + 6} Q0 {my + 2} 6 {my + 6} Q0 {my + 11} -6 {my + 6} Z" fill="#ff8fa3"/>'
        )
    if kind == "o":
        return f'<ellipse cx="0" cy="{my + 2}" rx="5" ry="6" fill="{MOUTH}"/>'
    if kind == "kiss":
        return f'<path d="M-3 {my - 4} Q5 {my - 1} -1 {my + 2} Q5 {my + 5} -3 {my + 8}" stroke="{LINE}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if kind == "tongue":
        return (
            f'<path d="M-11 {my - 2} Q0 {my + 8} 11 {my - 2}" stroke="{LINE}" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<path d="M-2 {my + 2} Q4 {my + 16} 9 {my + 2} Z" fill="#ff7f9d" stroke="{LINE}" stroke-width="2"/>'
        )
    if kind == "shy":
        return f'<path d="M-7 {my} Q0 {my + 5} 7 {my}" stroke="{LINE}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    # smile
    return f'<path d="M-10 {my - 2} Q0 {my + 9} 10 {my - 2}" stroke="{LINE}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'


def blush(hy, strong=False):
    op = 0.75 if strong else 0.5
    extra = ""
    if strong:
        extra = "".join(
            f'<path d="M{sx + dx} {hy + 20} l4 -6" stroke="#e0486f" stroke-width="2" stroke-linecap="round" opacity=".8"/>'
            for sx in (-38, 38)
            for dx in (-6, 0, 6)
        )
    return (
        f'<ellipse cx="-37" cy="{hy + 22}" rx="11" ry="6.5" fill="{BLUSH}" opacity="{op}"/>'
        f'<ellipse cx="37" cy="{hy + 22}" rx="11" ry="6.5" fill="{BLUSH}" opacity="{op}"/>'
        + extra
    )


# ---------------------------------------------------------------- arms
def arm(sx, sy, ex, ey, sleeve, bend=0):
    mx, my = (sx + ex) / 2 + bend, (sy + ey) / 2
    d = f"M{sx} {sy} Q{mx} {my} {ex} {ey}"
    return (
        f'<path d="{d}" stroke="{LINE}" stroke-width="17" fill="none" stroke-linecap="round"/>'
        f'<path d="{d}" stroke="{SKIN}" stroke-width="12" fill="none" stroke-linecap="round"/>'
        f'<circle cx="{sx}" cy="{sy + 2}" r="11" fill="{sleeve}" stroke="{LINE}" stroke-width="2.5"/>'
        f'<circle cx="{ex}" cy="{ey}" r="8.5" fill="{SKIN}" stroke="{LINE}" stroke-width="2.5"/>'
    )


# ---------------------------------------------------------------- characters
def her(
    x, y, s=1.0, eye=("open", "open"), mth="smile", look=(0, 0), la=(-42, -66), ra=(42, -66),
    dress=HER_DRESS, dress_dark=HER_DRESS_DARK, acc="bow", blushy=False, flip=False, hold="", legs=True,
    tilt=0, front="",
):
    hy = -196
    parts = []
    # back hair (long)
    parts.append(
        f'<path d="M-66 {hy} C-80 {hy + 70} -78 {hy + 112} -50 {hy + 118} L50 {hy + 118} '
        f'C78 {hy + 112} 80 {hy + 70} 66 {hy} A66 66 0 0 0 -66 {hy} Z" fill="{HAIR}" stroke="{LINE}" stroke-width="3"/>'
    )
    if legs:
        parts.append(f'<rect x="-19" y="-48" width="12" height="42" rx="5" fill="{SKIN}" stroke="{LINE}" stroke-width="2.5"/>')
        parts.append(f'<rect x="7" y="-48" width="12" height="42" rx="5" fill="{SKIN}" stroke="{LINE}" stroke-width="2.5"/>')
        parts.append(f'<ellipse cx="-14" cy="-5" rx="13" ry="7" fill="#c2185b" stroke="{LINE}" stroke-width="2.5"/>')
        parts.append(f'<ellipse cx="14" cy="-5" rx="13" ry="7" fill="#c2185b" stroke="{LINE}" stroke-width="2.5"/>')
    # dress
    parts.append(
        f'<path d="M-26 -140 Q0 -132 26 -140 L54 -46 Q0 -32 -54 -46 Z" fill="{dress}" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>'
    )
    parts.append(f'<path d="M-36 -92 Q0 -84 36 -92" stroke="{dress_dark}" stroke-width="7" fill="none"/>')
    parts.append(f'<path d="M-48 -52 Q0 -40 48 -52" stroke="#fff" stroke-width="3" fill="none" stroke-dasharray="2 6" stroke-linecap="round" opacity=".8"/>')
    parts.append(heart(0, -112, 7, "#fff", 0.85))
    # neck
    parts.append(f'<rect x="-8" y="-146" width="16" height="12" fill="{SKIN_SHADE}"/>')
    parts.append(hold)
    parts.append(arm(-24, -132, la[0], la[1], dress, bend=-6 if la[0] < 0 else 6))
    parts.append(arm(24, -132, ra[0], ra[1], dress, bend=6 if ra[0] > 0 else -6))
    # head
    parts.append(f'<g transform="rotate({tilt} 0 {hy})">')
    parts.append(f'<circle cx="0" cy="{hy}" r="58" fill="{SKIN}" stroke="{LINE}" stroke-width="3"/>')
    parts.append(f'<ellipse cx="-58" cy="{hy + 8}" rx="8" ry="11" fill="{SKIN}" stroke="{LINE}" stroke-width="2.5"/>')
    parts.append(f'<ellipse cx="58" cy="{hy + 8}" rx="8" ry="11" fill="{SKIN}" stroke="{LINE}" stroke-width="2.5"/>')
    parts.append(f'<circle cx="-59" cy="{hy + 22}" r="3.5" fill="#f5c542"/><circle cx="59" cy="{hy + 22}" r="3.5" fill="#f5c542"/>')
    # fringe
    parts.append(
        f'<path d="M-62 {hy + 8} Q-66 {hy - 66} 0 {hy - 66} Q66 {hy - 66} 62 {hy + 8} '
        f'Q56 {hy - 30} 30 {hy - 36} Q10 {hy - 20} -6 {hy - 40} Q-30 {hy - 26} -48 {hy - 26} Q-58 {hy - 12} -62 {hy + 8} Z" '
        f'fill="{HAIR}" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>'
    )
    parts.append(f'<path d="M-30 {hy - 52} Q-10 {hy - 60} 12 {hy - 56}" stroke="{HAIR_HI}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    parts.append(eyes(eye, hy, look, girl=True))
    parts.append(blush(hy, blushy))
    parts.append(mouth(mth, hy))
    if acc == "bow":
        parts.append(
            f'<g transform="translate(40 {hy - 50}) rotate(20)">'
            f'<path d="M0 0 L-20 -12 L-20 12 Z M0 0 L20 -12 L20 12 Z" fill="#e0486f" stroke="{LINE}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<circle r="6" fill="#ff8fab" stroke="{LINE}" stroke-width="2.5"/></g>'
        )
    elif acc == "flower":
        parts.append(f'<g transform="translate(42 {hy - 46})">' + "".join(
            f'<circle cx="{9 * math.cos(a):.1f}" cy="{9 * math.sin(a):.1f}" r="8" fill="#fff" stroke="{LINE}" stroke-width="2"/>'
            for a in [i * math.pi * 2 / 5 for i in range(5)]
        ) + '<circle r="6" fill="#f5c542"/></g>')
    elif acc == "crown":
        parts.append(
            f'<path d="M-30 {hy - 58} L-34 {hy - 92} L-16 {hy - 74} L0 {hy - 100} L16 {hy - 74} L34 {hy - 92} L30 {hy - 58} Q0 {hy - 66} -30 {hy - 58} Z" '
            f'fill="#f5c542" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="{hy - 72}" r="5" fill="#e0486f"/><circle cx="-20" cy="{hy - 66}" r="3.5" fill="#cdbdf0"/><circle cx="20" cy="{hy - 66}" r="3.5" fill="#cdbdf0"/>'
        )
    elif acc == "party":
        parts.append(
            f'<path d="M8 {hy - 56} L34 {hy - 120} L58 {hy - 44} Z" fill="#cdbdf0" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M20 {hy - 84} L46 {hy - 76} M14 {hy - 68} L52 {hy - 58}" stroke="#fff" stroke-width="4"/>'
            f'<circle cx="34" cy="{hy - 122}" r="8" fill="#f5c542" stroke="{LINE}" stroke-width="2.5"/>'
        )
    parts.append("</g>")
    parts.append(front)
    fl = " scale(-1 1)" if flip else ""
    return f'<g transform="translate({x} {y}) scale({s}){fl}">' + "".join(parts) + "</g>"


def him(
    x, y, s=1.0, eye=("open", "open"), mth="smile", look=(0, 0), la=(-44, -70), ra=(44, -70),
    shirt=HIS_SHIRT, shirt_dark=HIS_SHIRT_DARK, blushy=False, flip=False, hold="", acc="", legs=True,
    tilt=0, front="",
):
    hy = -206
    parts = []
    if legs:
        parts.append(
            f'<path d="M-28 -74 L28 -74 L26 -8 L4 -8 L0 -52 L-4 -8 L-26 -8 Z" fill="{HIS_PANTS}" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>'
        )
        parts.append(f'<ellipse cx="-15" cy="-6" rx="15" ry="7.5" fill="#3a2a2e" stroke="{LINE}" stroke-width="2.5"/>')
        parts.append(f'<ellipse cx="15" cy="-6" rx="15" ry="7.5" fill="#3a2a2e" stroke="{LINE}" stroke-width="2.5"/>')
    parts.append(
        f'<path d="M-30 -146 Q0 -138 30 -146 L36 -70 Q0 -64 -36 -70 Z" fill="{shirt}" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>'
    )
    parts.append(f'<path d="M-12 -144 L0 -128 L12 -144" stroke="{shirt_dark}" stroke-width="4" fill="none" stroke-linejoin="round"/>')
    parts.append(f'<path d="M0 -128 L0 -74" stroke="{shirt_dark}" stroke-width="2.5"/>')
    parts.append(f'<circle cx="0" cy="-112" r="2.5" fill="{shirt_dark}"/><circle cx="0" cy="-94" r="2.5" fill="{shirt_dark}"/>')
    parts.append(f'<rect x="-8" y="-154" width="16" height="12" fill="{SKIN_SHADE}"/>')
    parts.append(hold)
    parts.append(arm(-27, -138, la[0], la[1], shirt, bend=-6 if la[0] < 0 else 6))
    parts.append(arm(27, -138, ra[0], ra[1], shirt, bend=6 if ra[0] > 0 else -6))
    parts.append(f'<g transform="rotate({tilt} 0 {hy})">')
    parts.append(f'<ellipse cx="-58" cy="{hy + 8}" rx="9" ry="12" fill="{SKIN}" stroke="{LINE}" stroke-width="2.5"/>')
    parts.append(f'<ellipse cx="58" cy="{hy + 8}" rx="9" ry="12" fill="{SKIN}" stroke="{LINE}" stroke-width="2.5"/>')
    parts.append(f'<circle cx="0" cy="{hy}" r="58" fill="{SKIN}" stroke="{LINE}" stroke-width="3"/>')
    parts.append(
        f'<path d="M-61 {hy + 2} Q-70 {hy - 70} 0 {hy - 70} Q70 {hy - 72} 61 {hy + 2} '
        f'Q60 {hy - 22} 46 {hy - 30} L40 {hy - 20} Q30 {hy - 34} 14 {hy - 36} L10 {hy - 24} Q-4 {hy - 36} -22 {hy - 34} '
        f'L-26 {hy - 22} Q-40 {hy - 32} -50 {hy - 26} Q-58 {hy - 18} -61 {hy + 2} Z" '
        f'fill="{HAIR}" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>'
    )
    parts.append(f'<path d="M-6 {hy - 70} Q4 {hy - 86} 18 {hy - 82} Q8 {hy - 76} 8 {hy - 68}" fill="{HAIR}" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>')
    parts.append(f'<path d="M-24 {hy - 58} Q0 {hy - 64} 22 {hy - 60}" stroke="{HAIR_HI}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # brows
    parts.append(f'<path d="M-32 {hy - 12} Q-22 {hy - 17} -12 {hy - 13}" stroke="{HAIR}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    parts.append(f'<path d="M12 {hy - 13} Q22 {hy - 17} 32 {hy - 12}" stroke="{HAIR}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    parts.append(eyes(eye, hy, look, girl=False))
    parts.append(blush(hy, blushy))
    parts.append(mouth(mth, hy))
    if acc == "party":
        parts.append(
            f'<path d="M-50 {hy - 50} L-30 {hy - 124} L-4 {hy - 60} Z" fill="#9db8ec" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M-40 {hy - 88} L-16 {hy - 80} M-46 {hy - 70} L-8 {hy - 62}" stroke="#fff" stroke-width="4"/>'
            f'<circle cx="-30" cy="{hy - 126}" r="8" fill="#f48fb1" stroke="{LINE}" stroke-width="2.5"/>'
        )
    parts.append("</g>")
    parts.append(front)
    fl = " scale(-1 1)" if flip else ""
    return f'<g transform="translate({x} {y}) scale({s}){fl}">' + "".join(parts) + "</g>"


def phone(x, y, rot=0, s=1):
    return (
        f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
        f'<rect x="-13" y="-22" width="26" height="44" rx="5" fill="#2e2a3a" stroke="{LINE}" stroke-width="2"/>'
        f'<rect x="-10" y="-18" width="20" height="34" rx="2" fill="#bfe3ff"/>'
        + heart(0, -2, 5, "#e0486f")
        + "</g>"
    )


def speech(x, y, w, h, fill="#fff", tail="left", content=""):
    tx = x + 18 if tail == "left" else x + w - 18
    tdx = -14 if tail == "left" else 14
    return (
        f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{fill}" stroke="{LINE}" stroke-width="2.5"/>'
        f'<path d="M{tx - 8} {y + h - 2} L{tx + tdx} {y + h + 14} L{tx + 8} {y + h - 2} Z" fill="{fill}" stroke="{LINE}" stroke-width="2.5" stroke-linejoin="round"/>'
        f'<rect x="{tx - 10}" y="{y + h - 6}" width="20" height="6" fill="{fill}"/>'
        f"{content}</g>"
    )


def dots3(cx, cy, c="#b07a86"):
    return "".join(f'<circle cx="{cx + dx}" cy="{cy}" r="4.5" fill="{c}"/>' for dx in (-14, 0, 14))


def label(x, y, text, size=36, fill="#fff", op=0.95, anchor="middle"):
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="\'Brush Script MT\', \'Segoe Script\', cursive" '
        f'font-size="{size}" fill="{fill}" opacity="{op}">{text}</text>'
    )


def ground(w, h, top, fill, curve=30):
    return f'<path d="M0 {top} Q{w / 2} {top - curve} {w} {top} L{w} {h} L0 {h} Z" fill="{fill}"/>'


def tree_blossom(x, y, s=1, rng=None):
    rng = rng or random.Random(3)
    blobs = "".join(
        f'<circle cx="{rng.uniform(-90, 90):.0f}" cy="{rng.uniform(-200, -110):.0f}" r="{rng.uniform(34, 52):.0f}" fill="{rng.choice(["#ffc2d4", "#ffb0c8", "#ffd6e2", "#f9a8c4"])}"/>'
        for _ in range(14)
    )
    return (
        f'<g transform="translate({x} {y}) scale({s})">'
        '<path d="M-14 0 L-8 -120 Q-40 -160 -60 -170 M-8 -120 L10 -150 Q30 -170 50 -180 M-8 -120 L14 -120 L18 0 Z" fill="#8a5a4a" stroke="#8a5a4a" stroke-width="12" stroke-linejoin="round"/>'
        f"{blobs}</g>"
    )


def sun(x, y, r, color="#ffd27a", glow="#ffe6a8"):
    return (
        f'<circle cx="{x}" cy="{y}" r="{r * 2.4}" fill="{glow}" opacity=".25"/>'
        f'<circle cx="{x}" cy="{y}" r="{r * 1.6}" fill="{glow}" opacity=".35"/>'
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'
    )


def birds(x, y, n=3, c="#7a4a5a"):
    return "".join(
        f'<path d="M{x + i * 28} {y + (i % 2) * 12} q8 -8 16 0 q8 -8 16 0" stroke="{c}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
        for i in range(n)
    )


def frame_vignette(w, h, color="#000", op=0.18):
    return f'<rect width="{w}" height="{h}" fill="url(#vig)" opacity="{op}"/>'


VIG = rad("vig", [(0.55, "#000", 0), (1, "#3a0d1f", 1)], r=0.75)


# ================================================================ SCENES
def scene_her():
    W, H = 800, 1000
    rng = random.Random(11)
    defs = lin("bg", [(0, "#ffd9e4"), (0.6, "#ffc1d3"), (1, "#f7a8c0")]) + VIG
    body = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    body += bokeh(rng, 26, W, H, ["#fff", "#ffe6ee", "#f3e1b5", "#e7dcff"], 12, 60)
    body += bunting(-20, W + 20, 40, 50)
    body += balloon(110, 300, "#e0486f", 1.5, (170, 640))
    body += balloon(200, 220, "#cdbdf0", 1.3, (180, 640))
    body += balloon(660, 260, "#f3e1b5", 1.5, (600, 660))
    body += balloon(720, 380, "#f48fb1", 1.2, (610, 660))
    body += heart_balloon(560, 190, 46, "#e0486f", (600, 660))
    # cake held in front
    cake = (
        '<g transform="translate(0 -70)">'
        f'<ellipse cx="0" cy="18" rx="62" ry="12" fill="#fff" stroke="{LINE}" stroke-width="3"/>'
        f'<rect x="-50" y="-26" width="100" height="44" rx="10" fill="#fff4f7" stroke="{LINE}" stroke-width="3"/>'
        f'<path d="M-50 -14 Q-38 -2 -25 -14 Q-12 -2 0 -14 Q12 -2 25 -14 Q38 -2 50 -14 L50 -18 Q50 -26 40 -26 L-40 -26 Q-50 -26 -50 -18 Z" fill="#f48fb1"/>'
        + heart(0, 2, 9, "#e0486f")
        + f'<rect x="-3" y="-50" width="6" height="24" rx="2" fill="#cdbdf0" stroke="{LINE}" stroke-width="2"/>'
        f'<path d="M0 -64 Q7 -55 0 -50 Q-7 -55 0 -64 Z" fill="#ffb53d"/>'
        "</g>"
    )
    body += her(400, 1130, 3.6, eye=("happy", "happy"), mth="laugh", la=(-40, -76), ra=(40, -76), acc="crown", front=cake)
    body += "".join(sparkle(rng.uniform(40, 760), rng.uniform(80, 900), rng.uniform(8, 18), "#fff", 0.9) for _ in range(16))
    body += petal_field(rng, 18, W, H, "#fff")
    body += frame_vignette(W, H, op=0.12)
    return svg(W, H, body, defs)


def scene_us():
    W, H = 600, 800
    rng = random.Random(21)
    defs = lin("bg", [(0, "#120a2e"), (0.5, "#2c1b5a"), (1, "#7b3f7a")]) + MOON_DEFS + lin("hill", [(0, "#3b2a5e"), (1, "#1c1236")])
    body = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    body += stars(rng, 120, W, 520)
    # constellation heart
    pts = [(300, 300), (250, 230), (210, 210), (180, 240), (190, 290), (300, 380)]
    pts2 = [(300, 300), (350, 230), (390, 210), (420, 240), (410, 290), (300, 380)]
    for p in (pts, pts2):
        body += f'<polyline points="{" ".join(f"{a},{b}" for a, b in p)}" fill="none" stroke="#fff" stroke-width="1.2" opacity=".45" stroke-dasharray="3 5"/>'
        body += "".join(sparkle(a, b, 7, "#fff6d8") for a, b in p)
    body += moon(470, 110, 46)
    body += f'<path d="M-40 640 Q300 520 640 640 L640 800 L-40 800 Z" fill="url(#hill)"/>'
    body += flowers(rng, 18, 20, 580, 650, 780, ("#f48fb1", "#cdbdf0", "#fff"))
    body += him(225, 700, 1.45, eye=("closed", "closed"), mth="smile", la=(-44, -70), ra=(60, -78), tilt=8)
    body += her(375, 700, 1.45, eye=("closed", "closed"), mth="smile", la=(-64, -74), ra=(42, -66), tilt=-10, acc="flower")
    body += heart(300, 400, 30, "#ff6b8e", 0.95)
    body += "".join(
        f'<circle cx="{rng.uniform(0, W):.0f}" cy="{rng.uniform(540, 780):.0f}" r="{rng.uniform(2, 4):.1f}" fill="#fff3a8" opacity="{rng.uniform(.5, 1):.2f}"/>'
        for _ in range(26)
    )
    return svg(W, H, body, defs)


# ---------- chapters (800 x 600)
def ch1():
    W, H = 800, 600
    rng = random.Random(31)
    defs = lin("bg", [(0, "#bfe3ff"), (1, "#ffe1ec")]) + lin("gr", [(0, "#a8dca0"), (1, "#7cc47f")])
    body = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    body += cloud(150, 90, 1.1) + cloud(560, 70, 0.9) + cloud(700, 150, 0.6)
    body += ground(W, H, 470, "url(#gr)", 40)
    body += f'<path d="M330 600 Q380 520 400 455 Q420 520 470 600 Z" fill="#f3e1b5" opacity=".8"/>'
    body += tree_blossom(110, 500, 1.3, rng) + tree_blossom(700, 490, 1.15, random.Random(9))
    body += flowers(rng, 22, 0, W, 480, 590)
    body += him(285, 560, 1.15, eye=("open", "open"), mth="o", look=(4, 0), blushy=True, la=(-44, -70), ra=(40, -92))
    body += her(520, 560, 1.15, eye=("open", "open"), mth="shy", look=(-4, 0), blushy=True, acc="bow",
                ra=(46, -70), la=(-20, -96),
                hold=f'<g transform="translate(-12 -96) rotate(-8)"><rect x="-22" y="-16" width="44" height="32" rx="3" fill="#cdbdf0" stroke="{LINE}" stroke-width="2.5"/><path d="M0 -16 L0 16" stroke="{LINE}" stroke-width="2"/></g>')
    # spark between them
    body += sparkle(400, 230, 22, "#ffd27a") + sparkle(372, 200, 10, "#fff") + sparkle(430, 262, 9, "#fff")
    body += heart(400, 300, 20, "#e0486f") + heart(370, 340, 10, "#f48fb1", 0.9) + heart(432, 330, 12, "#f48fb1", 0.9)
    body += petal_field(rng, 40, W, 470)
    return svg(W, H, body, defs)


def ch2():
    W, H = 800, 600
    rng = random.Random(41)
    defs = lin("l", [(0, "#2b2459"), (1, "#5b3f8a")]) + lin("r", [(0, "#3a2160"), (1, "#8a4a86")]) + MOON_DEFS
    body = f'<rect width="400" height="{H}" fill="url(#l)"/><rect x="400" width="400" height="{H}" fill="url(#r)"/>'
    body += stars(rng, 60, W, 300)
    body += moon(400, 80, 34)
    # windows
    for wx in (70, 560):
        body += f'<rect x="{wx}" y="120" width="170" height="130" rx="10" fill="#1a1440" stroke="#d4af6a" stroke-width="5"/>'
        body += f'<path d="M{wx + 85} 120 L{wx + 85} 250 M{wx} 185 L{wx + 170} 185" stroke="#d4af6a" stroke-width="4"/>'
    body += f'<rect y="500" width="{W}" height="100" fill="#2a1f4a"/>'
    body += f'<path d="M398 0 L402 0 L402 600 L398 600 Z" fill="#fff" opacity=".25"/>'
    body += him(200, 590, 1.05, eye=("happy", "happy"), mth="smile", la=(-10, -118), ra=(12, -118), tilt=-6,
                front=phone(0, -122, 0, 1.15))
    body += her(600, 590, 1.05, eye=("happy", "happy"), mth="laugh", la=(-10, -112), ra=(12, -112), tilt=8, blushy=True,
                front=phone(0, -116, 0, 1.15))
    # chat bubbles in the middle
    body += speech(300, 230, 150, 50, "#fff", "left", label(375, 265, "hi :)", 30, "#6b3a44"))
    body += speech(355, 300, 150, 50, "#ffd6e2", "right", label(430, 335, "hey!! ♡", 30, "#6b3a44"))
    body += speech(300, 370, 120, 46, "#fff", "left", dots3(360, 393))
    body += floating_hearts(rng, 10, 330, 160, 480, 220, smin=6, smax=12)
    return svg(W, H, body, defs)


def ch3():
    W, H = 800, 600
    rng = random.Random(51)
    defs = lin("bg", [(0, "#ffb88c"), (0.5, "#ff8fab"), (1, "#c56cd6")]) + rad("hg", [(0, "#fff", 0.7), (1, "#fff", 0)])
    body = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    body += f'<circle cx="400" cy="230" r="230" fill="url(#hg)"/>'
    body += heart(400, 250, 160, "#ff5c85", 0.9) + heart(400, 250, 130, "#ff7f9d", 0.9)
    body += "".join(sparkle(rng.uniform(0, W), rng.uniform(0, 400), rng.uniform(5, 12), "#fff", 0.8) for _ in range(18))
    body += ground(W, H, 500, "#7a3f78", 30)
    body += her(270, 580, 1.2, eye=("happy", "happy"), mth="laugh", acc="flower", la=(-50, -80), ra=(-6, -150),
                hold="", tilt=-6)
    body += him(530, 580, 1.2, eye=("heart", "heart"), mth="smile", blushy=True, la=(-14, -150), ra=(14, -150), tilt=6)
    body += floating_hearts(rng, 14, 470, 60, 640, 300, ("#fff", "#ffd6e2", "#e0486f"), 8, 16)
    return svg(W, H, body, defs)


def ch4():
    W, H = 800, 600
    rng = random.Random(61)
    defs = lin("bg", [(0, "#2a1636"), (1, "#5a2a4a")]) + lin("tbl", [(0, "#fff7f0"), (1, "#f3e1d0")])
    body = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    body += bokeh(rng, 22, W, 320, ["#ffe08a", "#ffb3c7", "#fff3c4"], 8, 34)
    body += string_lights(-10, 410, 40, 40) + string_lights(390, 810, 40, 40)
    body += f'<rect x="80" y="160" width="200" height="140" rx="12" fill="#1e1030" stroke="#d4af6a" stroke-width="5"/>'
    body += moon(180, 230, 26, glow=False)
    body += him(250, 600, 1.15, eye=("happy", "happy"), mth="shy", blushy=True, la=(-40, -100), ra=(46, -120))
    body += her(550, 600, 1.15, eye=("closed", "closed"), mth="shy", blushy=True, acc="bow", la=(-46, -120), ra=(40, -100))
    # table
    body += f'<ellipse cx="400" cy="470" rx="250" ry="44" fill="url(#tbl)" stroke="{LINE}" stroke-width="3"/>'
    body += f'<path d="M150 470 L150 490 Q400 540 650 490 L650 470" fill="#e8cfc0" stroke="{LINE}" stroke-width="3"/>'
    body += f'<rect x="385" y="520" width="30" height="80" fill="#7a4a3a"/>'
    # cups
    for cx, col in ((320, "#f48fb1"), (480, "#9db8ec")):
        body += f'<path d="M{cx - 26} 420 L{cx + 26} 420 L{cx + 20} 462 Q{cx} 470 {cx - 20} 462 Z" fill="{col}" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>'
        body += f'<path d="M{cx + 24} 430 q16 0 14 14 q-2 10 -16 10" fill="none" stroke="{LINE}" stroke-width="3"/>'
        body += f'<ellipse cx="{cx}" cy="420" rx="26" ry="6" fill="#8a5a3a" stroke="{LINE}" stroke-width="2.5"/>'
        body += f'<path d="M{cx - 6} 408 q-8 -14 0 -26 q8 -12 0 -24" stroke="#fff" stroke-width="3" fill="none" opacity=".6" stroke-linecap="round"/>'
    body += heart(400, 360, 18, "#ff6b8e")
    # candle
    body += f'<rect x="392" y="420" width="16" height="40" rx="3" fill="#fff4e0" stroke="{LINE}" stroke-width="2.5"/>'
    body += f'<circle cx="400" cy="404" r="26" fill="#ffd27a" opacity=".3"/><path d="M400 392 Q410 406 400 418 Q390 406 400 392 Z" fill="#ffb53d"/>'
    body += f'<path d="M370 470 q-8 -14 4 -20 q12 6 4 20 Z M430 470 q-8 -14 4 -20 q12 6 4 20 Z" fill="#e0486f"/>'
    return svg(W, H, body, defs)


def ferris(x, y, r):
    out = [f'<g transform="translate({x} {y})">']
    out.append(f'<path d="M0 0 L-{r * 0.7} {r * 1.3} M0 0 L{r * 0.7} {r * 1.3}" stroke="#f3e1b5" stroke-width="8"/>')
    out.append(f'<circle r="{r}" fill="none" stroke="#f3e1b5" stroke-width="6"/>')
    out.append(f'<circle r="{r * 0.85}" fill="none" stroke="#f3e1b5" stroke-width="2" opacity=".6"/>')
    cols = ["#f48fb1", "#cdbdf0", "#ffd27a", "#9db8ec", "#e0486f", "#a8dca0", "#f48fb1", "#cdbdf0"]
    for i in range(8):
        a = i * math.pi / 4
        cx, cy = r * math.cos(a), r * math.sin(a)
        out.append(f'<path d="M0 0 L{cx:.0f} {cy:.0f}" stroke="#f3e1b5" stroke-width="3"/>')
        out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="4" fill="#ffe08a"/>')
        out.append(f'<rect x="{cx - 16:.0f}" y="{cy + 4:.0f}" width="32" height="24" rx="8" fill="{cols[i]}" stroke="{LINE}" stroke-width="2"/>')
    out.append('<circle r="10" fill="#ffd27a"/></g>')
    return "".join(out)


def ch5():
    W, H = 800, 600
    rng = random.Random(71)
    defs = lin("bg", [(0, "#3a2a6e"), (0.55, "#b25a9a"), (1, "#ffb88c")])
    body = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    body += stars(rng, 50, W, 220)
    body += ferris(590, 240, 150)
    body += f'<path d="M0 420 L60 420 L60 380 L110 380 L110 430 L170 430 L170 360 L220 360 L220 440 L0 440 Z" fill="#2a1a4a" opacity=".7"/>'
    body += ground(W, H, 480, "#4a2a5a", 20)
    body += string_lights(-10, 300, 300, 30)
    cotton = (
        f'<g transform="translate(50 -150)"><path d="M0 0 L0 50" stroke="#f3e1b5" stroke-width="5"/>'
        f'<circle cx="0" cy="-18" r="26" fill="#ffb3d1" stroke="{LINE}" stroke-width="2.5"/><circle cx="-14" cy="-8" r="16" fill="#ffc8de"/><circle cx="12" cy="-28" r="14" fill="#ffc8de"/></g>'
    )
    body += him(300, 580, 1.15, eye=("happy", "happy"), mth="laugh", la=(-40, -190), ra=(64, -82))
    body += balloon(256, 200, "#e0486f", 1.0, (258, 365))
    body += her(450, 580, 1.15, eye=("open", "open"), look=(-4, 0), mth="laugh", acc="bow", la=(-66, -86), ra=(50, -110), front=cotton)
    body += "".join(sparkle(rng.uniform(0, W), rng.uniform(0, 460), rng.uniform(5, 10), "#ffe08a", 0.9) for _ in range(10))
    return svg(W, H, body, defs)


def umbrella(x, y, r, color="#e0486f"):
    return (
        f'<g transform="translate({x} {y})">'
        f'<path d="M0 0 L0 {r * 1.25} q0 16 -14 16" stroke="{LINE}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        f'<path d="M-{r} 0 A{r} {r * 0.8} 0 0 1 {r} 0 Q{r * 0.75} -14 {r * 0.5} 0 Q{r * 0.25} -14 0 0 Q-{r * 0.25} -14 -{r * 0.5} 0 Q-{r * 0.75} -14 -{r} 0 Z" fill="{color}" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>'
        f'<path d="M0 -{r * 0.8} Q-{r * 0.35} -{r * 0.4} -{r * 0.5} 0 M0 -{r * 0.8} Q{r * 0.35} -{r * 0.4} {r * 0.5} 0" stroke="#fff" stroke-width="2" fill="none" opacity=".5"/>'
        + heart(0, -r * 0.4, 14, "#fff", 0.85)
        + "</g>"
    )


def rain(rng, n, x0, x1, y0, y1):
    return "".join(
        f'<path d="M{(x := rng.uniform(x0, x1)):.0f} {(y := rng.uniform(y0, y1)):.0f} l-6 18" stroke="#bcd6ff" stroke-width="2.5" stroke-linecap="round" opacity=".7"/>'
        for _ in range(n)
    )


def ch6():
    W, H = 800, 600
    rng = random.Random(81)
    defs = lin("bg", [(0, "#6a7aa0"), (0.5, "#a7a3c8"), (1, "#f6c7d6")], 0, 0, 1, 0)
    body = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    # rainbow on the right
    for i, c in enumerate(["#ff9aa2", "#ffcf9a", "#fff1a1", "#b5ead7", "#a8c8ff", "#cdb4ff"]):
        r = 330 - i * 16
        body += f'<path d="M{700 - r} 520 A{r} {r} 0 0 1 {700 + r} 520" stroke="{c}" stroke-width="16" fill="none" opacity=".75"/>'
    body += cloud(150, 90, 1.6, "#5d6488") + cloud(320, 70, 1.2, "#6d7598") + cloud(60, 140, 1, "#545c80")
    body += rain(rng, 90, 0, 470, 120, 560)
    body += sun(740, 80, 40)
    body += ground(W, H, 520, "#8a7aa8", 16)
    body += f'<ellipse cx="200" cy="550" rx="90" ry="10" fill="#bcd6ff" opacity=".5"/>'
    body += umbrella(400, 170, 150)
    body += him(330, 580, 1.15, eye=("closed", "closed"), mth="smile", la=(-40, -70), ra=(60, -230), tilt=6)
    body += her(470, 580, 1.15, eye=("closed", "closed"), mth="smile", acc="bow", la=(-64, -84), ra=(40, -66), tilt=-10, blushy=True)
    body += heart(400, 330, 22, "#e0486f")
    body += "".join(sparkle(rng.uniform(560, 790), rng.uniform(140, 480), rng.uniform(5, 10), "#fff", 0.9) for _ in range(8))
    return svg(W, H, body, defs)


def ch7():
    W, H = 800, 600
    rng = random.Random(91)
    defs = lin("bg", [(0, "#ff9a8b"), (0.45, "#ffc3a0"), (1, "#ffe3c4")]) + lin("gr", [(0, "#d98aa6"), (1, "#a8608a")])
    body = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    body += f'<circle cx="400" cy="300" r="260" fill="#fff3d6" opacity=".4"/>'
    body += heart(400, 300, 170, "#ffdf9e", 0.9) + heart(400, 300, 140, "#ffcf7a", 0.9)
    body += cloud(130, 140, 0.9, "#fff", 0.7) + cloud(690, 110, 1.1, "#fff", 0.7)
    body += birds(560, 180, 3) + birds(180, 230, 2)
    body += ground(W, H, 470, "url(#gr)", 50)
    body += flowers(rng, 30, 0, W, 470, 595, ("#fff", "#ffe08a", "#f48fb1", "#cdbdf0"))
    body += him(330, 580, 1.2, eye=("happy", "happy"), mth="smile", la=(-44, -70), ra=(60, -78), tilt=4)
    body += her(470, 580, 1.2, eye=("happy", "happy"), mth="smile", acc="flower", la=(-64, -74), ra=(42, -66), tilt=-6)
    body += heart(400, 300, 18, "#e0486f") + heart(370, 270, 10, "#e0486f", 0.8) + heart(432, 262, 12, "#e0486f", 0.8)
    body += petal_field(rng, 26, W, 460, "#fff")
    return svg(W, H, body, defs)


SCENES = {
    "her.svg": scene_her,
    "us.svg": scene_us,
    "chapter-1.svg": ch1, "chapter-2.svg": ch2, "chapter-3.svg": ch3, "chapter-4.svg": ch4,
    "chapter-5.svg": ch5, "chapter-6.svg": ch6, "chapter-7.svg": ch7,
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in SCENES.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(fn())
        print("wrote", name)
