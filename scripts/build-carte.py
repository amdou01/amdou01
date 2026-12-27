#!/usr/bin/env python3
"""Génère la page autonome (un seul fichier, hors ligne) de la carte des entreprises.

Usage : python3 scripts/build-carte.py <fichier-de-sortie.html>
"""
import json
import pathlib
import sys

SRC = pathlib.Path(__file__).resolve().parent.parent / 'carte-entreprises'
CSV = ('artp', 'formes', 'kpi', 'parts_mobile', 'regions', 'secteurs')


def main(out):
    lire = lambda nom: (SRC / nom).read_text(encoding='utf-8')
    donnees = {nom: lire(f'donnees/{nom}.csv') for nom in CSV}
    donnees['fond_carte'] = json.loads(lire('donnees/fond_carte_senegal.json'))
    js = json.dumps(donnees, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    page = (
        '<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>Carte des entreprises du Sénégal</title>\n'
        f'<style>\n{lire("theme.css")}</style>\n'
        f'<script>\n{lire("vendor/d3.min.js")}\n</script>\n'
        f'<script>window.DONNEES = {js};</script>\n<script>\n{lire("moteur.js")}</script>\n'
        f'</head>\n<body>\n<div id="dash-root">\n{lire("page.html")}\n</div>\n</body>\n</html>\n'
    )
    pathlib.Path(out).write_text(page, encoding='utf-8')
    print(f'{out} ({len(page)} caractères)')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
