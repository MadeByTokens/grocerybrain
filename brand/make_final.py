"""Make the final Grocery Brain logo files (idea 2, the shopping cart).

Run: python3 brand/make_final.py   (needs fontTools, Lato, Google Chrome for the PNG files)
"""
import subprocess, tempfile
from pathlib import Path
import make_logos as m

OUT = Path(__file__).parent / "final"; OUT.mkdir(exist_ok=True)
CREAM, TILE = "#fff6e5", "#2e7d4f"

def cart(line=m.INK, small=False):
    w = 15 if small else 11
    fold = '<path d="M0 -70 C-9 -58 9 -48 0 -34 M34 -54 C54 -50 50 -30 34 -30 M-34 -54 C-54 -50 -50 -30 -34 -30" fill="none" stroke="%s" stroke-width="11" stroke-linecap="round"/>' % m.FOLD
    face = (f'<g fill="{m.INK}"><circle cx="-28" cy="4" r="12"/><circle cx="28" cy="4" r="12"/></g>'
            f'<path d="M-20 24 Q0 46 20 24" fill="none" stroke="{m.INK}" stroke-width="11" stroke-linecap="round"/>')
    head = m.blob(m.PINK, line, 14 if small else 10) + (fold + face if small else m.folds(m.FOLD) + m.face())
    bars = "M14 40 V74" if small else "M-34 32 L-28 82 M14 32 V82 M62 32 L56 82"
    s = f'fill="none" stroke="{m.INK}" stroke-width="{9 if not small else 12}" stroke-linecap="round"'
    return (f'<g transform="translate(14 -36) scale(.86)">{head}</g>'
            f'<path d="M-84 24 L112 24 L94 84 Q92 90 84 90 L-60 90 Q-68 90 -70 84 Z" fill="#ffd166" stroke="{line}" stroke-width="{w}" stroke-linejoin="round"/>'
            f'<path d="{"M-24 44 L-20 74 M14 44 V74 M52 44 L48 74" if small else bars}" {s}/>'
            f'<path d="M-134 -26 L-108 -26 Q-98 -26 -96 -18 L-84 24" fill="none" stroke="{line}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<g fill="{"#fff" if line == m.INK else m.INK}" stroke="{line}" stroke-width="{w}"><circle cx="-42" cy="116" r="13"/><circle cx="66" cy="116" r="13"/></g>')

def full(line, c1, c2):
    a, wa = m.text("Grocery", 175, -12, 104, c1); b, wb = m.text("Brain", 175, 92, 104, c2)
    return m.svg(f"-150 -150 {175 + max(wa, wb) + 170:.0f} 300", cart(line) + a + b)

def tile(r):  # app icon: phones cut the corners, so everything stays inside the middle
    return m.svg("-200 -200 400 400", f'<rect x="-200" y="-200" width="400" height="400" rx="{r}" fill="{TILE}"/><g transform="translate(8 6) scale(1.02)">{cart(CREAM, True)}</g>')

files = {"logo": full(m.INK, m.INK, m.GREEN), "logo-on-dark": full(CREAM, CREAM, "#8fdc8f"),
         "picture": m.svg("-150 -150 300 300", cart()), "app-icon": tile(0), "favicon": tile(80)}
# With its own background: readable on any page, light or dark (used in the README).
head, rest = files["logo"].split(">", 1)
files["logo-card"] = head.replace("-150 -150 723 300", "-180 -165 783 330") + '><rect x="-180" y="-165" width="783" height="330" rx="36" fill="#fffdf8"/>' + rest
for n, s in files.items(): (OUT / f"{n}.svg").write_text(s + "\n")

def png(name, size, out):
    with tempfile.TemporaryDirectory() as t:
        h = Path(t) / "p.html"; h.write_text(f"<style>*{{margin:0}}svg{{display:block;width:{size}px;height:{size}px}}</style>{files[name]}")
        big = Path(t) / "b.png"
        subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000", f"--user-data-dir={t}/u",
                        f"--window-size={max(size, 520)},{max(size, 520)}", f"--screenshot={big}", f"file://{h}"], check=True, capture_output=True, timeout=30)
        subprocess.run(["convert", str(big), "-crop", f"{size}x{size}+0+0", "+repage", "-strip", str(OUT / out)], check=True)

if __name__ == "__main__":
    png("app-icon", 512, "app-icon-512.png")
    for s in (192, 180): subprocess.run(["convert", str(OUT / "app-icon-512.png"), "-resize", f"{s}x{s}", "-strip", str(OUT / f"app-icon-{s}.png")], check=True)
