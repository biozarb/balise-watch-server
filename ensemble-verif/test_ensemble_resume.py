#!/usr/bin/env python3
"""Banc HORS LIGNE de `ensemble_resume.py` (aucun réseau, aucun R2).

    python3 ensemble-verif/test_ensemble_resume.py

Ce qu'il protège, et qu'aucun écran ne montre :
  1. LE ZÉRO N'EST PAS UNE ABSENCE : une colonne entièrement NaN reste NaN
     (statistiques ET probabilités), jamais 0 — sinon « 0 % de pluie » se
     lirait là où le modèle n'a rien dit.
  2. LES PROBABILITÉS : un membre NaN sort du dénominateur.
  3. LES UNITÉS : la précipitation de dynamical.org est en mm/s (moyenne
     depuis le pas précédent) ; ×21 600 donne les mm sur 6 h.
  4. LES CLÉS : l'instant est UTC, la clé porte le schéma et le run.
  5. LE RATTRAPAGE : les runs attendus entre deux dates, aux bonnes heures.
  6. L'ALLER-RETOUR : ce qu'on écrit se relit à l'identique (float16).
"""
import pathlib
import sys
import tempfile
from datetime import datetime, timedelta, timezone

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ensemble_resume as E  # noqa: E402

ko = 0
def verifie(nom, cond, detail=""):
    global ko
    if cond: print(f"ok  {nom}")
    else:
        ko += 1; print(f"KO  {nom}  {detail}")

# ── 1-2. NaN, zéros, probabilités ────────────────────────────────────
ch = np.zeros((4, 2, 3), dtype=np.float32)          # 4 membres, 2 pas, 3 cellules
ch[:, :, 0] = [[1], [2], [3], [4]]                  # cellule 0 : 1..4 sur les deux pas
ch[:, :, 1] = np.nan                                # cellule 1 : rien du tout
ch[:, :, 2] = 0.0                                   # cellule 2 : vrais zéros
r = E.resumer(ch)
verifie("moyenne 1..4 = 2,5", np.allclose(r["moy"][:, 0], 2.5))
verifie("médiane 1..4 = 2,5", np.allclose(r["p50"][:, 0], 2.5))
verifie("colonne NaN : moyenne NaN (pas 0)", np.isnan(r["moy"][:, 1]).all())
verifie("colonne NaN : p90 NaN (pas 0)", np.isnan(r["p90"][:, 1]).all())
verifie("vrais zéros : moyenne 0 (pas NaN)", (r["moy"][:, 2] == 0).all())
p = E.part(ch, lambda x: x >= 3)
verifie("part ≥ 3 sur 1..4 = 0,5", np.allclose(p[:, 0], 0.5))
verifie("part sur colonne NaN = NaN (pas 0)", np.isnan(p[:, 1]).all())
verifie("part sur vrais zéros = 0 (pas NaN)", (p[:, 2] == 0).all())
ch2 = ch.copy(); ch2[0, :, 0] = np.nan             # un membre muet : 3 valides (2,3,4)
verifie("un membre NaN sort du dénominateur : 2/3", np.allclose(E.part(ch2, lambda x: x >= 3)[:, 0], 2 / 3))

# ── 3. Unités ────────────────────────────────────────────────────────
M, P, C = 3, 2, 1
base = {v: np.zeros((M, P, C), dtype=np.float32) for v in E.VARIABLES_SOURCE}
base["precipitation_surface"][:] = 2.0 / E.SEC_6H            # 2 mm sur 6 h, en mm/s
base["wind_u_10m"][:] = 3.0; base["wind_v_10m"][:] = 4.0     # 5 m/s
base["total_cloud_cover_atmosphere"][:] = 90.0
res = E.construire_resume(base)
verifie("précipitation : 2 mm/6 h", np.allclose(res["precip6h_moy"].astype(np.float32), 2.0, atol=1e-2))
verifie("vent 3-4-5", np.allclose(res["vent10_moy"].astype(np.float32), 5.0))
verifie("p_pluie_1mm = 1 (2 mm ≥ 1)", (res["p_pluie_1mm"] == 1).all())
verifie("p_couvert = 1 à 90 %", (res["p_couvert"] == 1).all())
verifie("p_ciel_clair = 0 à 90 %", (res["p_ciel_clair"] == 0).all())
verifie("33 tableaux (6 grandeurs × 5 stats + 3 probabilités)", len(res) == 33, len(res))
verifie("tous float16", all(a.dtype == np.float16 for a in res.values()))

# ── 4. Clés ──────────────────────────────────────────────────────────
paris = timezone(timedelta(hours=1))
verifie("clé UTC", E.cle_objet(datetime(2026, 12, 6, 1, 0, tzinfo=paris)) == "ensemble/aifs-ens/v1/20261206/00z.npz",
        E.cle_objet(datetime(2026, 12, 6, 1, 0, tzinfo=paris)))
verifie("clé porte le schéma", "/v1/" in E.cle_objet(datetime(2026, 12, 6, 12, tzinfo=timezone.utc)))

# ── 5. Cellules et rattrapage ────────────────────────────────────────
verifie("cellule : 45,9 / 6,0 → 46,0 / 6,0", E.cellule_de(45.9, 6.0) == (46.0, 6.0))
verifie("cellule : arrondi au plus proche", E.cellule_de(45.87, 6.12) == (45.75, 6.0))
verifie("hors emprise : Nouvelle-Calédonie", not E.dans_emprise(-22.0, 166.0))
verifie("dans l'emprise : Annecy", E.dans_emprise(45.9, 6.1))
sites = [[45.9, 6.0, "a"], [45.88, 6.05, "b"], [-22.0, 166.0, "c"], [42.7, 0.1, "d"]]
verifie("sites → cellules sans doublon ni hors emprise", E.cellules_depuis_sites(sites) == [(42.75, 0.0), (46.0, 6.0)],
        E.cellules_depuis_sites(sites))
a = datetime(2026, 12, 1, tzinfo=timezone.utc); b = datetime(2026, 12, 3, 12, tzinfo=timezone.utc)
att = E.inits_attendus(a, b, (0, 12))
verifie("rattrapage : 00 et 12 z du 1er au 3 (12 z inclus) = 6 runs", len(att) == 6 and att[0] == a and att[-1] == b, len(att))
verifie("rattrapage : trié", att == sorted(att))
verifie("rattrapage : borne haute exclue si après", len(E.inits_attendus(a, b - timedelta(hours=1), (0, 12))) == 5)

# ── 6. Aller-retour et écriture atomique ─────────────────────────────
cel = [(46.0, 6.0), (42.75, 0.0)]
brut = {v: np.random.RandomState(0).rand(5, 3, 2).astype(np.float32) for v in E.VARIABLES_SOURCE}
res = E.construire_resume(brut)
init = datetime(2026, 12, 6, 0, tzinfo=timezone.utc)
octets = E.serialiser(init, [0, 6, 12], cel, res)
ent, tab = E.lire_objet(octets)
verifie("entête : init, 51 membres, attribution", ent["init"] == "2026-12-06T00:00:00Z" and ent["membres"] == 51 and "CC BY 4.0" in ent["attribution"])
verifie("entête : cellules relues", [tuple(x) for x in ent["cellules"]] == cel)
verifie("aller-retour identique", all(np.array_equal(tab[k], res[k], equal_nan=True) for k in res))
with tempfile.TemporaryDirectory() as d:
    s = E.SortieLocale(pathlib.Path(d))
    cle = E.cle_objet(init)
    verifie("absent avant écriture", not s.existe(cle))
    s.ecrire(cle, octets)
    verifie("présent après écriture, sans .tmp", s.existe(cle) and not list(pathlib.Path(d).rglob("*.tmp")))

print("\ntout est ok" if not ko else f"\n{ko} contrôle(s) en échec")
sys.exit(1 if ko else 0)
