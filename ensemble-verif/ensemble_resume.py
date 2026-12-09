#!/usr/bin/env python3
# ══════════════════════════════════════════════════════════════════════
#  ensemble-verif/ensemble_resume.py — L'ARCHIVE DES RÉSUMÉS D'ENSEMBLE
#                                         (Profil du jour, 06/12/2026)
#
#  Conception : projet Claude, `claude/conception-profil-du-jour-06-12.md`
#  (§ Confiance, § Vérification, § J+15). Demande de Yann (06/12) :
#  « on vérifie carrément », donc il faut des prévisions PASSÉES.
#
#  CE QUE FAIT CE SCRIPT. Il lit l'ensemble IA d'ECMWF (AIFS ENS : 51
#  membres, 0 → 360 h, pas de 6 h) servi au format cloud par dynamical.org
#  (accès anonyme, CC BY 4.0 + conditions d'usage ECMWF), en tire les
#  cellules 0,25° qui contiennent au moins un site connu, et écrit PAR RUN
#  un petit objet de RÉSUMÉS : moyenne, écart-type, percentiles 10/50/90 et
#  trois probabilités. Il n'écrit AUCUN membre brut.
#
#  ⛔ POURQUOI DES RÉSUMÉS ET PAS LES GRIB. Mesuré le 06/12 : l'archive de
#  dynamical.org remonte au 02/07/2025 et se lit sans clé. Le brut existe
#  donc déjà, chez un tiers ; ce que nous devons garder CHEZ NOUS, c'est ce
#  qui a servi à noter (le renoncement A2 du 13/08 : les scores ne se
#  purgent jamais) — et ça tient en quelques centaines de Ko par run.
#
#  ⛔ ET C'EST REJOUABLE. Le tiers peut changer (« mis à jour chaque année »
#  quand AIFS change de version) ou disparaître : la clé porte le run ET la
#  version du schéma, jamais l'inverse, et `--depuis` rattrape n'importe
#  quel trou tant que l'historique existe. Un run déjà écrit n'est pas
#  réécrit (sauf `--refaire`).
#
#  ⚠️ CE QUE CE FICHIER NE FAIT PAS. Il ne note rien, ne compare à aucune
#  mesure, ne calcule aucune « confiance ». Ce sont les phases P2/P3.
#
#      python3 ensemble_resume.py --sortie /tmp/ens --derniers 1
#      python3 ensemble_resume.py --sortie /tmp/ens --depuis 2026-11-01 --heures 0,12
#      python3 ensemble_resume.py --r2 --derniers 4          # (Action GitHub)
#      python3 ensemble_resume.py --regenerer-cellules ../../web/public/data/decos.json
# ══════════════════════════════════════════════════════════════════════

from __future__ import annotations

import argparse
import io
import json
import os
import pathlib
import sys
import time
import warnings
from datetime import datetime, timedelta, timezone

import numpy as np

ICI = pathlib.Path(__file__).resolve().parent
FICHIER_CELLULES = ICI / "data" / "cellules.json"

#: Version du FORMAT des objets écrits. Elle est dans la clé : un nouveau
#: format ne réécrit jamais l'ancien, il s'écrit à côté.
#: v1 (06/12/2026) : six grandeurs. v2 (09/12/2026, demandes Yann) : + la
#: pression réduite au niveau de la mer (`pmsl`, hPa), pour la Tendance 15
#: jours et le banc « accord des membres sur la pression » (QNH des METAR) ;
#: + le FLUX GÉNÉRAL à 500 hPa (vent géostrophique tiré du géopotentiel,
#: membre par membre) : composantes moyennes et part des membres dans le
#: même secteur (± 45° autour de la direction moyenne).
#: Les objets v1 restent en place, jamais réécrits.
SCHEMA = "v2"
DATASET = "ecmwf-aifs-ens-forecast"
ATTRIBUTION = ("ECMWF AIFS ENS forecast data processed by dynamical.org from "
               "ECMWF Open Data (CC BY 4.0, ECMWF Terms of Use)")
PREFIXE = f"ensemble/aifs-ens/{SCHEMA}"

#: Emprise des cellules archivées : Pyrénées, Massif central, Jura, Alpes
#: (France, Suisse, Italie, Autriche, Slovénie) et le pourtour. Le catalogue
#: de sites est mondial ; l'app, elle, est européenne. Hors emprise = pas
#: de cellule (un site en Nouvelle-Calédonie n'a rien à faire ici).
EMPRISE = {"lat_min": 41.0, "lat_max": 48.5, "lon_min": -2.5, "lon_max": 15.5}

PAS_DEG = 0.25
#: 6 heures en secondes : la précipitation de dynamical.org est une
#: MOYENNE depuis le pas précédent, en kg m-2 s-1 (= mm/s).
SEC_6H = 6 * 3600.0

#: Les grandeurs résumées, dans l'ordre d'écriture. (nom, unité)
GRANDEURS = (
    ("precip6h", "mm/6h"),
    ("nuages", "%"),
    ("vent10", "m/s"),
    ("vent100", "m/s"),
    ("t2m", "°C"),
    ("t850", "°C"),
    ("pmsl", "hPa"),
)
STATS = ("moy", "sd", "p10", "p50", "p90")
#: Probabilités, calculées sur les 51 membres, par cellule et par pas.
PROBAS = (
    ("p_pluie_1mm", "part des membres avec ≥ 1 mm sur les 6 h"),
    ("p_ciel_clair", "part des membres avec nébulosité ≤ 25 %"),
    ("p_couvert", "part des membres avec nébulosité ≥ 85 %"),
)
SEUIL_PLUIE_MM = 1.0
SEUIL_CLAIR = 25.0
SEUIL_COUVERT = 85.0

VARIABLES_SOURCE = (
    "precipitation_surface", "total_cloud_cover_atmosphere",
    "wind_u_10m", "wind_v_10m", "wind_u_100m", "wind_v_100m",
    "temperature_2m", "temperature_850hpa",
    "pressure_reduced_to_mean_sea_level",
    "geopotential_height_500hpa",
)
#: Sources lues mais non résumées telles quelles (elles servent à un calcul).
SOURCES_DERIVEES = ("geopotential_height_500hpa",)
#: Flux à 500 hPa : demi-largeur du secteur « même direction » (degrés).
SECTEUR_FLUX_DEG = 45.0
OMEGA = 7.2921e-5
G0 = 9.80665
RAYON_TERRE_M = 6.371e6

# ──────────────────────────────────────────────────────────────────────
#  Les cellules
# ──────────────────────────────────────────────────────────────────────

def cellule_de(lat: float, lon: float) -> tuple[float, float]:
    """Centre de la cellule 0,25° qui contient (lat, lon). La grille de
    dynamical.org est calée sur des multiples de 0,25 (lat −90 → 90, lon
    −180 → 179,75) : on arrondit au plus proche, comme `sel(nearest)`."""
    return (round(lat / PAS_DEG) * PAS_DEG, round(lon / PAS_DEG) * PAS_DEG)


def dans_emprise(lat: float, lon: float) -> bool:
    e = EMPRISE
    return e["lat_min"] <= lat <= e["lat_max"] and e["lon_min"] <= lon <= e["lon_max"]


def cellules_depuis_sites(sites: list) -> list[tuple[float, float]]:
    """Les cellules (triées, sans doublon) qui portent au moins un site de
    l'emprise. Un site = une ligne dont les deux premières valeurs sont
    lat, lon (format de `decos.json`)."""
    out = set()
    for r in sites:
        lat, lon = float(r[0]), float(r[1])
        if dans_emprise(lat, lon):
            out.add(cellule_de(lat, lon))
    return sorted(out)


def regenerer_cellules(decos_json: pathlib.Path) -> int:
    sites = json.loads(pathlib.Path(decos_json).read_text(encoding="utf-8"))
    cellules = cellules_depuis_sites(sites)
    FICHIER_CELLULES.parent.mkdir(parents=True, exist_ok=True)
    FICHIER_CELLULES.write_text(json.dumps({
        "emprise": EMPRISE, "pas_deg": PAS_DEG, "n_sites_catalogue": len(sites),
        "cellules": [[la, lo] for la, lo in cellules],
    }, ensure_ascii=False) + "\n", encoding="utf-8")
    return len(cellules)


def charger_cellules(fichier=None) -> list[tuple[float, float]]:
    d = json.loads(pathlib.Path(fichier or FICHIER_CELLULES).read_text(encoding="utf-8"))
    return [(float(a), float(b)) for a, b in d["cellules"]]

# ──────────────────────────────────────────────────────────────────────
#  Les clés
# ──────────────────────────────────────────────────────────────────────

def cle_objet(init: datetime, prefixe: str | None = None) -> str:
    """`ensemble/aifs-ens/v1/20261206/00z.npz` — la clé porte le run et le
    schéma. ⚠️ L'instant est TOUJOURS en UTC."""
    init = init.astimezone(timezone.utc)
    return f"{prefixe or PREFIXE}/{init:%Y%m%d}/{init:%H}z.npz"


def inits_attendus(depuis: datetime, jusqu_a: datetime, heures=(0, 6, 12, 18)) -> list[datetime]:
    """Tous les runs aux heures demandées entre deux instants (inclus),
    du plus ancien au plus récent. Sert au rattrapage."""
    out = []
    j = depuis.astimezone(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    fin = jusqu_a.astimezone(timezone.utc)
    while j <= fin:
        for h in heures:
            t = j.replace(hour=h)
            if depuis <= t <= fin:
                out.append(t)
        j += timedelta(days=1)
    return out

# ──────────────────────────────────────────────────────────────────────
#  Le calcul — fonctions PURES, bancées hors ligne
# ──────────────────────────────────────────────────────────────────────

def vitesse(u: np.ndarray, v: np.ndarray) -> np.ndarray:
    return np.hypot(u, v)


def resumer(champ: np.ndarray) -> dict[str, np.ndarray]:
    """`champ` : (membre, pas, cellule). Rend les cinq statistiques, chacune
    (pas, cellule). Les NaN sont ignorés ; une colonne entièrement NaN reste
    NaN — JAMAIS 0 (un zéro publié n'est pas une absence)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=RuntimeWarning)
        p = np.nanpercentile(champ, [10, 50, 90], axis=0)
        return {
            "moy": np.nanmean(champ, axis=0),
            "sd": np.nanstd(champ, axis=0),
            "p10": p[0], "p50": p[1], "p90": p[2],
        }


def part(champ: np.ndarray, test) -> np.ndarray:
    """Part des membres qui vérifient `test`, (pas, cellule). Un membre NaN
    n'est ni pour ni contre : il sort du dénominateur. Tous NaN → NaN."""
    valide = ~np.isnan(champ)
    n = valide.sum(axis=0).astype(np.float64)
    ok = (test(champ) & valide).sum(axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = ok / n
    r[n == 0] = np.nan
    return r


def geostrophe(z: np.ndarray, lats: np.ndarray, lons: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Vent géostrophique (u vers l'est, v vers le nord, m/s) d'un champ de
    géopotentiel `z` (m) de forme (…, lat, lon), sur une grille régulière en
    degrés (latitudes croissantes OU décroissantes : `np.gradient` suit les
    coordonnées). u = −(g/f) ∂Z/∂y, v = (g/f) ∂Z/∂x. C'est le FLUX GÉNÉRAL
    de l'altitude, pas le vent au déco : ni relief, ni brise, ni frottement."""
    phi = np.deg2rad(lats)
    f = 2 * OMEGA * np.sin(phi)[:, None]                                       # (lat, 1)
    dzdlat = np.gradient(z, np.deg2rad(lats), axis=-2)
    dzdlon = np.gradient(z, np.deg2rad(lons), axis=-1)
    dzdy = dzdlat / RAYON_TERRE_M
    dzdx = dzdlon / (RAYON_TERRE_M * np.cos(phi)[:, None])
    return -(G0 / f) * dzdy, (G0 / f) * dzdx


def accord_direction(u: np.ndarray, v: np.ndarray, u_moy: np.ndarray, v_moy: np.ndarray) -> np.ndarray:
    """Part des membres (axe 0) dont la direction est à ± SECTEUR_FLUX_DEG de
    celle du vecteur moyen. Un membre NaN sort du dénominateur ; tous NaN →
    NaN ; vecteur moyen nul → NaN (pas de direction moyenne à partager)."""
    ang = np.arctan2(v, u); ang_m = np.arctan2(v_moy, u_moy)
    ecart = np.abs((ang - ang_m[None] + np.pi) % (2 * np.pi) - np.pi)
    valide = np.isfinite(ang)
    n = valide.sum(axis=0).astype(np.float64)
    ok = ((ecart <= np.deg2rad(SECTEUR_FLUX_DEG)) & valide).sum(axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = ok / n
    r[(n == 0) | ~np.isfinite(ang_m) | (np.hypot(u_moy, v_moy) == 0)] = np.nan
    return r


def construire_resume(brut: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """`brut` : les huit variables source, chacune (membre, pas, cellule).
    Rend les tableaux de l'objet : `{grandeur}_{stat}` et `{proba}`."""
    precip = brut["precipitation_surface"] * SEC_6H           # mm/s → mm sur 6 h
    champs = {
        "precip6h": precip,
        "nuages": brut["total_cloud_cover_atmosphere"],
        "vent10": vitesse(brut["wind_u_10m"], brut["wind_v_10m"]),
        "vent100": vitesse(brut["wind_u_100m"], brut["wind_v_100m"]),
        "t2m": brut["temperature_2m"],
        "t850": brut["temperature_850hpa"],
        "pmsl": brut["pressure_reduced_to_mean_sea_level"] / 100.0,       # Pa → hPa
    }
    out: dict[str, np.ndarray] = {}
    for nom, _u in GRANDEURS:
        # ⚠️ float16 ne garde que 0,5 hPa de résolution vers 1 000 hPa : la
        # pression est écrite en float32 (seule exception, ~+0,5 Mo par objet).
        typ = np.float32 if nom == "pmsl" else np.float16
        for stat, arr in resumer(champs[nom]).items():
            out[f"{nom}_{stat}"] = arr.astype(typ)
    if "flux500_u" in brut:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", category=RuntimeWarning)
            um, vm = np.nanmean(brut["flux500_u"], axis=0), np.nanmean(brut["flux500_v"], axis=0)
        out["flux500_u_moy"] = um.astype(np.float16)
        out["flux500_v_moy"] = vm.astype(np.float16)
        out["flux500_accord"] = accord_direction(brut["flux500_u"], brut["flux500_v"], um, vm).astype(np.float16)
    out["p_pluie_1mm"] = part(precip, lambda x: x >= SEUIL_PLUIE_MM).astype(np.float16)
    out["p_ciel_clair"] = part(champs["nuages"], lambda x: x <= SEUIL_CLAIR).astype(np.float16)
    out["p_couvert"] = part(champs["nuages"], lambda x: x >= SEUIL_COUVERT).astype(np.float16)
    return out


def serialiser(init: datetime, leads_h: list[int], cellules: list[tuple[float, float]],
               tableaux: dict[str, np.ndarray]) -> bytes:
    """L'objet : un .npz compressé, tableaux float16 (pas, cellule) + une
    clé `entete` (JSON UTF-8) qui dit tout ce qu'il faut pour le relire."""
    entete = {
        "schema": SCHEMA, "dataset": DATASET, "attribution": ATTRIBUTION,
        "init": init.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "leads_h": leads_h,
        "cellules": [[la, lo] for la, lo in cellules],
        "membres": 51,
        "grandeurs": [{"nom": n, "unite": u} for n, u in GRANDEURS],
        "stats": list(STATS),
        "probas": [{"nom": n, "def": d} for n, d in PROBAS],
        "precip_note": "mm sur les 6 h qui PRÉCÈDENT l'échéance ; NaN à 0 h",
        "flux500_note": "vent géostrophique à 500 hPa (m/s) tiré du géopotentiel, membre par membre : u/v moyens ; flux500_accord = part des membres à ± 45° de la direction moyenne",
        "ecrit_le": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    buf = io.BytesIO()
    np.savez_compressed(buf, entete=np.frombuffer(json.dumps(entete, ensure_ascii=False).encode("utf-8"), dtype=np.uint8), **tableaux)
    return buf.getvalue()


def lire_objet(octets: bytes) -> tuple[dict, dict[str, np.ndarray]]:
    z = np.load(io.BytesIO(octets))
    entete = json.loads(bytes(z["entete"]).decode("utf-8"))
    return entete, {k: z[k] for k in z.files if k != "entete"}

# ──────────────────────────────────────────────────────────────────────
#  Les sorties : dossier local ou R2
# ──────────────────────────────────────────────────────────────────────

class SortieLocale:
    def __init__(self, racine: pathlib.Path): self.racine = pathlib.Path(racine)
    def existe(self, cle: str) -> bool: return (self.racine / cle).is_file()
    def lire(self, cle: str):
        p = self.racine / cle
        return p.read_bytes() if p.is_file() else None
    def ecrire(self, cle: str, octets: bytes) -> None:
        p = self.racine / cle
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp"); tmp.write_bytes(octets); tmp.replace(p)   # atomique


class SortieR2:
    """boto3 → R2. Mêmes variables d'environnement que les autres Actions
    (`R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`) ; le seau
    est `R2_BUCKET`. ⛔ Pas de repli silencieux : une variable absente
    arrête le run, elle ne l'envoie pas dans le mauvais seau."""
    def __init__(self):
        import boto3
        from botocore.config import Config
        manque = [k for k in ("R2_ACCOUNT_ID", "R2_ACCESS_KEY_ID", "R2_SECRET_ACCESS_KEY", "R2_BUCKET") if not os.environ.get(k)]
        if manque:
            raise SystemExit(f"variables R2 absentes : {', '.join(manque)}")
        self.seau = os.environ["R2_BUCKET"]
        self.s3 = boto3.client(
            "s3", endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com",
            aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
            aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
            region_name="auto", config=Config(retries={"max_attempts": 5, "mode": "standard"}))
    def existe(self, cle: str) -> bool:
        from botocore.exceptions import ClientError
        try:
            self.s3.head_object(Bucket=self.seau, Key=cle); return True
        except ClientError as e:
            if e.response.get("Error", {}).get("Code") in ("404", "NoSuchKey", "NotFound"): return False
            raise
    def lire(self, cle: str):
        from botocore.exceptions import ClientError
        try:
            return self.s3.get_object(Bucket=self.seau, Key=cle)["Body"].read()
        except ClientError as e:
            if e.response.get("Error", {}).get("Code") in ("404", "NoSuchKey", "NotFound"): return None
            raise
    def ecrire(self, cle: str, octets: bytes) -> None:
        self.s3.put_object(Bucket=self.seau, Key=cle, Body=octets, ContentType="application/octet-stream")

# ──────────────────────────────────────────────────────────────────────
#  La lecture chez dynamical.org
# ──────────────────────────────────────────────────────────────────────

def ouvrir():
    import dynamical_catalog
    return dynamical_catalog.open(DATASET, chunks=None)


def inits_disponibles(ds) -> list[datetime]:
    return [datetime.fromtimestamp(int(t) / 1e9, tz=timezone.utc) for t in ds.init_time.values.astype("datetime64[ns]").astype("int64")]


def lire_brut(ds, init: datetime, cellules: list[tuple[float, float]]) -> tuple[list[int], dict[str, np.ndarray]]:
    """Lit les huit variables d'UN run sur l'emprise des cellules, puis
    extrait les cellules. Rend (échéances en heures, variables (membre, pas,
    cellule)). ⚠️ La latitude de dynamical.org DESCEND (90 → −90) : la
    tranche se prend du haut vers le bas."""
    la = [c[0] for c in cellules]; lo = [c[1] for c in cellules]
    lat_desc = float(ds.latitude.values[0]) > float(ds.latitude.values[-1])
    # Marge d'une maille autour des cellules : le gradient du géopotentiel
    # (flux à 500 hPa) a besoin de voisins, même pour une cellule isolée.
    m = PAS_DEG
    lat_sl = slice(max(la) + m, min(la) - m) if lat_desc else slice(min(la) - m, max(la) + m)
    sub = ds[list(VARIABLES_SOURCE)].sel(
        init_time=np.datetime64(init.astimezone(timezone.utc).replace(tzinfo=None)),
        latitude=lat_sl, longitude=slice(min(lo) - m, max(lo) + m))
    # ⚠️ Mesuré le 06/12 : le chargement SÉQUENTIEL des huit variables prend
    # ~3 min par run (la lecture est de la latence réseau, pas du calcul).
    # Une variable par fil : les lectures zarr sont indépendantes.
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=len(VARIABLES_SOURCE)) as pool:
        charges = list(pool.map(lambda v: sub[v].load(), VARIABLES_SOURCE))
    sub = sub.assign({v: c for v, c in zip(VARIABLES_SOURCE, charges)})
    ilat = np.array([int(np.argmin(np.abs(sub.latitude.values - a))) for a in la])
    ilon = np.array([int(np.argmin(np.abs(sub.longitude.values - b))) for b in lo])
    leads_h = [int(x) for x in (sub.lead_time.values / np.timedelta64(1, "h")).astype(int)]
    brut = {}
    for v in VARIABLES_SOURCE:
        a = sub[v].transpose("ensemble_member", "lead_time", "latitude", "longitude").values   # (m, pas, lat, lon)
        if v == "geopotential_height_500hpa":
            ug, vg = geostrophe(a.astype(np.float64), sub.latitude.values.astype(np.float64), sub.longitude.values.astype(np.float64))
            brut["flux500_u"] = ug[:, :, ilat, ilon].astype(np.float32)
            brut["flux500_v"] = vg[:, :, ilat, ilon].astype(np.float32)
            continue
        brut[v] = a[:, :, ilat, ilon].astype(np.float32)                                       # (m, pas, cellule)
    return leads_h, brut

# ──────────────────────────────────────────────────────────────────────
#  Programme
# ──────────────────────────────────────────────────────────────────────

def _heures(s: str) -> tuple[int, ...]:
    return tuple(int(x) for x in s.split(",") if x != "")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1] if __doc__ else "")
    ap.add_argument("--regenerer-cellules", metavar="DECOS_JSON", help="réécrit data/cellules.json depuis le catalogue de sites, puis sort")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--derniers", type=int, help="les N runs les plus récents disponibles")
    g.add_argument("--depuis", help="rattrapage : tous les runs depuis cette date (AAAA-MM-JJ, UTC)")
    ap.add_argument("--heures", default="0,6,12,18", help="heures UTC de run retenues pour --depuis (défaut 0,6,12,18)")
    ap.add_argument("--sortie", help="dossier local (sinon --r2)")
    ap.add_argument("--r2", action="store_true", help="écrire sur R2 (variables R2_*)")
    ap.add_argument("--cellules", metavar="FICHIER", help="autre liste de cellules (archive allégée, ex. aérodromes du banc) ; à combiner avec --prefixe")
    ap.add_argument("--prefixe", help="préfixe de clé (défaut "+PREFIXE+") ; un jeu allégé NE DOIT PAS partager le préfixe du jeu complet")
    ap.add_argument("--refaire", action="store_true", help="réécrire un objet déjà présent")
    ap.add_argument("--sans-ecriture", action="store_true", help="lit et résume, n'écrit rien")
    a = ap.parse_args(argv)

    if a.regenerer_cellules:
        n = regenerer_cellules(pathlib.Path(a.regenerer_cellules))
        print(f"{n} cellules écrites dans {FICHIER_CELLULES}")
        return 0
    if not a.sans_ecriture and not (a.sortie or a.r2):
        ap.error("donner --sortie DIR, --r2 ou --sans-ecriture")
    if a.derniers is None and not a.depuis:
        ap.error("donner --derniers N ou --depuis AAAA-MM-JJ")

    if bool(a.cellules) != bool(a.prefixe):
        ap.error("--cellules et --prefixe vont ensemble (sinon un jeu allégé écraserait ou masquerait le jeu complet)")
    cellules = charger_cellules(a.cellules)
    sortie = None if a.sans_ecriture else (SortieR2() if a.r2 else SortieLocale(pathlib.Path(a.sortie)))
    t0 = time.time()
    ds = ouvrir()
    dispo = inits_disponibles(ds)
    print(f"{len(dispo)} runs chez dynamical.org, du {dispo[0]:%Y-%m-%d %H}z au {dispo[-1]:%Y-%m-%d %H}z ; {len(cellules)} cellules ({time.time()-t0:.0f} s)", flush=True)

    if a.derniers is not None:
        cibles = dispo[-a.derniers:]
    else:
        debut = datetime.strptime(a.depuis, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        voulus = set(inits_attendus(debut, dispo[-1], _heures(a.heures)))
        cibles = [t for t in dispo if t in voulus]

    ecrits = deja = echecs = 0
    for init in cibles:
        cle = cle_objet(init, a.prefixe)
        if sortie and not a.refaire and sortie.existe(cle):
            deja += 1; continue
        t1 = time.time()
        try:
            leads, brut = lire_brut(ds, init, cellules)
            obj = serialiser(init, leads, cellules, construire_resume(brut))
        except Exception as e:                                   # un run raté ne tue pas le rattrapage
            echecs += 1
            print(f"ÉCHEC {init:%Y-%m-%d %H}z : {type(e).__name__}: {e}", file=sys.stderr, flush=True)
            continue
        if sortie: sortie.ecrire(cle, obj)
        ecrits += 1
        print(f"{'écrit' if sortie else 'lu   '} {cle}  {len(obj)/1024:.0f} Ko  {time.time()-t1:.0f} s", flush=True)

    print(f"bilan : {ecrits} écrit(s), {deja} déjà présent(s), {echecs} échec(s) sur {len(cibles)} run(s) visé(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
