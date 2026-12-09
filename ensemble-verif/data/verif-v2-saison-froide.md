202 aérodromes dans 191 cellules archivées
METAR : 235739 relevés, 162 stations
69 runs lus, 532730 paires
# Vérification AIFS ENS — 2026-10-01 → 2026-12-08 (69 runs, 202 aérodromes)

532730 paires (prévu, observé) toutes variables confondues.

## Dispersion ↔ erreur (biais retiré par station × tranche)

### t2m

| tranche | n | RMSE (°C) | dispersion (°C) | rapport | terciles | corr. rang | verdict |
|---|---|---|---|---|---|---|---|
| J0-J1 | 39334 | 1.63 | 0.85 | 0.52 | ×1.53 | 0.19 | UTILISABLE |
| J1-J2 | 38776 | 1.72 | 1.00 | 0.58 | ×1.52 | 0.18 | UTILISABLE |
| J2-J3 | 38223 | 1.80 | 1.13 | 0.63 | ×1.51 | 0.18 | UTILISABLE |
| J3-J5 | 74811 | 1.93 | 1.42 | 0.74 | ×1.47 | 0.16 | UTILISABLE |
| J5-J10 | 176951 | 2.64 | 2.23 | 0.84 | ×1.67 | 0.23 | UTILISABLE |
| J10-J15 | 162657 | 3.40 | 2.99 | 0.88 | ×1.61 | 0.21 | UTILISABLE |

### vent10

| tranche | n | RMSE (m/s) | dispersion (m/s) | rapport | terciles | corr. rang | verdict |
|---|---|---|---|---|---|---|---|
| J0-J1 | 39401 | 1.38 | 0.62 | 0.45 | ×1.62 | 0.22 | UTILISABLE |
| J1-J2 | 38844 | 1.41 | 0.69 | 0.49 | ×1.66 | 0.23 | UTILISABLE |
| J2-J3 | 38291 | 1.45 | 0.78 | 0.54 | ×1.72 | 0.24 | UTILISABLE |
| J3-J5 | 74947 | 1.52 | 0.94 | 0.62 | ×1.83 | 0.26 | UTILISABLE |
| J5-J10 | 177262 | 1.84 | 1.23 | 0.67 | ×1.90 | 0.28 | UTILISABLE |
| J10-J15 | 162919 | 2.03 | 1.43 | 0.70 | ×1.81 | 0.26 | UTILISABLE |

### pmsl

| tranche | n | RMSE (hPa) | dispersion (hPa) | rapport | terciles | corr. rang | verdict |
|---|---|---|---|---|---|---|---|
| J0-J1 | 39380 | 0.87 | 0.43 | 0.50 | ×1.39 | 0.15 | non retenue (terciles ×1.39, corrélation 0.15) |
| J1-J2 | 38822 | 0.93 | 0.70 | 0.75 | ×1.37 | 0.14 | non retenue (terciles ×1.37, corrélation 0.14) |
| J2-J3 | 38269 | 1.08 | 1.08 | 1.00 | ×1.54 | 0.20 | UTILISABLE |
| J3-J5 | 74903 | 1.61 | 1.93 | 1.20 | ×1.92 | 0.29 | UTILISABLE |
| J5-J10 | 177174 | 4.29 | 4.36 | 1.02 | ×2.75 | 0.42 | UTILISABLE |
| J10-J15 | 162880 | 7.67 | 6.96 | 0.91 | ×2.32 | 0.36 | UTILISABLE |

## Nébulosité — probabilité « couvert »

| tranche | n | fréq. observée | Brier | Brier clim. | skill |
|---|---|---|---|---|---|
| J0-J1 | 24580 | 0.39 | 0.307 | 0.239 | -0.29 |
| J1-J2 | 24227 | 0.39 | 0.296 | 0.239 | -0.24 |
| J2-J3 | 23972 | 0.39 | 0.281 | 0.239 | -0.18 |
| J3-J5 | 47324 | 0.40 | 0.271 | 0.239 | -0.13 |
| J5-J10 | 112887 | 0.41 | 0.250 | 0.241 | -0.04 |
| J10-J15 | 104139 | 0.41 | 0.241 | 0.242 | +0.01 |

## Nébulosité — probabilité « clair »

| tranche | n | fréq. observée | Brier | Brier clim. | skill |
|---|---|---|---|---|---|
| J0-J1 | 24580 | 0.22 | 0.148 | 0.169 | +0.13 |
| J1-J2 | 24227 | 0.22 | 0.146 | 0.169 | +0.14 |
| J2-J3 | 23972 | 0.22 | 0.144 | 0.169 | +0.15 |
| J3-J5 | 47324 | 0.21 | 0.142 | 0.167 | +0.15 |
| J5-J10 | 112887 | 0.21 | 0.153 | 0.165 | +0.08 |
| J10-J15 | 104139 | 0.21 | 0.163 | 0.165 | +0.01 |

_Précipitation : non vérifiable (aucune vérité terrain). « clair » : réserve des METAR automatiques (cirrus invisibles)._
