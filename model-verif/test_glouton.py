#!/usr/bin/env python3
"""test_glouton.py — banc du lot GLOUTON (09/12/2026). Aucun réseau.

    python3 test_glouton.py
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import biais_fin as BF   # noqa: E402
import glouton as G      # noqa: E402
import melange as MX     # noqa: E402

OK = KO = 0


def check(label, cond, detail=""):
    global OK, KO
    if cond:
        OK += 1
    else:
        KO += 1
        print(f"  ✗ {label} {detail}")


JOUR = datetime(2026, 11, 20, tzinfo=timezone.utc)
T0 = int(JOUR.timestamp())
LEADS = {0: 6, 1: 24, 2: 48}


def ligne(sid, modele, force, cap=180.0, source="pioupiou"):
    return {"station_id": sid, "source": source, "lat": 45.0, "lon": 6.0,
            "model": modele, "fetched_at": "2026-11-20T03:20:00+00:00",
            "t0": T0, "step_s": 3600, "speed": [force] * 72, "dir": [cap] * 72}


def main() -> int:
    rows = [ligne("1", "a", 10.0), ligne("1", "b", 20.0),
            ligne("2", "a", 10.0), ligne("2", "b", 20.0),
            ligne("3", "a", 10.0), ligne("3", "b", 20.0),
            ligne("9", "a", 10.0, source="ffvl"), ligne("9", "b", 20.0, source="ffvl")]
    u1, u2, u3 = "pioupiou:1", "pioupiou:2", "pioupiou:3"
    poids = {(u1, 6): {"a": 0.75, "b": 0.25}, (u1, 24): {"a": 0.5, "b": 0.5},
             (u2, 6): {"a": 0.5, "b": 0.5},
             ("ffvl:9", 6): {"a": 0.5, "b": 0.5}}
    s2 = {(u1, MX.MODEL_MIX, 6): (1.2, 10.0, 12),
          (u1, MX.MODEL_MIX, 24): (0.5, None, 12),
          (u3, MX.MODEL_MIX, 6): (1.2, None, 12),
          ("ffvl:9", MX.MODEL_MIX, 6): (1.2, None, 12)}
    doc = G.produire(rows, JOUR, LEADS, poids, s2, {}, 3600)
    st = doc["stations"]
    print("── ce qui est servi ──")
    check("la balise qui a poids ET pente est servie", u1 in st)
    check("⛔ poids sans pente : PAS servie (jamais le mélange brut)", u2 not in st)
    check("pente sans poids : pas servie", u3 not in st)
    check("autre réseau que Pioupiou : servi aussi (11/12)", "ffvl:9" in st)
    check("le compte des balises vues dit la population", doc["n_balises_vues"] == 4)
    seuls = G.produire(rows, JOUR, LEADS, poids, s2, {}, 3600, sources=("pioupiou",))
    check("le filtre par réseau reste disponible", "ffvl:9" not in seuls["stations"])
    s = st.get(u1) or {"speed": [], "dir": [], "jours": [], "t0": 0}
    check("48 heures : J+0 et J+1, pas J+2 (aucun poids à +48 h)",
          len(s["speed"]) == 48 and s["t0"] == T0, str(len(s["speed"])))
    # J+0 : mélange 0,75×10 + 0,25×20 = 12,5 ; × 1,2 = 15 ; cap 180 + 10
    check("J+0 : poids de +6 h puis pente", s["speed"][:24] == [15.0] * 24, str(s["speed"][:3]))
    check("J+0 : cap corrigé", s["dir"][:24] == [190] * 24, str(s["dir"][:3]))
    # J+1 : mélange uniforme 15 ; × 0,5 = 7,5 ; cap inchangé
    check("J+1 : poids et pente de +24 h, pas ceux de +6 h",
          s["speed"][24:] == [7.5] * 24 and s["dir"][24:] == [180] * 24, str(s["speed"][24:27]))
    check("chaque journée dit son niveau et ses membres",
          [(j["offset"], j["lead_h"], j["niveau"], j["n_membres"], j["n_heures"])
           for j in s["jours"]] == [(0, 6, BF.NIVEAU_BALISE, 2, 24), (1, 24, BF.NIVEAU_BALISE, 2, 24)],
          str(s["jours"]))

    print("── la collecte incomplète ──")
    seul = G.produire([ligne("1", "a", 10.0)], JOUR, LEADS, poids, s2, {}, 3600)
    check("un seul membre : pas de mélange, pas de série", seul["stations"] == {})
    troue = [ligne("1", "a", 10.0), ligne("1", "b", 20.0)]
    troue[1]["speed"] = [None] * 12 + [20.0] * 60
    t = G.produire(troue, JOUR, LEADS, poids, s2, {}, 3600)["stations"][u1]
    check("une heure où un membre manque : poids renormalisés, pas tirée vers zéro",
          t["speed"][0] == 12.0 and t["speed"][12] == 15.0, str((t["speed"][0], t["speed"][12])))

    print("── la rafale ──")
    check("sans pente de rafale : pas de champ gust", "gust" not in s)
    rg = [dict(ligne("1", "a", 10.0), gust=[20.0] * 72), dict(ligne("1", "b", 20.0), gust=[40.0] * 72)]
    praf = {(u1, MX.MODEL_MIX, 6): (0.8, 9), (u1, MX.MODEL_MIX, 24): (0.2, 9)}
    g = G.produire(rg, JOUR, LEADS, poids, s2, {}, 3600, prior_raf=praf)["stations"][u1]
    # J+0 : 0,75×20 + 0,25×40 = 25 ; × 0,8 = 20
    check("J+0 : rafale du mélange × pente", g["gust"][:24] == [20.0] * 24, str(g["gust"][:3]))
    # J+1 : 30 × 0,2 = 6, sous le vent moyen servi (7,5) → 7,5
    check("⛔ jamais sous le vent moyen servi", g["gust"][24:] == [7.5] * 24, str(g["gust"][24:27]))
    check("le compte des rafales voyage", [j["n_rafales"] for j in g["jours"]] == [24, 24])
    un = [dict(ligne("1", "a", 10.0), gust=[20.0] * 72), ligne("1", "b", 20.0)]
    check("un seul membre avec rafale : pas de rafale de mélange",
          "gust" not in G.produire(un, JOUR, LEADS, poids, s2, {}, 3600, prior_raf=praf)["stations"][u1])

    print("── publier ──")

    class Faux:
        LEAD_BY_OFFSET = LEADS
        CACHE_REECRIT = "c"
        snapshot_rows_et_bilan = staticmethod(lambda root, day, st: (rows, {}))
        prior_poids = staticmethod(lambda root, day, naiss=None: poids)
        prior_biais = staticmethod(lambda root, day, naiss=None: s2)
        prior_biais_fin = staticmethod(lambda root, day, naiss=None: {})
        prior_rafale = staticmethod(lambda root, day, naiss=None: {})

    class Stock:
        def __init__(self):
            self.mis = []

        def put(self, cle, corps, cache_control=None):
            self.mis.append((cle, len(corps), cache_control))

    stock = Stock()
    G.publier(Faux, None, stock, JOUR, None, 3600, dry_run=True)
    check("--dry-run : rien d'écrit", stock.mis == [])
    G.publier(Faux, None, stock, JOUR, None, 3600)
    check("une clé, cache court", len(stock.mis) == 1 and stock.mis[0][0] == G.CLE
          and stock.mis[0][2] == "c", str(stock.mis))
    print("── attente de la collecte réduite, report ──")
    from datetime import timedelta
    siestes = []

    class Tardif(Faux):
        fcst_reduit_key = staticmethod(lambda d: "fcstreduit/x")

    class StockR(Stock):
        def __init__(self, la_apres, ancien=None):
            super().__init__(); self.vus = 0; self.la_apres = la_apres; self.ancien = ancien

        def exists(self, cle):
            self.vus += 1
            return self.vus > self.la_apres

        def get(self, cle):
            return json.dumps(self.ancien).encode() if self.ancien else None

    sr = StockR(3)
    G.publier(Tardif, None, sr, JOUR, None, 3600, dormir=siestes.append)
    check("collecte en retard : on attend, puis on publie", len(siestes) == 3 and len(sr.mis) == 1,
          str(siestes))
    check("module sans clé réduite : aucune attente", G.reduit_present(Faux, None, sr, JOUR) is None)
    hier = (JOUR - timedelta(days=1)).strftime("%Y-%m-%d")
    vieux = {"version": 1, "emis": hier, "stations": {
        "mf:1": {"t0": 0, "speed": [1.0], "dir": [0], "jours": []},
        "mf:2": {"t0": 0, "speed": [1.0], "dir": [0], "jours": [], "reporte": 1},
        "pioupiou:1": {"t0": 0, "speed": [99.0], "dir": [0], "jours": []}}}
    siestes.clear()
    sr = StockR(10 ** 9, vieux)
    doc = G.publier(Tardif, None, sr, JOUR, None, 3600, dormir=siestes.append)
    check("collecte absente : attente bornée à 20 min",
          sum(siestes) == G.ATTENTE_REDUIT_S, str(sum(siestes)))
    check("la balise de la veille est reportée, marquée",
          doc["stations"].get("mf:1", {}).get("reporte") == 1)
    check("⛔ jamais deux jours de suite", "mf:2" not in doc["stations"])
    check("une balise recalculée n'est pas remplacée par l'ancienne",
          doc["stations"]["pioupiou:1"]["speed"][0] != 99.0)
    check("publié quand même", len(sr.mis) == 1)
    vieux["emis"] = "2000-01-01"
    doc = G.publier(Tardif, None, StockR(10 ** 9, vieux), JOUR, None, 3600, dormir=lambda s: None)
    check("fichier plus vieux que la veille : rien reporté", "mf:1" not in doc["stations"])
    doc = G.publier(Tardif, None, StockR(0, dict(vieux, emis=hier)), JOUR, None, 3600,
                    dormir=lambda s: None)
    check("collecte présente : aucun report", "mf:1" not in doc["stations"])

    Faux.prior_poids = staticmethod(lambda root, day, naiss=None: {})
    stock2 = Stock()
    G.publier(Faux, None, stock2, JOUR, None, 3600)
    check("⛔ aucune balise servie : le fichier précédent n'est PAS écrasé", stock2.mis == [])
    Faux.snapshot_rows_et_bilan = staticmethod(lambda root, day, st: ([], {}))
    check("pas de collecte : rien, sans exception", G.publier(Faux, None, stock2, JOUR, None, 3600) == {})

    print(f"\n{OK} assertions vertes, {KO} rouges")
    return 1 if KO else 0


if __name__ == "__main__":
    sys.exit(main())
