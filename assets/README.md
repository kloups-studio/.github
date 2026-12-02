# Visuels Kloups Studio

Direction G.3 — Empreinte numérique.

- `banner.png` : bannière du profil, 2560 × 1120 px.
- `avatar.png` : symbole K simplifié, 512 × 512 px.
- `generate_assets.py` : source de génération (Python + Pillow).

Palette : encre #0E1014, ivoire #F7F4EB, cobalt #3155E7.
La bannière utilise les véritables fontes Satoshi Black, Medium et Regular de Fontshare (licence ITF Free Font License acceptée). Les fontes ne sont pas redistribuées ici.

Pour régénérer : `python generate_assets.py chemin/vers/Satoshi_Complete.zip`. Les exports sont produits dans un sous-dossier `assets`.

Le K est une première construction géométrique pour GitHub, à valider lors de la finalisation du logotype.

## Vitrine du profil (v2)

Le README de l'organisation (`profile/README.md`) utilise des visuels générés par les scripts de `tools/` :

- `python tools/build_assets.py` : `hero.svg`, boutons `btn-*.svg`, `stack.svg`, `method.svg` (couleurs communes dans `tools/da.py`).
- `python tools/cards.py` : cartes projets `card-*.png` (2172 × 724), rendues avec Chrome sans interface.

Les SVG embarquent un sous-ensemble de Plus Jakarta Sans (`tools/fonts/`, licence SIL OFL). Les icônes de `tools/icons/` viennent de Skill Icons (MIT).
