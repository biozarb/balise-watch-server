202 aérodromes dans 191 cellules archivées
METAR : 586562 relevés, 171 stations
153 runs lus, 1340611 paires
# Vérification AIFS ENS — 2026-05-01 → 2026-09-30 (153 runs, 202 aérodromes)

1340611 paires (prévu, observé) toutes variables confondues.

## Dispersion ↔ erreur (biais retiré par station × tranche)

### t2m

| tranche | n | RMSE (°C) | dispersion (°C) | rapport | terciles | corr. rang | verdict |
|---|---|---|---|---|---|---|---|
| J0-J1 | 89306 | 1.67 | 0.85 | 0.51 | ×1.49 | 0.17 | UTILISABLE |
| J1-J2 | 89275 | 1.73 | 0.95 | 0.55 | ×1.47 | 0.16 | UTILISABLE |
| J2-J3 | 89214 | 1.78 | 1.07 | 0.60 | ×1.39 | 0.14 | non retenue (terciles ×1.39, corrélation 0.14) |
| J3-J5 | 178218 | 1.94 | 1.34 | 0.69 | ×1.40 | 0.15 | non retenue (terciles ×1.40, corrélation 0.15) |
| J5-J10 | 444680 | 2.55 | 2.15 | 0.84 | ×1.65 | 0.22 | UTILISABLE |
| J10-J15 | 443411 | 3.37 | 2.96 | 0.88 | ×1.70 | 0.24 | UTILISABLE |

### vent10

| tranche | n | RMSE (m/s) | dispersion (m/s) | rapport | terciles | corr. rang | verdict |
|---|---|---|---|---|---|---|---|
| J0-J1 | 88877 | 1.34 | 0.63 | 0.47 | ×1.36 | 0.15 | non retenue (terciles ×1.36, corrélation 0.15) |
| J1-J2 | 88850 | 1.36 | 0.69 | 0.50 | ×1.40 | 0.15 | UTILISABLE |
| J2-J3 | 88793 | 1.38 | 0.74 | 0.54 | ×1.42 | 0.16 | UTILISABLE |
| J3-J5 | 177392 | 1.43 | 0.85 | 0.59 | ×1.44 | 0.17 | UTILISABLE |
| J5-J10 | 442788 | 1.56 | 1.09 | 0.70 | ×1.52 | 0.19 | UTILISABLE |
| J10-J15 | 441688 | 1.64 | 1.24 | 0.75 | ×1.50 | 0.20 | UTILISABLE |

### pmsl

| tranche | n | RMSE (hPa) | dispersion (hPa) | rapport | terciles | corr. rang | verdict |
|---|---|---|---|---|---|---|---|
| J0-J1 | 89298 | 0.79 | 0.39 | 0.50 | ×1.43 | 0.17 | UTILISABLE |
| J1-J2 | 89267 | 0.87 | 0.56 | 0.64 | ×1.41 | 0.16 | UTILISABLE |
| J2-J3 | 89206 | 0.99 | 0.78 | 0.79 | ×1.42 | 0.16 | UTILISABLE |
| J3-J5 | 178210 | 1.35 | 1.27 | 0.94 | ×1.84 | 0.28 | UTILISABLE |
| J5-J10 | 444718 | 2.70 | 2.66 | 0.99 | ×2.30 | 0.36 | UTILISABLE |
| J10-J15 | 443491 | 4.00 | 3.88 | 0.97 | ×1.64 | 0.24 | UTILISABLE |

## Nébulosité — probabilité « couvert »

| tranche | n | fréq. observée | Brier | Brier clim. | skill |
|---|---|---|---|---|---|
| J0-J1 | 31028 | 0.15 | 0.216 | 0.128 | -0.70 |
| J1-J2 | 31212 | 0.15 | 0.205 | 0.129 | -0.59 |
| J2-J3 | 31295 | 0.15 | 0.196 | 0.130 | -0.51 |
| J3-J5 | 62264 | 0.15 | 0.180 | 0.128 | -0.40 |
| J5-J10 | 154149 | 0.15 | 0.156 | 0.128 | -0.23 |
| J10-J15 | 154085 | 0.16 | 0.152 | 0.133 | -0.14 |

## Nébulosité — probabilité « clair »

| tranche | n | fréq. observée | Brier | Brier clim. | skill |
|---|---|---|---|---|---|
| J0-J1 | 31028 | 0.43 | 0.219 | 0.245 | +0.11 |
| J1-J2 | 31212 | 0.43 | 0.216 | 0.244 | +0.12 |
| J2-J3 | 31295 | 0.42 | 0.215 | 0.244 | +0.12 |
| J3-J5 | 62264 | 0.43 | 0.216 | 0.245 | +0.12 |
| J5-J10 | 154149 | 0.43 | 0.226 | 0.246 | +0.08 |
| J10-J15 | 154085 | 0.43 | 0.242 | 0.245 | +0.01 |

_Précipitation : non vérifiable (aucune vérité terrain). « clair » : réserve des METAR automatiques (cirrus invisibles)._
