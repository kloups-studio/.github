"""Render the 3:1 project cards (assets/card-*.png) with headless Chrome.

    python tools/cards.py [path/to/chrome]

Each card: big title, accent subtitle and a glowing core icon linked to three
satellites, in the style of the Knowledge Core and DroidSuit cards.
Icons are simple line glyphs drawn here; no third-party logos are used.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ASSETS = TOOLS.parent / "assets"
CHROME = sys.argv[1] if len(sys.argv) > 1 else r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# 100 × 100 line glyphs
G = {
    "gamepad": '<path d="M24 34h52a16 16 0 0 1 16 16v6c0 18-16 24-25 11l-6-9H39l-6 9C24 80 8 74 8 56v-6a16 16 0 0 1 16-16z"/>'
               '<path d="M30 46v16M22 54h16"/><circle cx="66" cy="50" r="3"/><circle cx="76" cy="58" r="3"/>',
    "circle": '<circle cx="50" cy="50" r="32"/><circle cx="50" cy="50" r="16"/>',
    "triangle": '<path d="M50 16 86 80H14z"/><path d="M50 40 66 68H34z"/>',
    "square": '<rect x="18" y="18" width="64" height="64" rx="4"/><rect x="36" y="36" width="28" height="28" rx="2"/>',
    "chip": '<rect x="26" y="26" width="48" height="48" rx="7"/><rect x="40" y="40" width="20" height="20" rx="3"/>'
            '<path d="M38 12v14M50 12v14M62 12v14M38 74v14M50 74v14M62 74v14M12 38h14M12 50h14M12 62h14M74 38h14M74 50h14M74 62h14"/>',
    "image": '<rect x="14" y="20" width="72" height="60" rx="9"/><circle cx="36" cy="40" r="7"/><path d="M18 76l24-24 14 14 10-10 18 18"/>',
    "search": '<circle cx="44" cy="44" r="25"/><path d="M63 63l21 21"/>',
    "doc": '<path d="M28 12h30l18 18v58H28z"/><path d="M58 12v18h18M38 54h28M38 68h28"/>',
    "clock": '<circle cx="50" cy="50" r="36"/><path d="M50 28v22l15 10"/>',
    "calendar": '<rect x="16" y="22" width="68" height="62" rx="9"/><path d="M16 42h68M34 12v18M66 12v18"/>',
    "bell": '<path d="M30 66V46a20 20 0 0 1 40 0v20l9 9H21z"/><path d="M42 84a8 8 0 0 0 16 0"/>',
    "lock": '<rect x="22" y="44" width="56" height="42" rx="9"/><path d="M34 44V32a16 16 0 0 1 32 0v12M50 60v10"/>',
    "sliders": '<path d="M16 28h68M16 50h68M16 72h68"/><circle cx="36" cy="28" r="8"/><circle cx="64" cy="50" r="8"/><circle cx="44" cy="72" r="8"/>',
    "gauge": '<path d="M14 70a36 36 0 0 1 72 0"/><path d="M50 70l18-22"/><circle cx="50" cy="70" r="5"/>',
    "wrench": '<path d="M64 14a20 20 0 0 0-22 27L14 69l17 17 28-28a20 20 0 0 0 27-22L73 49l-13-4-4-13z"/>',
    "camera": '<rect x="12" y="30" width="76" height="52" rx="9"/><circle cx="50" cy="56" r="14"/><path d="M36 30l7-12h14l7 12"/>',
    "code": '<path d="M34 30 14 50l20 20M66 30l20 20-20 20M57 20 43 80"/>',
    "building": '<path d="M22 86V30l28-16 28 16v56M14 86h72M40 86V66h20v20M36 40h8M56 40h8M36 53h8M56 53h8"/>',
    "car": '<path d="M12 66V52l12-20h52l12 20v14z"/><path d="M12 52h76"/><circle cx="30" cy="68" r="8"/><circle cx="70" cy="68" r="8"/>',
}

CARDS = [
    dict(slug="gametune", title="GameTune", subtitle="Réglages gaming pour Windows",
         accent="#ffb547", light="#ffd89a", deep="#ff7a1a", bg="#2a1a08", sat="#3a2510",
         core="sliders", sats=["gauge", "wrench", "camera"]),
    dict(slug="console-launcher", title="Console Launcher", subtitle="Bibliothèque de jeux · Windows & Linux",
         accent="#5b7bff", light="#b9c8ff", deep="#3155e7", bg="#0f1a3d", sat="#16224a",
         core="gamepad", sats=["circle", "triangle", "square"]),
    dict(slug="lg-firmware-explorer", title="LG Firmware Explorer", subtitle="Du firmware aux ressources",
         accent="#86c9ad", light="#c9f0de", deep="#247954", bg="#102a22", sat="#173a30",
         core="chip", sats=["image", "search", "doc"]),
    dict(slug="focus-heure", title="Focus Heure", subtitle="Créneaux de concentration · Windows 11",
         accent="#e8e8e8", light="#ffffff", deep="#9a9a9a", bg="#222222", sat="#2a2a2a",
         core="clock", sats=["calendar", "bell", "lock"]),
    dict(slug="fivem-finder", title="FiveM Finder", subtitle="Ressources FiveM en une recherche",
         accent="#ff8a3d", light="#ffc9a3", deep="#e8590c", bg="#2b1408", sat="#3a1c0c",
         core="search", sats=["code", "building", "car"]),
]

TEMPLATE = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:J;font-weight:800;src:url({fonts}/jakarta-800.woff2)}}
@font-face{{font-family:J;font-weight:700;src:url({fonts}/jakarta-700.woff2)}}
html,body{{margin:0;width:2172px;height:724px;overflow:hidden}}
body{{background:radial-gradient(900px 600px at 1720px 360px,{bg} 0%,#0b0d10 62%,#08090b 80%);font-family:J,sans-serif;position:relative}}
h1{{position:absolute;left:70px;bottom:326px;margin:0;color:#fff;font-size:{title_size}px;font-weight:800;letter-spacing:-5px;line-height:1;white-space:nowrap}}
p{{position:absolute;left:76px;top:{sub_top}px;margin:0;color:{light};font-size:{sub_size}px;font-weight:700;letter-spacing:-1px;line-height:1;white-space:nowrap}}
svg{{position:absolute;left:1380px;top:0}}
</style></head><body><h1>{title}</h1><p>{subtitle}</p>
<svg width="792" height="724" viewBox="0 0 792 724">
<defs>
 <linearGradient id="core" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{light}"/><stop offset=".55" stop-color="{accent}"/><stop offset="1" stop-color="{deep}"/></linearGradient>
 <linearGradient id="sat" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{sat}"/><stop offset="1" stop-color="#101214"/></linearGradient>
 <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="38"/></filter>
 <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dy="14" stdDeviation="16" flood-opacity=".55"/></filter>
</defs>
<circle cx="300" cy="362" r="290" fill="none" stroke="{accent}" stroke-opacity=".45" stroke-width="5" stroke-dasharray="0 22" stroke-linecap="round"/>
<g fill="none" stroke="{light}" stroke-opacity=".8" stroke-width="5"><path d="M330 220C345 150 420 140 500 140"/><path d="M445 362H560"/><path d="M300 505C315 575 400 588 470 588"/></g>
<g fill="{light}"><circle cx="500" cy="140" r="13"/><circle cx="330" cy="222" r="13"/><circle cx="445" cy="362" r="13"/><circle cx="560" cy="362" r="13"/><circle cx="300" cy="503" r="13"/><circle cx="470" cy="588" r="13"/></g>
<rect x="160" y="222" width="285" height="282" rx="72" fill="{accent}" opacity=".5" filter="url(#glow)"/>
<g filter="url(#shadow)"><rect x="160" y="222" width="285" height="282" rx="72" fill="url(#core)"/>
<rect x="160" y="222" width="285" height="282" rx="72" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="4"/></g>
<g transform="translate(222 283) scale(1.6)" fill="none" stroke="#0d0f12" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">{core}</g>
<g filter="url(#shadow)" fill="url(#sat)" stroke="{accent}" stroke-opacity=".35" stroke-width="3">
 <rect x="514" y="56" width="170" height="170" rx="40"/><rect x="574" y="277" width="170" height="170" rx="40"/><rect x="484" y="503" width="170" height="170" rx="40"/></g>
<g fill="none" stroke="{light}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">
 <g transform="translate(554 96) scale(.9)">{s0}</g><g transform="translate(614 317) scale(.9)">{s1}</g><g transform="translate(524 543) scale(.9)">{s2}</g></g>
</svg>
<script>
for (const [sel, max] of [["h1", 1250], ["p", 1250]]) {{
  const el = document.querySelector(sel);
  let s = parseFloat(getComputedStyle(el).fontSize);
  while (el.scrollWidth > max && s > 40) {{ s -= 2; el.style.fontSize = s + "px"; }}
}}
</script></body></html>"""


def render(card: dict, out_dir: Path, tmp: Path) -> None:
    size = card.get("title_size", 212)
    html = TEMPLATE.format(
        fonts=(TOOLS / "fonts").as_uri(), title=card["title"], subtitle=card["subtitle"],
        title_size=size, title_top=int(186 + (212 - size) * 0.6), sub_top=418,
        sub_size=card.get("sub_size", 76 if len(card["subtitle"]) > 30 else 84),
        accent=card["accent"], light=card["light"], deep=card["deep"], bg=card["bg"], sat=card["sat"],
        core=G[card["core"]], s0=G[card["sats"][0]], s1=G[card["sats"][1]], s2=G[card["sats"][2]],
    )
    src = tmp / f"{card['slug']}.html"
    src.write_text(html, encoding="utf-8")
    out = out_dir / f"card-{card['slug']}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    f"--user-data-dir={tmp / 'ud'}", "--force-device-scale-factor=1",
                    "--window-size=2172,724", "--virtual-time-budget=2000", f"--screenshot={out}", src.as_uri()],
                   check=True, capture_output=True)
    print(f"wrote {out.name}")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as t:
        for c in CARDS:
            render(c, ASSETS, Path(t))
