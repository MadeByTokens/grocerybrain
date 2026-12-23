"""Draw the Grocery Brain logo ideas as SVG files, plus one page to compare them.

Run: python3 brand/make_logos.py   (needs fontTools and the Lato font)
Letters are saved as shapes, so the SVG files look the same on every device.
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

OUT = Path(__file__).parent / "logos"
FONT = TTFont("/usr/share/fonts/truetype/lato/Lato-Black.ttf")
INK, PINK, FOLD, GREEN, LEAF = "#2b2140", "#ff9eb0", "#d95f7c", "#2e7d4f", "#5fb55f"

def text(s, x, y, size, fill):
    gs, cmap, k = FONT.getGlyphSet(), FONT.getBestCmap(), size / FONT["head"].unitsPerEm
    out, cx = [], 0
    for ch in s:
        g = cmap[ord(ch)]; p = SVGPathPen(gs); gs[g].draw(p)
        out.append(f'<path transform="translate({cx} 0)" d="{p.getCommands()}"/>'); cx += gs[g].width
    return f'<g fill="{fill}" transform="translate({x} {y}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g>', cx * k

LOBES = [(0, -2, 62), (0, 40, 34)] + [(s * x, y, r) for s in (1, -1)
         for x, y, r in ((28, -48, 34), (66, -22, 34), (74, 18, 32), (40, 40, 34))]

def blob(fill, line, w=8):
    c = lambda extra: "".join(f'<circle cx="{x}" cy="{y}" r="{r + extra}"/>' for x, y, r in LOBES)
    return f'<g fill="{line}">{c(w)}</g><g fill="{fill}">{c(0)}</g>'

def folds(color, w=7, low=True):
    half = "M22 -62 C44 -66 50 -44 34 -36 M64 -40 C84 -32 78 -10 58 -14 M46 -14 C36 -10 34 -22 40 -26"
    if low: half += " M88 12 C84 30 68 28 64 18"
    g = f'<path d="{half}"/>'
    return (f'<g fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M0 -70 C-9 -58 9 -48 0 -30"/>{g}<g transform="scale(-1 1)">{g}</g></g>')

def face(color=INK, cheeks=True):
    ch = '<g fill="#ff6f8d" opacity=".55"><circle cx="-42" cy="22" r="9"/><circle cx="42" cy="22" r="9"/></g>' if cheeks else ""
    return (f'{ch}<g fill="{color}"><circle cx="-24" cy="8" r="8"/><circle cx="24" cy="8" r="8"/></g>'
            f'<path d="M-17 23 Q0 43 17 23" fill="none" stroke="{color}" stroke-width="7" stroke-linecap="round"/>')

def brain(): return blob(PINK, INK) + folds(FOLD) + face()

def bag():
    return (f'<g stroke="{INK}" stroke-width="8" stroke-linejoin="round">'
            f'<path d="M74 40 L88 -78 Q104 -100 116 -76 L104 40 Z" fill="#f2c078"/>'
            f'<path d="M-84 40 C-92 0 -112 -30 -122 -62 C-92 -66 -74 -40 -72 -6 C-66 10 -62 30 -62 40 Z" fill="{LEAF}"/></g>'
            f'<path d="M92 -48 l14 8 M88 -22 l14 8" stroke="#b9803a" stroke-width="6" stroke-linecap="round"/>'
            f'<g transform="translate(0 -26) scale(.86)">{brain()}</g>'
            f'<path d="M-104 24 L-78 36 L-52 24 L-26 36 L0 24 L26 36 L52 24 L78 36 L104 24 L94 124 Q93 132 84 132 L-84 132 Q-93 132 -94 124 Z" '
            f'fill="#d9a066" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>')

def cart():
    return (f'<g transform="translate(14 -34) scale(.84)">{brain()}</g>'
            f'<path d="M-84 24 L112 24 L94 84 Q92 90 84 90 L-60 90 Q-68 90 -70 84 Z" fill="#ffd166" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<path d="M-134 -26 L-106 -26 Q-98 -26 -96 -18 L-84 24 M-34 28 L-28 86 M14 28 V86 M62 28 L56 86" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<g fill="#fff" stroke="{INK}" stroke-width="9"><circle cx="-42" cy="114" r="13"/><circle cx="66" cy="114" r="13"/></g>')

def apple():
    return (f'<path d="M0 -62 C-30 -92 -112 -80 -112 4 C-112 72 -62 124 -30 122 C-16 121 -10 114 0 114 C10 114 16 121 30 122 C62 124 112 72 112 4 C112 -80 30 -92 0 -62 Z" fill="#e5484d" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M0 -62 C0 -86 6 -102 18 -114" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M12 -90 C30 -124 66 -122 80 -112 C70 -88 40 -76 12 -90 Z" fill="{LEAF}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<g transform="translate(0 14) scale(1.02)">{folds("#ffc9cf", 8)}{face("#fff", False)}</g>')

def broccoli():
    return (f'<path d="M-46 20 C-40 60 -48 96 -40 122 Q0 138 40 122 C48 96 40 60 46 20 Z" fill="#b5dd8b" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<g transform="translate(0 -42)">{blob(LEAF, INK)}{folds("#2f7d3b", 8)}</g>'
            f'<path d="M-42 44 C-41 70 -44 98 -37 118 Q0 132 37 118 C44 98 41 70 42 44 Q0 62 -42 44 Z" fill="#b5dd8b"/>'
            f'<g transform="translate(0 72) scale(.82)">{face()}</g>')

def tag():
    return (f'<g transform="rotate(-8)"><path d="M-128 0 L-74 -78 Q-68 -86 -58 -86 L118 -86 Q130 -86 130 -74 L130 74 Q130 86 118 86 L-58 86 Q-68 86 -74 78 Z" fill="#ffd166" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
            f'<circle cx="-86" cy="0" r="12" fill="#fff" stroke="{INK}" stroke-width="8"/><g transform="translate(36 3) scale(.72)">{brain()}</g></g>')

def badge():
    return (f'<circle r="130" fill="{GREEN}"/><g transform="translate(0 16) scale(.92)">{blob("#fff", "#fff", 0)}{folds(GREEN, 9)}{face(GREEN, False)}</g>'
            f'<path d="M2 -62 C-2 -96 24 -112 58 -108 C58 -78 34 -60 2 -62 Z" fill="#a8e06c"/>')

IDEAS = [("1-bag", "Grocery bag", bag), ("2-cart", "Shopping cart", cart), ("3-apple", "Apple", apple),
         ("4-broccoli", "Broccoli", broccoli), ("5-price-tag", "Price tag", tag), ("6-badge", "Simple badge", badge)]

def svg(vb, body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="Grocery Brain">{body}</svg>'

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True); cards = []
    for name, title, draw in IDEAS:
        icon = svg("-150 -150 300 300", draw())
        a, wa = text("Grocery", 175, -12, 104, INK); b, wb = text("Brain", 175, 92, 104, GREEN)
        full = svg(f"-150 -150 {175 + max(wa, wb) + 170:.0f} 300", draw() + a + b)
        (OUT / f"{name}-icon.svg").write_text(icon + "\n"); (OUT / f"{name}.svg").write_text(full + "\n")
        cards.append(f'<div class=c><h2>{name[0]}. {title}</h2><div class=f>{full}</div><div class=s><i style="width:64px">{icon}</i><i style="width:32px">{icon}</i><b><i style="width:64px">{icon}</i></b><small>small sizes, and on dark</small></div></div>')
    (OUT / "compare.html").write_text('<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Grocery Brain logo ideas</title><style>'
        'body{font-family:Lato,sans-serif;margin:24px;background:#eee9df;color:#2b2140}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;max-width:1200px;margin:auto}'
        '.c{background:#fff;border-radius:16px;padding:18px}h2{margin:0 0 8px;font-size:22px}.f svg{width:100%}.s{display:flex;align-items:center;gap:14px}.s svg{display:block}.s i{display:block}.s b{background:#2b2140;padding:8px;border-radius:12px}'
        f'</style><main>{"".join(cards)}</main></html>\n')
