#!/usr/bin/env python3
"""Banc HORS LIGNE de `tendance.py` (aucun réseau, aucun R2).

    python3 ensemble-verif/test_tendance.py

Ce qu'il protège, et qu'aucun écran ne montre :
  1. LE ZÉRO N'EST PAS UNE ABSENCE : une cellule muette donne `null`, une
     vraie absence de pluie donne 0.
  2. LE JOUR EST CELUI DE PARIS : 00 UTC = 1 h (hiver) ou 2 h (été) du même
     jour ; 23 UTC l'hiver = le lendemain.
  3. LA PLUIE EST RANGÉE AU MILIEU DE SA TRANCHE : la tranche 18 → 00 UTC
     compte pour la veille.
  4. LE DÉSACCORD : coupures de la tranche du pas, rien sous 6 h, moyenne
     des pas, niveaux 0/1/2 aux bornes.
  5. LA PLUIE EN MEMBRES : maximum des fractions × N, pas une somme.
  6. LE JSON passe `allow_nan=False` (aucun NaN ne s'échappe).
"""
import json
import pathlib
import sys
from datetime import datetime, timezone

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tendance as T  # noqa: E402

ko = 0
def verifie(nom, cond, detail=""):
    global ko
    if cond: print(f"ok  {nom}")
    else:
        ko += 1; print(f"KO  {nom}  {detail}")

SEUILS = {
    "t2m": {"J0-J1": {"de_h": 6, "a_h": 25, "bas": 1.0, "haut": 2.0},
            "J1-J2": {"de_h": 25, "a_h": 49, "bas": 3.0, "haut": 4.0},
            "J2-J3": None},
    "vent10": {"J0-J1": {"de_h": 6, "a_h": 25, "bas": 0.5, "haut": 0.7},
               "J1-J2": {"de_h": 25, "a_h": 49, "bas": 0.5, "haut": 0.7}},
}

# ── 4. Coupures et niveaux ───────────────────────────────────────────
verifie("échéance 0 h : aucune coupure", T.coupures_du_pas(SEUILS["t2m"], 0) is None)
verifie("6 h → J0-J1", T.coupures_du_pas(SEUILS["t2m"], 6) == (1.0, 2.0))
verifie("25 h → J1-J2 (borne basse incluse)", T.coupures_du_pas(SEUILS["t2m"], 25) == (3.0, 4.0))
verifie("tranche non retenue (null) : aucune coupure", T.coupures_du_pas(SEUILS["t2m"], 60) is None)
verifie("sous bas = 0", T.niveau(0.99, 1, 2) == 0)
verifie("= bas = 1 (intermédiaire)", T.niveau(1.0, 1, 2) == 1)
verifie("= haut = 1", T.niveau(2.0, 1, 2) == 1)
verifie("au-dessus de haut = 2", T.niveau(2.01, 1, 2) == 2)
verifie("NaN = None (pas 0)", T.niveau(float("nan"), 1, 2) is None)
verifie("jour sans pas classé = None", T.desaccord_jour(np.array([5.0]), [0], SEUILS["t2m"]) is None)
# pas 18 h (J0-J1 : 1/2) et 30 h (J1-J2 : 3/4) : sd moyen 2,5 vs coupures moyennes 2/3 → 1
verifie("jour à cheval : coupures moyennées", T.desaccord_jour(np.array([1.5, 3.5]), [18, 30], SEUILS["t2m"]) == 1)
verifie("un pas NaN est ignoré", T.desaccord_jour(np.array([np.nan, 0.5]), [6, 12], SEUILS["t2m"]) == 0)

# ── 2. Jour de Paris ─────────────────────────────────────────────────
verifie("00 UTC l'hiver = même jour", T.jour_local(datetime(2026, 12, 7, 0, tzinfo=timezone.utc)) == "2026-12-07")
verifie("23 UTC l'hiver = lendemain", T.jour_local(datetime(2026, 12, 7, 23, tzinfo=timezone.utc)) == "2026-12-08")
verifie("22 UTC l'été = lendemain", T.jour_local(datetime(2026, 7, 7, 22, tzinfo=timezone.utc)) == "2026-07-08")

# ── Objet synthétique : run 07/12 00 z, 0 → 48 h, 3 cellules, 51 membres ──
leads = list(range(0, 49, 6))                     # 9 pas
P, C = len(leads), 3
entete = {"init": "2026-12-07T00:00:00Z", "leads_h": leads, "membres": 51,
          "cellules": [[45.25, 6.75], [45.0, 6.0], [44.5, 5.5]], "attribution": "test"}
z = lambda v: np.full((P, C), v, dtype=np.float16)
tab = {"t2m_moy": z(2.0), "t2m_sd": z(0.5), "t2m_p10": z(0.0), "t2m_p90": z(4.0),
       "vent10_moy": z(5.0), "vent10_sd": z(1.0), "vent10_p10": z(2.5), "vent10_p90": z(10.0), "p_pluie_1mm": z(0.0)}
tab["t2m_moy"][1, 0] = -3.0; tab["t2m_moy"][2, 0] = 7.0                     # 7 h et 13 h le 07
tab["p_ciel_clair"] = z(0.0); tab["p_ciel_clair"][2, 0] = 0.5                # 13 h le 07 : 26 membres (0,5 × 51 = 25,5 → 26)
tab["p_ciel_clair"][1, 0] = 1.0                                              # 7 h : ignoré (pas le plus proche de 13 h)
tab_v1 = {k: v.copy() for k, v in tab.items()}                               # objet v1 : sans pression
for k, v in (("pmsl_moy", 1015.0), ("pmsl_sd", 0.3), ("pmsl_p10", 1013.0), ("pmsl_p90", 1017.0)):
    tab[k] = np.full((P, C), v, dtype=np.float32)
tab["pmsl_moy"][:, 1] = np.nan; tab["pmsl_sd"][:, 1] = np.nan; tab["p_ciel_clair"][:, 1] = np.nan
tab["flux500_u_moy"] = z(10.0); tab["flux500_v_moy"] = z(0.0); tab["flux500_accord"] = z(0.8)   # flux d'OUEST, 36 km/h
tab["t2m_moy"][:, 1] = np.nan; tab["t2m_sd"][:, 1] = np.nan; tab["t2m_p10"][:, 1] = np.nan
tab["t2m_p90"][:, 1] = np.nan; tab["vent10_moy"][:, 1] = np.nan; tab["vent10_sd"][:, 1] = np.nan
tab["vent10_p90"][:, 1] = np.nan; tab["vent10_p10"][:, 1] = np.nan; tab["p_pluie_1mm"][:, 1] = np.nan          # cellule 1 : muette
tab["vent10_p90"][3, 0] = 12.0                                                # 18 h : rafale du jour
tab["p_pluie_1mm"][1, 0] = 0.2; tab["p_pluie_1mm"][2, 0] = 0.4                # 6 h, 12 h le 07
tab["p_pluie_1mm"][4, 0] = 0.9                                                # 24 h = 00 UTC le 08 → tranche 18-00 → le 07
doc = T.document(entete, tab, SEUILS, maintenant=datetime(2026, 12, 7, 12, tzinfo=timezone.utc))
jours = doc["jours"]; c0 = doc["cellules"]["45.25,6.75"]; c1 = doc["cellules"]["45.00,6.00"]
I = {k: i for i, k in enumerate(T.CHAMPS)}
verifie("jours de Paris : 07, 08, 09", jours == ["2026-12-07", "2026-12-08", "2026-12-09"], jours)
verifie("clé de cellule à 2 décimales", "45.00,6.00" in doc["cellules"])

# ── 1. Zéro / absence ────────────────────────────────────────────────
verifie("cellule muette : température null", c1[0][I["t_min"]] is None and c1[0][I["t_max"]] is None)
verifie("cellule muette : pluie null (pas 0)", c1[0][I["pluie_membres_max"]] is None)
verifie("cellule muette : désaccord null", c1[0][I["desaccord_v"]] is None)
verifie("vraie absence de pluie le 08 : 0 (pas null)", c0[1][I["pluie_membres_max"]] == 0, c0[1])

# ── 3 et 5. Pluie ────────────────────────────────────────────────────
verifie("pluie du 07 = max(0,2 ; 0,4 ; 0,9) × 51 = 46", c0[0][I["pluie_membres_max"]] == 46, c0[0])
verifie("le 07 compte 4 tranches de pluie (0 h exclu, 24 h inclus)", c0[0][I["n_pas_pluie"]] == 4, c0[0])
verifie("le 07 compte 4 pas de température (1, 7, 13, 19 h)", c0[0][I["n_pas"]] == 4, c0[0])
verifie("le 09 : un seul pas (48 h = 1 h du matin)", c0[2][I["n_pas"]] == 1, c0[2])

# ── Valeurs ──────────────────────────────────────────────────────────
verifie("vent en km/h : 5 m/s = 18", c0[0][I["v_moy"]] == 18.0, c0[0])
verifie("vent max du jour = plus haut p90 : 12 m/s = 43", c0[0][I["v_max"]] == 43.0, c0[0])
verifie("fourchette vent = moyennes p10/p90 : 9 → 38", (c0[0][I["v_p10"]], c0[0][I["v_p90"]]) == (9.0, 38.0), c0[0])
verifie("T mini / maxi du 07 = −3 / 7", (c0[0][I["t_min"]], c0[0][I["t_max"]]) == (-3.0, 7.0), c0[0])
verifie("aucun désaccord de température publié", not any(k.startswith("desaccord_t") for k in T.CHAMPS))
verifie("désaccord V du 07 : sd 1,0 > haut 0,7 → désaccord (2)", c0[0][I["desaccord_v"]] == 2, c0[0])

# ── 7. Pression et ciel clair (09/12) ───────────────────────────────
verifie("pression du 07 : 1015 hPa, fourchette 1013–1017", (c0[0][I["p_moy"]], c0[0][I["p_p10"]], c0[0][I["p_p90"]]) == (1015.0, 1013.0, 1017.0), c0[0])
verifie("pas de coupures pmsl → désaccord pression null", c0[0][I["desaccord_p"]] is None)
S2 = dict(SEUILS, pmsl={"J0-J1": {"de_h": 6, "a_h": 25, "bas": 0.5, "haut": 1.0}})
d2 = T.document(entete, tab, S2)["cellules"]["45.25,6.75"]
verifie("coupures pmsl : sd 0,3 < 0,5 → accord (0)", d2[0][I["desaccord_p"]] == 0, d2[0])
verifie("ciel clair vers 13 h : 26 membres, pas de 13 h", (c0[0][I["clair_membres"]], c0[0][I["clair_heure"]]) == (26, 13), c0[0])
verifie("le 09 (seul pas à 1 h) : ciel clair null, pas 0", c0[2][I["clair_membres"]] is None)
verifie("cellule muette : pression et ciel clair null", c1[0][I["p_moy"]] is None and c1[0][I["clair_membres"]] is None)
verifie("flux d'ouest à 13 h : 270°, 36 km/h, 41 membres", (c0[0][I["flux_dir"]], c0[0][I["flux_kmh"]], c0[0][I["flux_membres"]]) == (270, 36.0, 41), c0[0])
verifie("le 09 (seul pas à 1 h) : flux null", c0[2][I["flux_dir"]] is None)
v1 = T.document(entete, tab_v1, SEUILS)["cellules"]["45.25,6.75"]
verifie("objet v1 (sans pression) : pression et flux null, le reste intact", v1[0][I["p_moy"]] is None and v1[0][I["flux_dir"]] is None and v1[0][I["t_max"]] == 7.0, v1[0])

# ── 8. Coupures par saison (09/12) ──────────────────────────────────
SAIS = {"saisons": {"chaude": {"mois": [5, 6, 7, 8, 9], "variables": {"vent10": SEUILS["vent10"], "pmsl": {"J0-J1": {"de_h": 6, "a_h": 25, "bas": 0.1, "haut": 0.2}}}},
                    "froide": {"mois": [10, 11, 12, 1, 2, 3, 4], "variables": {"vent10": SEUILS["vent10"], "pmsl": {"J0-J1": {"de_h": 6, "a_h": 25, "bas": 0.5, "haut": 1.0}}}}}}
verifie("décembre → coupures froides", T.seuils_du_mois(SAIS, 12)["pmsl"]["J0-J1"]["bas"] == 0.5)
verifie("juillet → coupures chaudes", T.seuils_du_mois(SAIS, 7)["pmsl"]["J0-J1"]["bas"] == 0.1)
verifie("ancien format à plat accepté", T.seuils_du_mois({"variables": SEUILS}, 12) == SEUILS)
ds = T.document(entete, tab, SAIS)["cellules"]["45.25,6.75"]
verifie("07/12 : sd 0,3 avec coupures froides → accord (0)", ds[0][I["desaccord_p"]] == 0, ds[0])
verifie("même jour avec coupures d'été (0,1/0,2) → désaccord (2)", T.desaccord_jour(np.array([0.3]), [6], T.seuils_du_mois(SAIS, 7)["pmsl"]) == 2)

# ── 9. Fiabilité absolue (09/12) ────────────────────────────────────
F = dict(SAIS, fiabilite_pmsl={"bas": 1.5, "haut": 4.0})
df = T.document(entete, tab, F)["cellules"]["45.25,6.75"]
verifie("écart 0,3 hPa → fiabilité bonne (0)", df[0][I["fiab"]] == 0, df[0])
verifie("écart 5 hPa → faible (2)", T.fiabilite_jour(np.array([5.0, 5.0]), F["fiabilite_pmsl"]) == 2)
verifie("écart 2 hPa → moyenne (1)", T.fiabilite_jour(np.array([2.0]), F["fiabilite_pmsl"]) == 1)
verifie("sans bornes → null", T.fiabilite_jour(np.array([2.0]), None) is None)
verifie("cellule muette → fiabilité null", T.document(entete, tab, F)["cellules"]["45.00,6.00"][0][I["fiab"]] is None)

# ── 6. JSON strict ───────────────────────────────────────────────────
try:
    json.dumps(doc, allow_nan=False); verifie("JSON sans NaN", True)
except ValueError as e:
    verifie("JSON sans NaN", False, str(e))
verifie("aucune probabilité de couvert publiée", "couvert" not in json.dumps(doc["champs"]))
verifie("attribution reprise de l'entête", doc["attribution"] == "test")

print(f"\n{'TOUT VERT' if not ko else f'{ko} ÉCHEC(S)'}")
sys.exit(1 if ko else 0)
