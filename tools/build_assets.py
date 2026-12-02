"""Build the static SVGs of the Kloups Studio profile: hero, buttons, stack, method.

    python tools/build_assets.py

Stdlib only. Project cards are rendered by tools/cards.py.
"""
from __future__ import annotations

from da import BG, BLUE, BLUE_LIGHT, CREAM, LINE, MUTED, PANEL, icon, svg, text, write


def hero() -> None:
    w, h = 1400, 340
    dots = []
    for x in range(780, 1400, 18):
        for y in range(14, h, 18):
            t = ((x - 780) / 620) * 0.55 + (y / h) * 0.45
            dots.append(f'<circle cx="{x}" cy="{y}" r="{round(1.0 + 6.4 * t * t, 2)}"/>')
    body = f"""
<defs>
  <linearGradient id="sweep" x1="0" x2="1">
    <stop offset="0" stop-color="{BLUE}"/><stop offset=".42" stop-color="{BLUE}"/>
    <stop offset=".5" stop-color="{CREAM}"/><stop offset=".58" stop-color="{BLUE}"/><stop offset="1" stop-color="{BLUE}"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".22" stop-color="{BG}" stop-opacity="0"/></linearGradient>
  <mask id="dots"><g fill="#fff">{''.join(dots)}</g></mask>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="24"/></clipPath>
</defs>
<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="{BG}"/>
  <g mask="url(#dots)"><rect class="sweep" x="-500" width="2400" height="{h}" fill="url(#sweep)"/></g>
  <rect x="760" width="640" height="{h}" fill="url(#fade)"/>
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="23.5" fill="none" stroke="{LINE}"/>
{text(72, 82, "KLOUPS STUDIO  ·  FRANCE", 17, 700, BLUE_LIGHT, spacing=4)}
{text(68, 162, "Studio indépendant", 74, 800, CREAM, spacing=-2)}
{text(68, 238, "de développement", 74, 800, CREAM, spacing=-2)}
<circle cx="80" cy="292" r="6" fill="{BLUE_LIGHT}"/>
<circle class="pulse" cx="80" cy="292" r="6" fill="none" stroke="{BLUE_LIGHT}" stroke-width="2"/>
{text(98, 299, "Applications Windows et Linux  ·  Sites web  ·  Outils numériques", 20, 500, MUTED)}
"""
    css = (".sweep{animation:sweep 7s ease-in-out infinite alternate}"
           "@keyframes sweep{from{transform:translateX(-260px)}to{transform:translateX(560px)}}"
           ".pulse{transform-origin:80px 292px;animation:pulse 2.4s ease-out infinite}"
           "@keyframes pulse{from{transform:scale(1);opacity:.9}to{transform:scale(3);opacity:0}}")
    write("hero.svg", svg(w, h, "Kloups Studio — studio indépendant de développement",
                          "Studio indépendant de développement basé en France : applications Windows et Linux, "
                          "sites web et outils numériques, à côté d'une trame de points bleus.", body, css))


def button(name: str, label: str, primary: bool = False) -> None:
    h = 84
    w = int(len(label) * 15.5 + 150)
    fill, stroke = (BLUE, BLUE) if primary else (PANEL, LINE)
    arrow = CREAM if primary else BLUE_LIGHT
    body = f"""
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="{fill}" stroke="{stroke}" stroke-width="2"/>
{text(36, 53, label, 27, 700, CREAM)}
<path d="M{w - 62} {h / 2 + 9}l18-18m-12 0h12v12" fill="none" stroke="{arrow}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
"""
    write(f"btn-{name}.svg", svg(w, h, label, f"Bouton : {label}", body, weights=(700,)))


def stack() -> None:
    w, row_h, gap = 1400, 118, 14
    rows = [
        ("01", "Applications", "Rust · Qt / QML · C# / WPF · Python", ["rust", "qt", "cs", "python"]),
        ("02", "Web", "TypeScript · React · Next.js · Tailwind CSS",
         ["ts", "js", "html", "css", "react", "nextjs", "nodejs", "tailwind"]),
        ("03", "Infrastructure", "Linux · Docker · Nginx · GitHub · Vercel",
         ["linux", "docker", "nginx", "git", "github", "vercel"]),
    ]
    h = len(rows) * row_h + (len(rows) - 1) * gap
    parts = []
    for i, (num, label, sub, icons) in enumerate(rows):
        y = i * (row_h + gap)
        parts.append(f'<rect x="1" y="{y + 1}" width="{w - 2}" height="{row_h - 2}" rx="20" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>')
        parts.append(text(40, y + 54, num, 18, 700, BLUE_LIGHT, spacing=2))
        parts.append(text(88, y + 56, label, 30, 800, CREAM))
        parts.append(text(88, y + 88, sub, 19, 500, MUTED))
        size, step = 60, 72
        x0 = w - 40 - (len(icons) - 1) * step - size
        for j, name in enumerate(icons):
            parts.append(icon(name, x0 + j * step, y + (row_h - size) / 2, size))
    write("stack.svg", svg(w, h, "Langages et outils",
                           "Applications : Rust, Qt/QML, C#/WPF, Python. Web : TypeScript, JavaScript, HTML, CSS, "
                           "React, Next.js, Node.js, Tailwind CSS. Infrastructure : Linux, Docker, Nginx, Git, "
                           "GitHub, Vercel.", "\n".join(parts)))


def method() -> None:
    w, h = 1400, 230
    steps = [
        ("01", "Partir d'un usage", "Un besoin concret, pas une liste", "de fonctionnalités."),
        ("02", "Tester tôt", "Une première version utilisable,", "éprouvée sur de vrais cas."),
        ("03", "Soigner et documenter", "Interface, documentation et état", "du projet clairs dans chaque dépôt."),
    ]
    col = (w - 2 * 28) / 3
    parts = []
    for i, (num, title, l1, l2) in enumerate(steps):
        x = i * (col + 28)
        parts.append(f'<rect x="{x + 1}" y="1" width="{col - 2}" height="{h - 2}" rx="20" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>')
        parts.append(text(x + 36, 78, num, 46, 800, BLUE, spacing=-1))
        if i < 2:
            parts.append(f'<path d="M{x + col - 36} 62h-60" stroke="{LINE}" stroke-width="2"/>'
                         f'<path class="flow" d="M{x + col - 96} 62h60" stroke="{BLUE_LIGHT}" stroke-width="2" stroke-dasharray="6 54"/>')
        parts.append(text(x + 36, 132, title, 28, 800, CREAM))
        parts.append(text(x + 36, 170, l1, 19, 500, MUTED))
        parts.append(text(x + 36, 198, l2, 19, 500, MUTED))
    css = ".flow{animation:flow 2.2s linear infinite}@keyframes flow{to{stroke-dashoffset:-60}}"
    write("method.svg", svg(w, h, "Comment nous travaillons",
                            "1. Partir d'un usage. 2. Tester tôt une première version. "
                            "3. Soigner l'interface et la documentation de chaque dépôt.", "\n".join(parts), css))


if __name__ == "__main__":
    hero()
    button("decouvrir", "Découvrir le studio", primary=True)
    button("depots", "Parcourir les dépôts")
    button("site", "kloups.fr", primary=True)
    stack()
    method()
