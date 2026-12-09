#!/usr/bin/env python3
# ══════════════════════════════════════════════════════════════════════
#  ensemble-verif/verif_ensemble.py — LE BANC DE VÉRIFICATION  (P3, 06/12/2026)
#
#  Conception : projet Claude, `claude/conception-profil-du-jour-06-12.md`
#  (§ Vérification). Décision Yann : « on vérifie carrément ».
#
#  LA QUESTION. La dispersion des 51 membres d'AIFS ENS est-elle un signal
#  de confiance UTILISABLE ici ? Autrement dit : quand les membres sont
#  d'accord, la prévision se trompe-t-elle vraiment moins ? Et quand le
#  modèle dit « 80 % de chances de ciel couvert », est-ce couvert 80 % du
#  temps ?
#
#  CE QUE LE BANC PEUT VÉRIFIER, ET CE QU'IL NE PEUT PAS.
#   ✔ Température à 2 m, vent à 10 m : METAR des aérodromes (Iowa State,
#     rétroactif), appariés à la cellule 0,25° qui les contient.
#   ✔ Nébulosité : codes `skyc1..3` des METAR (« couvert » = OVC/VV ;
#     « clair » = CLR/SKC/FEW). ⚠️ Un METAR AUTOMATIQUE ne voit que sous
#     ~12 000 ft : « clair » y est trop optimiste (cirrus invisibles). Le
#     test « couvert » est le plus sûr ; « clair » est donné AVEC cette
#     réserve.
#   ✘ PRÉCIPITATION : aucune vérité terrain (le `p01i` du METAR européen
#     vaut 0 partout, README model-verif). La probabilité de pluie n'est
#     PAS vérifiée ici, et ne peut pas être présentée comme calibrée.
#
#  ⚠️ LIMITES DE REPRÉSENTATIVITÉ, DITES AVANT LES CHIFFRES :
#   · un aérodrome est en plaine ou en fond de vallée ; la cellule 0,25°
#     (~20 km) moyenne le relief. Le BIAIS est donc grand et sans intérêt
#     ici : on le retire station par station (par tranche d'échéance) et
#     l'on ne juge que ce qui reste — la dispersion et l'erreur.
#   · les valides tombent à 00/06/12/18 UTC (runs archivés à 00 et 12 z,
#     pas de 6 h) : pas de cycle diurne fin.
#   · le vent 10 m d'un modèle à 25 km n'est pas le vent d'un déco.
#
#  LES MESURES, par tranche d'échéance :
#   · RMSE de la moyenne d'ensemble (biais retiré), dispersion moyenne,
#     RAPPORT dispersion/RMSE (≈ 1 = dispersion honnête ; < 1 = modèle
#     trop sûr de lui ; > 1 = trop prudent) ;
#   · corrélation de rang dispersion ↔ |erreur| et test des TERCILES :
#     l'erreur médiane quand le modèle est « sûr » (tercile bas de
#     dispersion) contre quand il hésite (tercile haut). C'est CE test qui
#     décide si la dispersion peut servir de confiance : ratio > 1,2 et
#     corrélation > 0,15, sur au moins 200 paires par tranche.
#   · nébulosité : table de fiabilité (probabilité annoncée ↔ fréquence
#     observée) et score de Brier contre la climatologie.
#
#      python3 verif_ensemble.py --r2 --depuis 2026-09-01 --jusqu-a 2026-11-30
#      python3 verif_ensemble.py --local /tmp/ens --depuis 2026-12-04
# ══════════════════════════════════════════════════════════════════════

from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

import numpy as np

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import ensemble_resume as E  # noqa: E402

RESEAUX = ["FR__ASOS", "CH__ASOS", "BE__ASOS", "LU__ASOS", "DE__ASOS",
           "IT__ASOS", "ES__ASOS", "AD__ASOS", "GB__ASOS", "NL__ASOS"]
GEOJSON = "https://mesonet.agron.iastate.edu/geojson/network/{net}.geojson"
ASOS = "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py"
CHAMPS = ["tmpf", "sknt", "skyc1", "skyc2", "skyc3", "alti"]
#: Altimètre METAR (pouces de mercure) → QNH en hPa. ⚠️ Le QNH n'est pas
#: tout à fait la pression réduite du modèle (réduction en atmosphère
#: standard, pas à la température du jour) : l'écart est surtout un BIAIS
#: par station, retiré comme les autres ; le reste ajoute du bruit, donc
#: il DURCIT le test, il ne l'arrange pas.
INHG_HPA = 33.8639
#: Les variables jugées par le banc : (nom, colonne moyenne, colonne sd, colonne observée, unité).
VARS_DISP = (("t2m", "t_moy", "t_sd", "t_obs", "°C"), ("vent10", "v_moy", "v_sd", "v_obs", "m/s"),
             ("pmsl", "p_moy", "p_sd", "p_obs", "hPa"))
CACHE = pathlib.Path("/tmp/ens-verif-cache")

#: Tranches d'échéance (heures) : [min, max[ — « jour 0 » = 6 à 24 h, etc.
TRANCHES = [(6, 25, "J0-J1"), (25, 49, "J1-J2"), (49, 73, "J2-J3"), (73, 121, "J3-J5"),
            (121, 241, "J5-J10"), (241, 361, "J10-J15")]
N_MIN_PAIRES = 200
RATIO_TERCILES_MIN = 1.2
CORR_MIN = 0.15

# ──────────────────────────────────────────────────────────────────────
#  Fonctions PURES
# ──────────────────────────────────────────────────────────────────────

RANG_CIEL = {"CLR": 0, "SKC": 0, "NSC": 0, "NCD": 0, "FEW": 1, "SCT": 2, "BKN": 3, "OVC": 4, "VV": 4}


def classes_ciel(codes) -> tuple[float, float]:
    """(couvert, clair) à 0/1 depuis les couches `skyc1..3` d'un METAR ;
    (NaN, NaN) si AUCUNE couche n'est lisible. Le ciel total est la couche
    la plus couvrante. ⛔ Un champ vide n'est pas « clair » : tous vides →
    NaN, jamais 0."""
    rangs = [RANG_CIEL[c.strip().upper()] for c in codes if c and c.strip().upper() in RANG_CIEL]
    if not rangs:
        return (np.nan, np.nan)
    m = max(rangs)
    return (1.0 if m >= 4 else 0.0, 1.0 if m <= 1 else 0.0)


def rangs(x: np.ndarray) -> np.ndarray:
    """Rangs moyens (égalités partagées), pour une corrélation de Spearman."""
    o = np.argsort(x, kind="mergesort")
    r = np.empty(len(x), dtype=np.float64)
    r[o] = np.arange(len(x), dtype=np.float64)
    vals, inv, cnt = np.unique(x, return_inverse=True, return_counts=True)
    somme = np.bincount(inv, weights=r)
    return (somme / cnt)[inv]


def spearman(a: np.ndarray, b: np.ndarray) -> float:
    if len(a) < 3: return float("nan")
    ra, rb = rangs(a), rangs(b)
    if ra.std() == 0 or rb.std() == 0: return float("nan")
    return float(np.corrcoef(ra, rb)[0, 1])


def retirer_biais(erreur: np.ndarray, groupe: np.ndarray) -> np.ndarray:
    """Retire de chaque erreur la MOYENNE de son groupe (station × tranche).
    ⚠️ Biais estimé sur l'ÉCHANTILLON ENTIER : c'est une mesure de
    dispersion et de fiabilité, pas une démonstration de prévisibilité hors
    échantillon. Un groupe d'un seul point n'a pas de biais estimable : il
    garde son erreur brute (donc il durcit le test, il ne l'arrange pas)."""
    out = erreur.astype(np.float64).copy()
    for g in np.unique(groupe):
        m = groupe == g
        if m.sum() >= 2:
            out[m] = erreur[m] - np.nanmean(erreur[m])
    return out


def mesures_dispersion(moy: np.ndarray, sd: np.ndarray, obs: np.ndarray, groupe: np.ndarray) -> dict:
    """RMSE (biais retiré), dispersion moyenne, rapport, corrélation de rang
    dispersion↔|erreur|, test des terciles. Entrées alignées, sans NaN."""
    n = len(moy)
    if n == 0: return {"n": 0}
    e = retirer_biais(obs - moy, groupe)
    rmse = float(np.sqrt(np.mean(e ** 2)))
    disp = float(np.mean(sd))
    out = {"n": int(n), "rmse": rmse, "dispersion": disp,
           "rapport": float(disp / rmse) if rmse > 0 else float("nan"),
           "spearman": spearman(sd, np.abs(e))}
    if n >= 9:
        q1, q2 = np.quantile(sd, [1 / 3, 2 / 3])
        bas, haut = np.abs(e)[sd <= q1], np.abs(e)[sd >= q2]
        if len(bas) and len(haut) and np.median(bas) > 0:
            out["err_med_bas"] = float(np.median(bas)); out["err_med_haut"] = float(np.median(haut))
            out["ratio_terciles"] = float(np.median(haut) / np.median(bas))
    return out


def verdict_dispersion(m: dict) -> str:
    """« utilisable » seulement si l'échantillon est suffisant ET les deux
    critères sont franchis. Sinon on dit POURQUOI, jamais « inconnu »."""
    if m.get("n", 0) < N_MIN_PAIRES: return f"échantillon insuffisant (n={m.get('n', 0)} < {N_MIN_PAIRES})"
    r, c = m.get("ratio_terciles", float("nan")), m.get("spearman", float("nan"))
    if np.isnan(r) or np.isnan(c): return "non mesurable"
    if r >= RATIO_TERCILES_MIN and c >= CORR_MIN: return "UTILISABLE"
    return f"non retenue (terciles ×{r:.2f}, corrélation {c:.2f})"


BORNES_FIABILITE = [0.0, 0.1, 0.3, 0.5, 0.7, 0.9, 1.0001]


def fiabilite(p: np.ndarray, obs: np.ndarray) -> dict:
    """Table de fiabilité d'une probabilité annoncée + Brier contre la
    climatologie. `obs` à 0/1. Skill = 1 − Brier/Brier_clim (> 0 : la
    prévision bat « il fait toujours la fréquence moyenne »)."""
    n = len(p)
    if n == 0: return {"n": 0}
    clim = float(np.mean(obs))
    brier = float(np.mean((p - obs) ** 2))
    b_clim = float(np.mean((clim - obs) ** 2))
    lignes = []
    for lo, hi in zip(BORNES_FIABILITE[:-1], BORNES_FIABILITE[1:]):
        m = (p >= lo) & (p < hi)
        if m.sum():
            lignes.append({"de": lo, "a": min(hi, 1.0), "n": int(m.sum()),
                           "annoncee": float(p[m].mean()), "observee": float(obs[m].mean())})
    return {"n": int(n), "frequence": clim, "brier": brier, "brier_clim": b_clim,
            "skill": float(1 - brier / b_clim) if b_clim > 0 else float("nan"), "bins": lignes}


def seuils_desaccord(rows: list, rap: dict, periode: str) -> dict:
    """Coupures de terciles de la dispersion (sd des membres), par variable et
    par tranche d'échéance : sous `bas` = membres d'accord, au-dessus de `haut`
    = membres en désaccord. Une tranche qui n'a PAS passé le critère de retenue
    reçoit null : on ne publie pas de coupure pour un signal non démontré. Le
    texte affiché ne dit jamais « confiance » ni pourcentage : c'est un
    désaccord RELATIF (le modèle est trop sûr de lui : rapport dispersion/erreur < 1)."""
    out = {"periode": periode,
           "critere": {"n_min": N_MIN_PAIRES, "terciles_min": RATIO_TERCILES_MIN, "corr_min": CORR_MIN},
           "variables": {}}
    for var, cm, cs, co, _u in VARS_DISP:
        out["variables"][var] = {}
        for lo, hi, nom in TRANCHES:
            m = rap["dispersion"][var].get(nom, {})
            if m.get("verdict") != "UTILISABLE":
                out["variables"][var][nom] = None
                continue
            sd = np.array([x[cs] for x in rows if x["tr"] == nom and np.isfinite(x[cs]) and np.isfinite(x[cm]) and np.isfinite(x[co])])
            q1, q2 = np.quantile(sd, [1 / 3, 2 / 3])
            out["variables"][var][nom] = {"de_h": lo, "a_h": hi, "bas": round(float(q1), 3), "haut": round(float(q2), 3),
                                          "n": int(len(sd)), "ratio_terciles": round(m["ratio_terciles"], 2),
                                          "spearman": round(m["spearman"], 2)}
    return out


def tranche_de(lead_h: int) -> str | None:
    for lo, hi, nom in TRANCHES:
        if lo <= lead_h < hi: return nom
    return None

# ──────────────────────────────────────────────────────────────────────
#  METAR (Iowa State)
# ──────────────────────────────────────────────────────────────────────

def _get(url: str, essais: int = 4) -> str:
    err = None
    for i in range(essais):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "balise-watch-verif/1.0"}), timeout=120) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            err = e; time.sleep(5 * (i + 1))
    raise RuntimeError(f"échec {url[:90]}… : {err}")


def stations_metar(cellules: set) -> list[dict]:
    """Les aérodromes dont la cellule 0,25° est dans l'archive."""
    out = {}
    for net in RESEAUX:
        try:
            payload = json.loads(_get(GEOJSON.format(net=net)))
        except Exception as e:  # noqa: BLE001
            print(f"⚠️ réseau {net} : {e}", file=sys.stderr); continue
        for s in payload.get("features") or []:
            c = (s.get("geometry") or {}).get("coordinates") or []
            if len(c) < 2: continue
            lon, lat = float(c[0]), float(c[1])
            if E.cellule_de(lat, lon) in cellules:
                out[s["id"]] = {"id": s["id"], "lat": lat, "lon": lon, "cell": E.cellule_de(lat, lon),
                                "elev": (s.get("properties") or {}).get("elevation")}
    return sorted(out.values(), key=lambda s: s["id"])


def metar_periode(stations: list[dict], d0: datetime, d1: datetime) -> dict:
    """{station: {ts[], t2m[], vent_ms[], couvert[], clair[]}} sur [d0, d1[,
    par tranches de 7 jours, cachées sur disque."""
    CACHE.mkdir(parents=True, exist_ok=True)
    par: dict[str, dict] = {s["id"]: {"ts": [], "t2m": [], "vent_ms": [], "couvert": [], "clair": [], "qnh": []} for s in stations}
    ids = [s["id"] for s in stations]
    j = d0
    while j < d1:
        fin = min(j + timedelta(days=7), d1)
        # Les champs demandés sont dans le nom : un cache sans `alti` (avant le
        # 09/12) n'est jamais relu par le banc qui en a besoin.
        f = CACHE / f"metar_{j:%Y%m%d}_{fin:%Y%m%d}_{len(ids)}_{'-'.join(CHAMPS)}.csv"
        if not f.exists():
            q = [("year1", j.year), ("month1", j.month), ("day1", j.day), ("year2", fin.year), ("month2", fin.month), ("day2", fin.day),
                 ("tz", "UTC"), ("format", "onlycomma"), ("latlon", "no"), ("missing", "empty"), ("trace", "0.0001"), ("report_type", "3")]
            q += [("data", c) for c in CHAMPS] + [("station", s) for s in ids]
            f.write_text(_get(f"{ASOS}?{urllib.parse.urlencode(q)}"), encoding="utf-8")
            time.sleep(2)
        lignes = f.read_text(encoding="utf-8").splitlines()
        if lignes:
            h = lignes[0].split(",")
            try:
                col = {c: h.index(c) for c in ("station", "valid", *CHAMPS)}
            except ValueError:
                print(f"⚠️ en-tête METAR inattendu : {lignes[0][:100]}", file=sys.stderr); lignes = []
            for l in lignes[1:]:
                p = l.split(",")
                if len(p) != len(h) or p[col["station"]] not in par: continue
                try: ts = datetime.strptime(p[col["valid"]], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc).timestamp()
                except ValueError: continue
                def fl(v):
                    try: return float(v)
                    except (TypeError, ValueError): return np.nan
                tf, kt = fl(p[col["tmpf"]]), fl(p[col["sknt"]])
                cv, cl = classes_ciel([p[col["skyc1"]], p[col["skyc2"]], p[col["skyc3"]]])
                d = par[p[col["station"]]]
                d["ts"].append(ts); d["t2m"].append((tf - 32) * 5 / 9 if not np.isnan(tf) else np.nan)
                d["vent_ms"].append(kt * 0.514444 if not np.isnan(kt) else np.nan)
                d["couvert"].append(cv); d["clair"].append(cl)
                al = fl(p[col["alti"]])
                d["qnh"].append(al * INHG_HPA if not np.isnan(al) else np.nan)
        j = fin
    out = {}
    for sid, d in par.items():
        if d["ts"]:
            o = np.argsort(d["ts"])
            out[sid] = {k: np.asarray(v, dtype=np.float64)[o] for k, v in d.items()}
    return out


def obs_proche(d: dict, ts: float, tol_s: float = 1800.0):
    """L'indice du relevé le plus proche de `ts` à ± `tol_s`, sinon None."""
    t = d["ts"]; i = int(np.searchsorted(t, ts))
    cand = [k for k in (i - 1, i) if 0 <= k < len(t)]
    if not cand: return None
    k = min(cand, key=lambda k: abs(t[k] - ts))
    return k if abs(t[k] - ts) <= tol_s else None

# ──────────────────────────────────────────────────────────────────────
#  Appariement et rapport
# ──────────────────────────────────────────────────────────────────────

def apparier(entete: dict, tab: dict, stations_par_cellule: dict, metar: dict) -> list[dict]:
    init = datetime.strptime(entete["init"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    cel = {tuple(c): i for i, c in enumerate(entete["cellules"])}
    rows = []
    for k, lead in enumerate(entete["leads_h"]):
        tr = tranche_de(lead)
        if tr is None: continue
        ts = (init + timedelta(hours=lead)).timestamp()
        for c, sids in stations_par_cellule.items():
            i = cel.get(c)
            if i is None: continue
            for sid in sids:
                d = metar.get(sid)
                if d is None: continue
                j = obs_proche(d, ts)
                if j is None: continue
                rows.append({"tr": tr, "sid": sid, "lead": lead,
                             "t_moy": float(tab["t2m_moy"][k, i]), "t_sd": float(tab["t2m_sd"][k, i]), "t_obs": d["t2m"][j],
                             "v_moy": float(tab["vent10_moy"][k, i]), "v_sd": float(tab["vent10_sd"][k, i]), "v_obs": d["vent_ms"][j],
                             "p_couvert": float(tab["p_couvert"][k, i]), "p_clair": float(tab["p_ciel_clair"][k, i]),
                             "p_moy": float(tab["pmsl_moy"][k, i]) if "pmsl_moy" in tab else np.nan,
                             "p_sd": float(tab["pmsl_sd"][k, i]) if "pmsl_sd" in tab else np.nan,
                             "p_obs": d["qnh"][j],
                             "o_couvert": d["couvert"][j], "o_clair": d["clair"][j]})
    return rows


def rapport(rows: list[dict]) -> dict:
    out = {"n_paires": len(rows), "dispersion": {}, "fiabilite": {}}
    for var, cm, cs, co, _u in VARS_DISP:
        out["dispersion"][var] = {}
        for _, _, nom in TRANCHES:
            r = [x for x in rows if x["tr"] == nom and np.isfinite(x[cm]) and np.isfinite(x[cs]) and np.isfinite(x[co])]
            if not r:
                out["dispersion"][var][nom] = {"n": 0, "verdict": "échantillon insuffisant (n=0)"}; continue
            m = mesures_dispersion(np.array([x[cm] for x in r]), np.array([x[cs] for x in r]),
                                   np.array([x[co] for x in r]), np.array([f"{x['sid']}|{nom}" for x in r]))
            m["verdict"] = verdict_dispersion(m)
            out["dispersion"][var][nom] = m
    for nom_p, cp, co in (("couvert", "p_couvert", "o_couvert"), ("clair", "p_clair", "o_clair")):
        out["fiabilite"][nom_p] = {}
        for _, _, nom in TRANCHES:
            r = [x for x in rows if x["tr"] == nom and np.isfinite(x[cp]) and np.isfinite(x[co])]
            out["fiabilite"][nom_p][nom] = fiabilite(np.array([x[cp] for x in r]), np.array([x[co] for x in r]))
    return out


def texte(rap: dict, periode: str) -> str:
    L = [f"# Vérification AIFS ENS — {periode}", "", f"{rap['n_paires']} paires (prévu, observé) toutes variables confondues.", "",
         "## Dispersion ↔ erreur (biais retiré par station × tranche)", ""]
    for var, _cm, _cs, _co, u in VARS_DISP:
        L += [f"### {var}", "", f"| tranche | n | RMSE ({u}) | dispersion ({u}) | rapport | terciles | corr. rang | verdict |", "|---|---|---|---|---|---|---|---|"]
        for _, _, nom in TRANCHES:
            m = rap["dispersion"][var][nom]
            if m.get("n", 0) == 0: L.append(f"| {nom} | 0 | | | | | | {m['verdict']} |"); continue
            L.append(f"| {nom} | {m['n']} | {m['rmse']:.2f} | {m['dispersion']:.2f} | {m['rapport']:.2f} | ×{m.get('ratio_terciles', float('nan')):.2f} | {m['spearman']:.2f} | {m['verdict']} |")
        L.append("")
    for nom_p in ("couvert", "clair"):
        L += [f"## Nébulosité — probabilité « {nom_p} »", "", "| tranche | n | fréq. observée | Brier | Brier clim. | skill |", "|---|---|---|---|---|---|"]
        for _, _, nom in TRANCHES:
            f = rap["fiabilite"][nom_p][nom]
            if f.get("n", 0) == 0: L.append(f"| {nom} | 0 | | | | |"); continue
            L.append(f"| {nom} | {f['n']} | {f['frequence']:.2f} | {f['brier']:.3f} | {f['brier_clim']:.3f} | {f['skill']:+.2f} |")
        L.append("")
    L += ["_Précipitation : non vérifiable (aucune vérité terrain). « clair » : réserve des METAR automatiques (cirrus invisibles)._"]
    return "\n".join(L)

# ──────────────────────────────────────────────────────────────────────

def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--depuis", required=True); ap.add_argument("--jusqu-a", dest="jusqu_a")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--r2", action="store_true"); g.add_argument("--local")
    ap.add_argument("--cellules"); ap.add_argument("--prefixe")
    ap.add_argument("--seuils", metavar="FICHIER", help="ecrit les coupures de terciles de dispersion (tranches retenues seulement)")
    ap.add_argument("--ecrire-cellules", metavar="FICHIER", help="écrit les cellules des aérodromes METAR de l emprise (pour l archive allégée) puis sort")
    ap.add_argument("--heures", default="0,12"); ap.add_argument("--json", help="écrit les mesures en JSON")
    a = ap.parse_args(argv)

    src = E.SortieR2() if a.r2 else E.SortieLocale(pathlib.Path(a.local))
    d0 = datetime.strptime(a.depuis, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    d1 = (datetime.strptime(a.jusqu_a, "%Y-%m-%d") if a.jusqu_a else datetime.now(timezone.utc).replace(tzinfo=None)).replace(tzinfo=timezone.utc) + timedelta(days=1)
    heures = tuple(int(h) for h in a.heures.split(","))
    if a.ecrire_cellules:
        tout = {E.cellule_de(float(c[1]), float(c[0])) for net in RESEAUX for c in
                [((f.get("geometry") or {}).get("coordinates") or [None, None])[:2] for f in json.loads(_get(GEOJSON.format(net=net))).get("features") or []]
                if c[0] is not None and E.dans_emprise(float(c[1]), float(c[0]))}
        pathlib.Path(a.ecrire_cellules).write_text(json.dumps({"emprise": E.EMPRISE, "pas_deg": E.PAS_DEG, "cellules": [[la, lo] for la, lo in sorted(tout)]}) + "\n", encoding="utf-8")
        print(f"{len(tout)} cellules METAR écrites dans {a.ecrire_cellules}"); return 0
    cellules = set(E.charger_cellules(a.cellules))
    stations = stations_metar(cellules)
    spc: dict = {}
    for s in stations: spc.setdefault(s["cell"], []).append(s["id"])
    print(f"{len(stations)} aérodromes dans {len(spc)} cellules archivées", flush=True)
    # Les METAR couvrent jusqu'à 15 jours APRÈS le dernier run : on les tire sur [d0, d1 + 16 j[ borné à aujourd'hui.
    fin_obs = min(d1 + timedelta(days=16), datetime.now(timezone.utc))
    metar = metar_periode(stations, d0, fin_obs)
    print(f"METAR : {sum(len(v['ts']) for v in metar.values())} relevés, {len(metar)} stations", flush=True)

    rows, nrun, cache = [], 0, CACHE / "archive"
    cache.mkdir(parents=True, exist_ok=True)
    for init in E.inits_attendus(d0, d1 - timedelta(days=1), heures):
        cle = E.cle_objet(init, a.prefixe); loc = cache / cle.replace("/", "_")
        if loc.exists(): octets = loc.read_bytes()
        else:
            octets = src.lire(cle)
            if octets is None: continue
            loc.write_bytes(octets)
        ent, tab = E.lire_objet(octets); nrun += 1
        rows += apparier(ent, tab, spc, metar)
    print(f"{nrun} runs lus, {len(rows)} paires", flush=True)
    rap = rapport(rows)
    if a.seuils:
        fin = a.jusqu_a or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        pathlib.Path(a.seuils).write_text(json.dumps(seuils_desaccord(rows, rap, a.depuis + " -> " + fin), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if a.json: pathlib.Path(a.json).write_text(json.dumps(rap, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    print(texte(rap, f"{a.depuis} → {a.jusqu_a or 'aujourd’hui'} ({nrun} runs, {len(stations)} aérodromes)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
