#!/usr/bin/env python3
# ══════════════════════════════════════════════════════════════════
#  fiche_ffvl.py — textes FFVL de la fiche déco, onglet « Le site »
#  (fiche déco v3, étape 2, 06/12/2026 — demande Yann : « rajouter
#  toutes les informations qu'on peut trouver via la FFVL : comment s'y
#  rendre, les interdictions, les contacts des clubs »).
#
#  Écrit web/public/data/sites_ffvl/<suid % 32>.json, 32 PAQUETS au
#  lieu d'un fichier : avec l'accès, la description et les conditions
#  idéales, le texte complet de ~2 100 terrains dépasse 2 Mo — trop pour
#  un fetch à l'ouverture d'une fiche sur un téléphone en montagne. Un
#  paquet pèse ~60-100 Ko et n'est chargé que pour la fiche ouverte.
#
#  NE TOUCHE PAS decos.json : ne lit que ses `suid` (index 8). Se lance
#  seul (`python3 fiche_ffvl.py`) ou en fin de ingest_decos_pge.py.
#  L'ancien sites_ffvl.json (restrictions/alerte/avertissements) est
#  laissé en place pour les clients pas encore mis à jour.
#
#  Sources (Licence Ouverte 2.0, data.gouv.fr, organisation FFVL) :
#    · terrains.json   — un enregistrement par décollage/atterrissage ;
#    · structures.json — l'annuaire des clubs/écoles, joint par
#      `terrain_structure_id` = `STRU_ID` (71 % des terrains le 06/12).
#
#  ⛔ Jamais copiés : `terrain_coordonnes_referent` (coordonnées d'une
#  personne), les logos (images distantes). Le niveau conseillé
#  (`terrain_experience_conseillee`, IPPI) est repris PARCE QU'IL EST
#  CITÉ comme donnée FFVL (décision Yann 06/12) — il ne sort jamais de
#  l'app (partage, widget).
#
#  Format d'un terrain (clés courtes, champ absent = rien publié) :
#    r restrictions · a alerte · w avertissements · acc accès ·
#    walk minutes depuis le parking · hike montée à pied · desc
#    description · ideal conditions idéales · rules règles de vol ·
#    env environnement/charte · tour info touristique · esc accès des
#    secours · emo moyen d'alerte · xp IPPI conseillé · use pratiques ·
#    conv convention · club {n, u, t} · maj date de la fiche FFVL.
# ══════════════════════════════════════════════════════════════════
from __future__ import annotations

import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
WEB_DATA = os.path.join(HERE, "..", "..", "web", "public", "data")
DECOS = os.path.join(WEB_DATA, "decos.json")
OUT_DIR = os.path.join(WEB_DATA, "sites_ffvl")
SHARDS = 32
CACHE_DIR = os.path.join(HERE, ".cache_ffvl")
TERRAINS_URL = "https://www.data.gouv.fr/api/1/datasets/r/4375c95d-cf26-4e71-b72d-2e09be5a0e36"
STRUCTURES_URL = ("https://www.data.gouv.fr/api/1/datasets/"
                  "structures-de-la-ffvl-federation-francaise-de-vol-libre/")
SHORT, LONG = 400, 1500
EMPTY = {"", "ras", "rien", "néant", "neant", "aucun", "aucune", "-", "non", "0"}


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "balise-watch.app"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read()


def cached(name: str, fetch) -> list:
    path = os.path.join(CACHE_DIR, name)
    os.makedirs(CACHE_DIR, exist_ok=True)
    try:
        data = fetch()
        rows = json.loads(data)
        if not isinstance(rows, list) or len(rows) < 100:
            raise ValueError("réponse suspecte")
        with open(path, "wb") as f:
            f.write(data)
        return rows
    except Exception as e:
        print(f"⚠️  {name} indisponible ({e}) — cache local", file=sys.stderr)
        with open(path, "rb") as f:
            return json.load(f)


def structures_bytes() -> bytes:
    meta = json.loads(get(STRUCTURES_URL))
    url = next(r["url"] for r in meta["resources"] if r["url"].endswith(".json"))
    return get(url)


def txt(s, cap: int = SHORT) -> str:
    """Texte libre FFVL : retours à la ligne GARDÉS (la fiche les rend en
    `pre-line`), espaces normalisés, valeurs vides de sens écartées."""
    s = str(s or "").replace("\r\n", "\n").replace("\r", "\n")
    s = "\n".join(re.sub(r"[ \t]+", " ", l).strip() for l in s.split("\n"))
    s = re.sub(r"\n{3,}", "\n\n", s).strip(" \n/")
    if s.lower() in EMPTY:
        return ""
    return s if len(s) <= cap else s[: cap - 1].rstrip() + "…"


def pretty(name: str) -> str:
    name = re.sub(r"\s+", " ", (name or "").strip())
    if not name or name != name.upper():
        return name
    small = {"de", "du", "des", "la", "le", "les", "et", "en", "sur", "d", "l", "à", "au", "aux"}
    out = []
    for i, w in enumerate(re.split(r"(\s+|-|')", name.lower())):
        if not w or w.isspace() or w in "-'":
            out.append(w)
        else:
            out.append(w if (i > 0 and w in small) else w[:1].upper() + w[1:])
    return "".join(out)


def url(s) -> str:
    s = str(s or "").strip()
    if not s:
        return ""
    if not re.match(r"^https?://", s, re.I):
        s = "https://" + s
    return s if re.match(r"^https?://[^\s/$.?#].[^\s]*$", s, re.I) else ""


def fiche(t: dict, stru: dict) -> dict:
    d: dict = {}

    def put(k, v):
        if v not in ("", None, [], {}):
            d[k] = v

    put("r", txt(t.get("restrictions")))
    put("a", txt(t.get("alert_msg")))
    put("w", txt(t.get("warnings"), LONG))
    put("acc", txt(t.get("access_description"), LONG))
    walk = t.get("walking_time_from_parking_minutes")
    # 0 est la valeur par défaut du formulaire FFVL, pas « parking au
    # déco » (Montmin : parking au déco ET 0, mais aussi des sites à
    # 1 h de marche à 0) — on ne l'affiche pas.
    if isinstance(walk, (int, float)) and walk > 0:
        put("walk", int(walk))
    put("hike", txt(t.get("hike_and_fly_description")))
    put("desc", txt(t.get("description"), LONG))
    put("ideal", txt(t.get("ideal_conditions_description"), LONG))
    put("rules", txt(t.get("flying_rules_description"), LONG))
    put("env", txt(t.get("environmental_description")))
    put("tour", txt(t.get("tourist_info")))
    put("esc", txt(t.get("emergency_access_text")).replace(";", ", "))
    put("emo", txt(t.get("emergency_services_text")).replace(";", ", "))
    xp = str(t.get("terrain_experience_conseillee") or "").lower()
    m = re.match(r"^ippi\s*(\d)$", xp)
    if m:
        put("xp", int(m.group(1)))
    put("use", txt(t.get("possible_usages_text")).replace(";", ", "))
    put("conv", str(t.get("convention_type") or ""))
    s = stru.get(t.get("terrain_structure_id"))
    if s:
        club = {"n": pretty(s.get("STRU_NOM") or ""), "t": str(s.get("TYPE") or "")}
        u = url(s.get("STRU_URL"))
        if u:
            club["u"] = u
        if club["n"]:
            d["club"] = club
    put("maj", str(t.get("last_modification_datetime") or "")[:10])
    return d


def main() -> None:
    with open(DECOS) as f:
        suids = {d[8] for d in json.load(f) if len(d) > 8 and d[8] is not None}
    terrains = cached("terrains.json", lambda: get(TERRAINS_URL))
    structures = cached("structures.json", structures_bytes)
    stru = {s.get("STRU_ID"): s for s in structures}
    shards: list[dict] = [{} for _ in range(SHARDS)]
    n = clubs = 0
    for t in terrains:
        sid = t.get("suid")
        if sid not in suids:
            continue
        d = fiche(t, stru)
        if d:
            shards[sid % SHARDS][str(sid)] = d
            n += 1
            clubs += "club" in d
    os.makedirs(OUT_DIR, exist_ok=True)
    total = 0
    for i, sh in enumerate(shards):
        p = os.path.join(OUT_DIR, f"{i}.json")
        with open(p, "w") as f:
            json.dump(sh, f, separators=(",", ":"), ensure_ascii=False)
        total += os.path.getsize(p)
    print(f"{n} terrains ({clubs} avec club) → {OUT_DIR} "
          f"({SHARDS} paquets, {total / 1024:.0f} Ko en tout)", file=sys.stderr)
    missing = len(suids) - n
    if missing:
        print(f"ℹ️  {missing} suid de decos.json sans fiche FFVL ce jour", file=sys.stderr)


if __name__ == "__main__":
    main()
