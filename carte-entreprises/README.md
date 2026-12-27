# Carte des entreprises du Sénégal

Copie du tableau de bord Claude « Carte des entreprises du Sénégal »
(https://claude.ai/code/artifact/23a61f95-9ef0-4370-bbff-f1509f5a8780), indépendante de Kalpe Budget.

- `page.html` : page de l'artefact, limitée aux statistiques publiques (sections internes retirées)
- `donnees/` : données de l'artefact, à l'identique (ANSD, ARTP, DER/FJ, ADEPME, fond de carte)
- `moteur.js`, `theme.css` : remplacent le moteur « Dashboard » de Claude hors de claude.ai
- `vendor/d3.min.js` : D3 7.9.0 (licence ISC)

Générer la page autonome : `python3 scripts/build-carte.py carte.html`, puis ouvrir `carte.html`.

La copie n'est pas synchronisée : une modification ici ne change pas l'artefact, et inversement.
