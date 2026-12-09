#!/usr/bin/env python3
# ══════════════════════════════════════════════════════════════════════
#  ensemble-verif/tendance.py — LA TENDANCE JOUR PAR JOUR (P4 du Profil
#                                du jour, 07/12/2026)
#
#  Demande de Yann (07/12) : « tous les jours jusqu'à J+15 », pas seulement
#  J+3 → J+15. Usage : décider s'il part en vacances sur un site. Météo
#  GLOBALE (température, vent général, pluie), PAS de thermiques : l'axe
#  Énergie n'est pas prévisible à cette échéance.
#
#  CE QUE FAIT CE SCRIPT. Il lit UN objet de résumés AIFS ENS du jeu
#  complet `ensemble/aifs-ens/v1` (781 cellules, écrit par
#  `ensemble_resume.py`) et en tire, par cellule et par JOUR CIVIL DE
#  PARIS, une poignée de chiffres. Il écrit un JSON PUBLIC unique
#  (`ensemble/tendance/latest.json`, seau public des grilles) que le
#  serveur lit au démarrage puis toutes les 3 h : au clic du pilote, plus
#  rien n'est lu ni calculé, la réponse sort de la mémoire.
#
#  ⛔ CE QUI EST PERMIS, ET RIEN D'AUTRE (vérifié, cf. verif_ensemble.py) :
#   · désaccord entre membres sur T 2 m et vent 10 m, en niveau RELATIF
#     (0 accord / 1 intermédiaire / 2 désaccord) avec les coupures de
#     `data/seuils-desaccord.json`. Jamais « confiance », jamais un %.
#   · pluie : un FAIT, pas une probabilité calibrée — « jusqu'à X membres
#     sur N avec ≥ 1 mm sur une même tranche de 6 h » (MAXIMUM des
#     fractions par tranche : un MINORANT du nombre de membres pluvieux
#     sur la journée).
#   · ⛔ AUCUNE probabilité de ciel couvert (pire que la climatologie
#     jusqu'à J5) : ni lue, ni écrite, ni déduite. Le ciel clair n'est pas
#     publié non plus (gain faible, réserve des METAR automatiques).
#   · NaN reste NaN → `null` dans le JSON. Jamais 0.
#
#  DÉCISIONS DE YANN (07/12) : pas de niveau de désaccord sur la
#  TEMPÉRATURE (coupures d'aérodromes, sans saison : en hiver, en
#  montagne, presque tout sort « désaccord », le niveau ne dit rien) ;
#  température en MINI / MAXI du jour plutôt qu'en moyenne. Le désaccord
#  du vent reste, et la carte le montre par la LARGEUR p10–p90.
#
#  AJOUTS DU 09/12 (demande Yann) :
#   · PRESSION réduite au niveau de la mer (archive v2) : moyenne du jour et
#     fourchette p10–p90 (moyennes des pas), hPa. `desaccord_p` (0/1/2) n'est
#     rempli que si `seuils-desaccord.json` porte des coupures `pmsl`
#     validées par le banc (QNH des METAR) ; sinon null, et rien ne s'affiche.
#   · CIEL CLAIR, avec réserve : nombre de membres (sur N) qui voient ≤ 25 %
#     de nuages au pas le plus proche de 13 h (Paris). Le seul indicateur de
#     nuages que le banc n'a pas écarté (gain +0,03 à +0,16 ; METAR
#     automatiques aveugles aux cirrus). ⛔ Toujours aucune probabilité de
#     couvert, aucune nébulosité moyenne.
#   · FLUX GÉNÉRAL à 500 hPa (vent géostrophique, archive v2) au pas le plus
#     proche de 13 h : direction d'OÙ il vient (°), vitesse (km/h) et nombre
#     de membres (sur N) dans le même secteur (± 45°). Un FAIT sur la
#     dispersion des membres, pas une confiance ; non vérifiable (pas
#     d'observation en altitude dans le banc).
#
#  FIABILITÉ DU JOUR (09/12, décision Yann après retour de réunion : « les
#  pilotes ne comprennent pas l'accord des membres ») : niveau ABSOLU tiré
#  de l'écart-type des membres sur la pression (moyenne des pas du jour),
#  bornes `fiabilite_pmsl` de seuils-desaccord.json (1,5 / 4 hPa). Vérifié :
#  corrélation de rang 0,59 avec l'erreur réelle (QNH). Absolu, donc les
#  jours lointains sortent souvent « faible », ce qui est vrai. Le niveau
#  RELATIF (`desaccord_p`) reste calculé mais n'est plus affiché.
#
#  LE JOUR. Un pas d'échéance (00/06/12/18 UTC) appartient au jour civil de
#  Paris de son instant de validité (01/07/13/19 h l'hiver, 02/08/14/20 h
#  l'été). La pluie, elle, est le cumul des 6 h QUI PRÉCÈDENT l'échéance :
#  sa tranche est rangée au jour de son MILIEU (échéance − 3 h). La pluie
#  de 18 → 00 UTC (19 h → 1 h, Paris, l'hiver) compte donc pour la veille.
#
#  LE DÉSACCORD DU JOUR. Les coupures sont des terciles de la dispersion
#  D'UN PAS. Pour un jour : moyenne des écarts-types de ses pas comparée à
#  la moyenne des coupures de CES MÊMES pas (chaque pas prend celles de sa
#  tranche d'échéance ; un jour à cheval sur deux tranches mélange donc les
#  deux). Un pas sans tranche (échéance < 6 h : rien de vérifié) ne compte
#  pas ; un jour sans aucun pas classé → `null`.
#
#      python3 tendance.py --objet 00z.npz --sortie /tmp/tendance.json
#      python3 tendance.py --r2 --publier          # (Action GitHub)
# ══════════════════════════════════════════════════════════════════════

from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import warnings
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import numpy as np

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import ensemble_resume as E  # noqa: E402

FICHIER_SEUILS = ICI / "data" / "seuils-desaccord.json"
FUSEAU = ZoneInfo("Europe/Paris")
#: Clé PUBLIQUE (seau des grilles, lu par le serveur via r2.dev).
CLE_PUBLIQUE = "ensemble/tendance/latest.json"
SCHEMA_TENDANCE = 4
SOURCE = "AIFS ENS, ECMWF"
#: Ordre des valeurs d'un jour dans le JSON (une liste par jour, compacte).
CHAMPS = ("t_min", "t_max", "v_moy", "v_p10", "v_p90", "v_max", "desaccord_v",
          "pluie_membres_max", "n_pas", "n_pas_pluie",
          "p_moy", "p_p10", "p_p90", "desaccord_p", "clair_membres", "clair_heure",
          "flux_dir", "flux_kmh", "flux_membres", "fiab")
MS_KMH = 3.6

# ──────────────────────────────────────────────────────────────────────
#  Fonctions PURES (bancées hors ligne par test_tendance.py)
# ──────────────────────────────────────────────────────────────────────

def charger_seuils(fichier=None) -> dict:
    """Le document de coupures tel quel (format par saisons depuis le 09/12,
    ou l'ancien format à plat {"variables": …})."""
    return json.loads(pathlib.Path(fichier or FICHIER_SEUILS).read_text(encoding="utf-8"))


def seuils_du_mois(doc: dict, mois: int) -> dict:
    """{variable: {tranche: coupures|None}} pour le mois du JOUR prévu. Les
    terciles dépendent de la saison (la dispersion d'hiver est bien plus
    large) : une coupure unique saturait en « désaccord » l'hiver."""
    if "saisons" in doc:
        for sa in doc["saisons"].values():
            if mois in sa["mois"]: return sa["variables"]
        return {}
    return doc.get("variables", doc)


def coupures_du_pas(seuils_var: dict, lead_h: int):
    """(bas, haut) de la tranche qui contient `lead_h`, ou None (tranche non
    retenue, ou échéance hors tranches comme 0 h)."""
    for t in (seuils_var or {}).values():
        if t and t["de_h"] <= lead_h < t["a_h"]:
            return t["bas"], t["haut"]
    return None


def niveau(sd_moy: float, bas: float, haut: float):
    """0 accord (sous `bas`), 2 désaccord (au-dessus de `haut`), 1 entre."""
    if not np.isfinite(sd_moy): return None
    if sd_moy < bas: return 0
    if sd_moy > haut: return 2
    return 1


def jour_local(instant_utc: datetime) -> str:
    return instant_utc.astimezone(FUSEAU).strftime("%Y-%m-%d")


def _nanmean(a):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=RuntimeWarning)
        return float(np.nanmean(a)) if np.isfinite(a).any() else float("nan")


def _nanmax(a):
    return float(np.nanmax(a)) if np.isfinite(a).any() else float("nan")


def _nanmin(a):
    return float(np.nanmin(a)) if np.isfinite(a).any() else float("nan")


def _r(x: float, d: int = 1):
    """Arrondi pour le JSON ; NaN → None (null), JAMAIS 0."""
    return None if x is None or not np.isfinite(x) else round(float(x), d)


def desaccord_jour(sd: np.ndarray, leads: list[int], seuils_var: dict):
    """`sd` : écart-type par pas du jour. Rend 0/1/2 ou None."""
    sds, bas, haut = [], [], []
    for s, l in zip(sd, leads):
        c = coupures_du_pas(seuils_var, l)
        if c is None or not np.isfinite(s): continue
        sds.append(float(s)); bas.append(c[0]); haut.append(c[1])
    if not sds: return None
    return niveau(float(np.mean(sds)), float(np.mean(bas)), float(np.mean(haut)))


def clair_midi(cl: np.ndarray, ip: list[int], heure_pas: list[int], N: int):
    """(membres, heure locale) au pas du jour le plus proche de 13 h ; (None,
    None) si le jour n'a pas de pas entre 10 h et 16 h (la nuit ne dit rien
    d'un ciel de vol) ou si la valeur manque."""
    cand = [i for i in ip if 10 <= heure_pas[i] <= 16]
    if not cand: return None, None
    i = min(cand, key=lambda i: abs(heure_pas[i] - 13))
    v = float(cl[i])
    return (None, None) if not np.isfinite(v) else (int(round(v * N)), heure_pas[i])


def fiabilite_jour(sd: np.ndarray, bornes):
    """0 bonne / 1 moyenne / 2 faible selon l'écart-type MOYEN des membres
    sur la pression ce jour-là (hPa) ; None sans bornes ou sans valeur."""
    if not bornes: return None
    m = _nanmean(sd)
    return niveau(m, float(bornes["bas"]), float(bornes["haut"]))


def pas_midi(ip: list[int], heure_pas: list[int]):
    cand = [i for i in ip if 10 <= heure_pas[i] <= 16]
    return min(cand, key=lambda i: abs(heure_pas[i] - 13)) if cand else None


def flux_midi(u, v, acc, ip, heure_pas, N):
    """(direction d'où vient le flux en degrés, vitesse km/h, membres dans le
    secteur) au pas le plus proche de 13 h ; (None, None, None) sinon."""
    i = pas_midi(ip, heure_pas)
    if i is None or not (np.isfinite(u[i]) and np.isfinite(v[i])): return None, None, None
    d = (np.degrees(np.arctan2(-float(u[i]), -float(v[i]))) + 360.0) % 360.0
    a = float(acc[i])
    return int(round(d)) % 360, _r(float(np.hypot(u[i], v[i])) * MS_KMH, 0), (int(round(a * N)) if np.isfinite(a) else None)


def tendance_cellules(entete: dict, tab: dict, seuils: dict) -> dict:
    """Le calcul entier. Rend {"jours": [dates], "cellules": {clé: [[…CHAMPS]…]}}
    où clé = « lat,lon » du centre de cellule à 2 décimales. Un jour absent
    d'une cellule n'existe pas : toutes les cellules ont la même liste de
    jours (celle du run), avec des `null` là où rien n'est prévu."""
    init = datetime.strptime(entete["init"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    leads = [int(x) for x in entete["leads_h"]]
    N = int(entete["membres"])
    valid = [init + timedelta(hours=l) for l in leads]
    jour_pas = [jour_local(v) for v in valid]
    # Pluie : cumul des 6 h AVANT l'échéance → rangé au jour du milieu.
    jour_pluie = [jour_local(v - timedelta(hours=3)) for v in valid]
    jours = sorted(set(jour_pas))
    f = lambda k: tab[k].astype(np.float32)                                # (pas, cellule)
    T = f("t2m_moy")
    nan = np.full_like(T, np.nan)
    P, P10, P90, Psd = ((f(k) if k in tab else nan) for k in ("pmsl_moy", "pmsl_p10", "pmsl_p90", "pmsl_sd"))
    CL = f("p_ciel_clair")
    FU, FV, FA = ((f(k) if k in tab else nan) for k in ("flux500_u_moy", "flux500_v_moy", "flux500_accord"))
    heure_pas = [v.astimezone(FUSEAU).hour for v in valid]
    V, Vsd, V10, V90 = f("vent10_moy"), f("vent10_sd"), f("vent10_p10"), f("vent10_p90")
    PP = f("p_pluie_1mm")
    seuils_jour = {j: seuils_du_mois(seuils, int(j[5:7])) for j in jours}
    fiab = seuils.get("fiabilite_pmsl") if isinstance(seuils, dict) else None
    out = {}
    for ic, (la, lo) in enumerate(entete["cellules"]):
        lignes = []
        for j in jours:
            ip = [i for i, d in enumerate(jour_pas) if d == j]
            ipl = [i for i, d in enumerate(jour_pluie) if d == j and leads[i] > 0]   # 0 h : pas de cumul
            lj = [leads[i] for i in ip]
            pluie = PP[ipl, ic] if ipl else np.array([np.nan])
            pmax = _nanmax(pluie)
            n_pas = int(np.isfinite(T[ip, ic]).sum())
            n_pas_pluie = int(np.isfinite(pluie).sum()) if ipl else 0
            lignes.append([
                _r(_nanmin(T[ip, ic])), _r(_nanmax(T[ip, ic])),
                _r(_nanmean(V[ip, ic]) * MS_KMH, 0),
                _r(_nanmean(V10[ip, ic]) * MS_KMH, 0), _r(_nanmean(V90[ip, ic]) * MS_KMH, 0),
                _r(_nanmax(V90[ip, ic]) * MS_KMH, 0),
                desaccord_jour(Vsd[ip, ic], lj, seuils_jour[j].get("vent10") or {}),
                None if not np.isfinite(pmax) else int(round(pmax * N)),
                n_pas, n_pas_pluie,
                _r(_nanmean(P[ip, ic]), 0), _r(_nanmean(P10[ip, ic]), 0), _r(_nanmean(P90[ip, ic]), 0),
                desaccord_jour(Psd[ip, ic], lj, seuils_jour[j].get("pmsl") or {}),
                *clair_midi(CL[:, ic], ip, heure_pas, N),
                *flux_midi(FU[:, ic], FV[:, ic], FA[:, ic], ip, heure_pas, N),
                fiabilite_jour(Psd[ip, ic], fiab),
            ])
        out[f"{la:.2f},{lo:.2f}"] = lignes
    return {"jours": jours, "cellules": out}


def document(entete: dict, tab: dict, seuils: dict, maintenant: datetime | None = None) -> dict:
    t = tendance_cellules(entete, tab, seuils)
    return {
        "schema": SCHEMA_TENDANCE,
        "source": SOURCE, "membres": int(entete["membres"]),
        "attribution": entete["attribution"],
        "init": entete["init"],
        "fuseau": "Europe/Paris",
        "pas_deg": E.PAS_DEG, "emprise": E.EMPRISE,
        "champs": list(CHAMPS),
        "unites": {"t": "°C", "v": "km/h", "desaccord": "0 accord, 1 intermédiaire, 2 désaccord (terciles de la dispersion, relatif)"},
        "t_def": "minimum et maximum de la MOYENNE d'ensemble aux pas du jour (1/7/13/19 h l'hiver) : extrêmes sous-échantillonnés",
        "p_def": "pression réduite au niveau de la mer (hPa) : moyenne, p10, p90 = moyennes des pas du jour ; desaccord_p seulement si le banc l'a retenu",
        "flux_def": "flux général à 500 hPa (vent géostrophique) au pas le plus proche de 13 h : direction d'où il vient (°), vitesse (km/h), membres à ± 45° de la direction moyenne",
        "fiab_def": "fiabilité du jour, ABSOLUE : 0 bonne / 1 moyenne / 2 faible selon l'écart-type moyen des membres sur la pression (bornes fiabilite_pmsl) ; vérifiée contre le QNH des METAR",
        "clair_def": "membres (sur N) avec nébulosité ≤ 25 % au pas le plus proche de 13 h ; réserve : METAR automatiques aveugles aux cirrus, gain faible",
        "v_def": "v_moy, v_p10, v_p90 : moyennes sur les pas du jour (v_p90 − v_p10 = largeur du désaccord) ; v_max : plus haut p90 d'un pas",
        "pluie_def": "maximum, sur les tranches de 6 h du jour, du nombre de membres avec ≥ 1 mm ; minorant du nombre de membres pluvieux sur la journée",
        "genere_le": (maintenant or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        **t,
    }

# ──────────────────────────────────────────────────────────────────────
#  Programme
# ──────────────────────────────────────────────────────────────────────

def dernier_run_v1(sortie, maintenant: datetime, jours: int = 3):
    """Le run le plus récent présent dans le jeu complet v1 (00 z / 12 z),
    en remontant au plus `jours` jours. Rend (init, octets) ou (None, None)."""
    t = maintenant.astimezone(timezone.utc).replace(minute=0, second=0, microsecond=0)
    t = t.replace(hour=12 if t.hour >= 12 else 0)
    for _ in range(2 * jours + 1):
        for pre in (E.PREFIXE, "ensemble/aifs-ens/v1"):          # v2 (avec pression) d'abord
            b = sortie.lire(E.cle_objet(t, pre))
            if b: return t, b
        t -= timedelta(hours=12)
    return None, None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Tendance J+0 → J+15 par cellule, depuis un objet v1")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--objet", help="objet .npz local")
    src.add_argument("--r2", action="store_true", help="dernier run du jeu complet v1 sur R2 (R2_BUCKET = model-verif)")
    ap.add_argument("--sortie", help="écrire le JSON dans ce fichier")
    ap.add_argument("--publier", action="store_true", help=f"écrire {CLE_PUBLIQUE} dans le seau R2_BUCKET_PUBLIC")
    a = ap.parse_args(argv)
    if not (a.sortie or a.publier): ap.error("donner --sortie FICHIER et/ou --publier")

    if a.objet:
        octets = pathlib.Path(a.objet).read_bytes()
    else:
        init, octets = dernier_run_v1(E.SortieR2(), datetime.now(timezone.utc))
        if octets is None:
            print("aucun run v1 sur les 3 derniers jours : rien publié (l'ancien fichier reste, avec son âge)", file=sys.stderr)
            return 1
        print(f"run retenu : {init:%Y-%m-%d %H}z")
    entete, tab = E.lire_objet(octets)
    if entete.get("schema") not in ("v1", "v2") or len(entete["cellules"]) < 500:
        print(f"objet refusé : schéma {entete.get('schema')}, {len(entete['cellules'])} cellules (jeu allégé ?)", file=sys.stderr)
        return 1
    doc = document(entete, tab, charger_seuils())
    corps = json.dumps(doc, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    print(f"{len(doc['cellules'])} cellules × {len(doc['jours'])} jours ({doc['jours'][0]} → {doc['jours'][-1]}), {len(corps)/1024:.0f} Ko")
    if a.sortie:
        pathlib.Path(a.sortie).write_bytes(corps)
    if a.publier:
        seau = os.environ.get("R2_BUCKET_PUBLIC")
        if not seau: raise SystemExit("R2_BUCKET_PUBLIC absent : rien publié")
        os.environ["R2_BUCKET"] = seau
        s = E.SortieR2()
        s.s3.put_object(Bucket=s.seau, Key=CLE_PUBLIQUE, Body=corps, ContentType="application/json; charset=utf-8",
                        CacheControl="public, max-age=600")
        print(f"publié {s.seau}/{CLE_PUBLIQUE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
