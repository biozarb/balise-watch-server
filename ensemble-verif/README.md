# ensemble-verif — résumés d'ensemble IA pour le Profil du jour

Conception : projet Claude, `claude/conception-profil-du-jour-06-12.md` (§ Confiance, § Vérification, § J+15).

**Quoi.** Pour chaque run d'AIFS ENS (ECMWF, 51 membres, 0 → 360 h par 6 h), lu chez dynamical.org (accès anonyme, CC BY 4.0), un objet `ensemble/aifs-ens/v1/AAAAMMJJ/HHz.npz` dans le seau `model-verif` : 6 grandeurs (précipitation sur 6 h, nébulosité, vent 10 m, vent 100 m, T 2 m, T 850 hPa) × 5 statistiques (moyenne, écart-type, p10, p50, p90) + 3 probabilités (pluie ≥ 1 mm/6 h, ciel clair ≤ 25 %, couvert ≥ 85 %), sur les 781 cellules 0,25° qui contiennent un site de l'emprise (`data/cellules.json`, figé, régénéré à la main).

**Pourquoi des résumés.** L'archive de dynamical.org remonte au 02/07/2025 : le brut existe déjà chez un tiers. Nous gardons ce qui a servi à noter (renoncement A2 du 13/08 : les scores ne se purgent jamais). ⛔ Aucun membre brut n'est écrit.

**Mesuré le 06/12/2026 (Mac, réseau domestique).** Ouverture du catalogue 7–22 s ; un run : ~82 s en lecture (huit variables en parallèle ; 180 s en séquentiel) ; objet ~2 Mo. Deux runs/jour ⇒ ~1,5 Go/an. ⚠️ Le chiffre du RUNNER GitHub n'est pas mesuré.

## Usage
```
python3 ensemble-verif/test_ensemble_resume.py                       # banc hors ligne
python3 ensemble-verif/ensemble_resume.py --sortie /tmp/ens --derniers 1
python3 ensemble-verif/ensemble_resume.py --sortie /tmp/ens --depuis 2026-11-01 --heures 0,12
python3 ensemble-verif/ensemble_resume.py --r2 --depuis 2026-12-04    # Action
python3 ensemble-verif/ensemble_resume.py --regenerer-cellules ../../web/public/data/decos.json
```
Dépendances : `pip install dynamical-catalog xarray numpy boto3` (Python ≥ 3.10 : le Python 3.9 du Mac ne trouve pas `dynamical-catalog`).

## Pièges
- La précipitation de dynamical.org est une MOYENNE depuis le pas précédent en mm/s : ×21 600 = mm sur 6 h ; NaN à 0 h.
- La latitude de la grille DESCEND (90 → −90).
- Une colonne NaN reste NaN, jamais 0.
- ⚠️ Données « mises à jour annuellement » quand AIFS change de version : la clé porte le schéma, pas la version du modèle ; si ECMWF change de version, ajouter la version à l'en-tête avant de comparer deux années.

## Rattrapage de l'historique (vérification)
L'historique se rejoue : `--depuis 2025-07-02 --heures 0,12` ≈ 1 000 runs × ~82 s ≈ 23 h. À lancer par tranches (`workflow_dispatch`, `depuis`), du plus récent au plus ancien, jusqu'à ce que la vérification ait assez d'échantillons.

## Schéma v2 (09/12/2026)
Demandes de Yann pour la Tendance 15 jours. Les objets s'écrivent désormais sous `ensemble/aifs-ens/v2/` (v1 reste en place, jamais réécrit) :
- **`pmsl_*`** : pression réduite au niveau de la mer, hPa, en **float32** (float16 ne garde que 0,5 hPa vers 1 000 hPa).
- **`flux500_u_moy`, `flux500_v_moy`, `flux500_accord`** : flux général à 500 hPa, vent géostrophique calculé membre par membre depuis le géopotentiel (`geostrophe`), et part des membres à ± 45° de la direction moyenne. La lecture prend une maille de marge autour des cellules pour le gradient.
- Objet complet ≈ 2,6 Mo (contre 2 Mo en v1).
- Banc : `verif_ensemble.py` juge aussi la pression (QNH des METAR, champ `alti`). Le cache METAR porte la liste des champs dans son nom.
- Jeu allégé de vérification : `ensemble/aifs-ens/v2-verif` (191 cellules, 00 z, mai → décembre 2026).
