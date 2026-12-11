#!/usr/bin/env python3
"""glouton.py — le mélange CORRIGÉ, servi aux balises (lot GLOUTON, 09/12/2026).

Décision de Yann du 09/12 : AGRUME doit « se nourrir » des modèles qui ont
raison à chaque endroit. La notation le fait déjà depuis le lot L19 (série
`bw_mix`, poids = 1/MSE récente par balise, puis biais fin par secteur et
tranche horaire) — mais seulement APRÈS COUP, pour la noter. Ce fichier
fait la même chose VERS L'AVANT : il prend la collecte de la nuit (les
72 heures à venir de chaque modèle à chaque balise), lui applique les
poids et les pentes appris jusqu'à hier, et publie une prévision de vent
à 10 m par balise.

⛔ CE QUI EST SERVI EST LE MÉLANGE CORRIGÉ, JAMAIS LE MÉLANGE BRUT. Mesuré
le 09/12 (38 j, Pioupiou, 333 000 h) : le mélange brut bat AROME HD en
erreur moyenne (5,93 contre 6,54 km/h) en partie parce qu'il LISSE — sa
variabilité tombe à 0,76× celle de l'observé, et en vallée il ne voit plus
que 4 % des heures à 25 km/h. Corrigé par balise, il ne lisse plus (0,92×)
et gagne partout (5,54 ; 61 % de détection contre 27 %). Une journée pour
laquelle la balise n'a NI poids NI pente sort donc à `null`, et l'écran
garde AGRUME tel quel. Pas de repli sur une moyenne uniforme.

⛔ AUCUNE FUITE : les poids et les pentes viennent du cache de rejeu des
jours STRICTEMENT antérieurs à la journée servie (`prior_poids`,
`prior_biais`, `prior_biais_fin` de `score.py` — les fonctions mêmes de la
notation, pas une copie). La série servie est donc exactement celle que
la notation note ensuite sous `bw_mix` / `err_vec_med_corr_fin`.

ⓘ Balises seulement. Entre deux balises il n'y a ni poids ni pente : la
grille 3D d'AGRUME n'est pas touchée.

ⓘ TOUS LES RÉSEAUX depuis le 11/12/2026 (feu vert de Yann). Hors
Pioupiou, le mélange n'a que le groupe réduit (flux `fcstreduit/`).
Sonde du 11/12 sur les Pioupiou, où les deux se comparent : ce groupe,
corrigé par balise, fait 5,58 km/h contre 5,40 avec les neuf modèles et
6,54 pour AROME HD brut.
⚠️ `fcstreduit/` du jour est écrit vers 06:09 locale, la notation finit
vers 06:20 : 14 minutes de marge seulement. DEUX DÉFENSES (11/12) :
  1. `attendre_reduit` : la publication attend la collecte réduite,
     20 minutes au plus (le run a ~56 min sous son chien de garde) ;
  2. si elle n'est toujours pas là, `reporter` garde pour UN jour les
     balises du fichier de la veille absentes du nouveau (leurs séries
     couvrent 72 h), marquées `reporte: 1`. Jamais deux jours de suite.

Usage (à la main) :
    python3 glouton.py --dry-run          # tout calculer, ne rien publier
Chaque nuit, `score.py` l'appelle après avoir publié les scores, sous un
`try` : un échec ici ne fait jamais échouer la notation.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import biais_fin as BF   # noqa: E402
import melange as MX     # noqa: E402
import scoring as S      # noqa: E402

CLE = "agrume_glouton.json"

#: Attente maximale de la collecte réduite, et pas de l'attente.
ATTENTE_REDUIT_S = 20 * 60
ATTENTE_PAS_S = 30


def reduit_present(J, root, st, jour0) -> bool | None:
    """La collecte réduite de `jour0` est-elle écrite ? `None` = on ne
    sait pas le dire (module sans `fcst_reduit_key`) : on n'attend pas."""
    cle_de = getattr(J, "fcst_reduit_key", None)
    if cle_de is None:
        return None
    cle = cle_de(jour0)
    # ⚠️ Le témoin `.r2ok`, pas le fichier : il est posé APRÈS l'écriture.
    if root is not None and (pathlib.Path(root) / (cle + ".r2ok")).exists():
        return True
    try:
        return bool(st is not None and hasattr(st, "exists") and st.exists(cle))
    except Exception:                                   # réseau : « pas encore »
        return False


def attendre_reduit(J, root, st, jour0, max_s=ATTENTE_REDUIT_S, pas_s=ATTENTE_PAS_S,
                    dormir=None) -> bool:
    """Attend la collecte réduite, `max_s` au plus. Rend si elle est là."""
    import time
    dormir = dormir or time.sleep
    attendu = 0
    while True:
        etat = reduit_present(J, root, st, jour0)
        if etat is None or etat:
            if attendu:
                print(f"  glouton : collecte réduite arrivée après {attendu} s d'attente")
            return True
        if attendu >= max_s:
            print(f"  ⚠️ glouton : collecte réduite toujours absente après {attendu} s",
                  file=sys.stderr)
            return False
        dormir(pas_s)
        attendu += pas_s


def reporter(doc: dict, ancien, jour0: datetime) -> int:
    """Garde pour UN jour les balises du fichier de la veille absentes du
    nouveau. Rend leur nombre. Ne reporte ni un fichier plus vieux que la
    veille, ni une balise déjà reportée."""
    if not isinstance(ancien, dict) or ancien.get("version") != doc.get("version"):
        return 0
    if ancien.get("emis") != (jour0 - timedelta(days=1)).strftime("%Y-%m-%d"):
        return 0
    n = 0
    for unit, s in (ancien.get("stations") or {}).items():
        if unit in doc["stations"] or s.get("reporte"):
            continue
        doc["stations"][unit] = dict(s, reporte=1)
        n += 1
    return n
VERSION = 1
DAY_S = 86400


def serie_balise(lignes: list[dict], unit: str, jour0_s: int,
                 lead_by_offset: dict[int, int], poids: dict,
                 prior_s2: dict, prior_fin: dict, utc_offset_s: int,
                 prior_raf: dict | None = None) -> dict | None:
    """La série servie d'UNE balise, ou `None` si aucune heure ne sort.

    `lignes` : les lignes de la collecte du jour pour cette balise.
    Chaque journée à venir (offset 0, 1, 2) prend les poids et les pentes
    de SA classe d'échéance (+6, +24, +48 h), exactement comme la notation.
    """
    par_t: dict[int, tuple[float, float | None]] = {}
    raf_t: dict[int, float] = {}
    jours: list[dict] = []
    for offset, lead in sorted(lead_by_offset.items()):
        p = poids.get((unit, lead))
        if p is None:
            continue
        mix = MX.melanger(MX.membres(lignes, lead), p)
        if mix is None:
            continue
        debut = jour0_s + offset * DAY_S
        paires = []
        for i, sp in enumerate(mix["speed"]):
            t = mix["t0"] + i * mix["step_s"]
            if debut <= t < debut + DAY_S and S._finite(sp):
                paires.append(S.VerifPair(t * 1000, float(sp), mix["dir"][i],
                                          0.0, None, 0))
        if not paires:
            continue
        s2 = prior_s2.get((unit, MX.MODEL_MIX, lead))
        pente_s2, cap_s2 = (s2[0], s2[1]) if s2 else (None, None)
        pf = prior_fin.get((unit, MX.MODEL_MIX, lead))
        if pf is None and pente_s2 is None:
            continue                      # ⛔ jamais le mélange brut
        corr, compte, _ = BF.appliquer(paires, pf, pente_s2, cap_s2, utc_offset_s)
        niveau = BF.niveau_dominant(compte)
        if niveau is None:
            continue
        for c in corr:
            par_t[c.t // 1000] = (round(c.fcst_speed, 1),
                                  None if c.fcst_dir is None else round(c.fcst_dir))
        # ── la rafale : celle du mélange × la pente de site de la balise.
        # ⛔ Même règle que le vent : sans pente, PAS de rafale (jamais
        # le mélange brut). Sonde du 09/12 (356 000 h, +6 h) : mélange +
        # pente 5,41 km/h d'erreur et 19 % de fausses alertes à 30 km/h,
        # contre 7,68 et 35 % pour AROME HD, à détection égale (77 / 78 %).
        # ⓘ Une rafale n'est jamais sous le vent moyen : si la correction
        # les croise, la rafale prend la valeur du vent moyen.
        n_raf = 0
        pr = (prior_raf or {}).get((unit, MX.MODEL_MIX, lead))
        if pr is not None:
            for i, g in enumerate(mix["gust"]):
                t = mix["t0"] + i * mix["step_s"]
                if t in par_t and debut <= t < debut + DAY_S and S._finite(g):
                    raf_t[t] = round(max(float(g) * pr[0], par_t[t][0]), 1)
                    n_raf += 1
        jours.append({"offset": offset, "lead_h": lead, "niveau": niveau,
                      "n_membres": mix["mix_n"], "n_heures": len(corr),
                      "n_rafales": n_raf})
    if not par_t:
        return None
    t0, t_fin = min(par_t), max(par_t)
    n = (t_fin - t0) // MX.MIX_STEP_S + 1
    speed = [None] * n
    direction = [None] * n
    for t, (sp, di) in par_t.items():
        i = (t - t0) // MX.MIX_STEP_S
        speed[i], direction[i] = sp, di
    out = {"t0": t0, "speed": speed, "dir": direction, "jours": jours}
    if raf_t:
        out["gust"] = [raf_t.get(t0 + i * MX.MIX_STEP_S) for i in range(n)]
    return out


def produire(rows: list[dict], jour0: datetime, lead_by_offset: dict[int, int],
             poids: dict, prior_s2: dict, prior_fin: dict,
             utc_offset_s: int, sources=None,
             prior_raf: dict | None = None) -> dict:
    """Le document publié. Pure : aucune lecture, aucune écriture."""
    jour0_s = int(jour0.replace(tzinfo=timezone.utc).timestamp())
    par_unite: dict[str, list[dict]] = {}
    for r in rows:
        if sources is None or r.get("source") in sources:
            par_unite.setdefault(MX.unite(r), []).append(r)
    stations: dict[str, dict] = {}
    for unit, lignes in sorted(par_unite.items()):
        s = serie_balise(lignes, unit, jour0_s, lead_by_offset, poids,
                         prior_s2, prior_fin, utc_offset_s, prior_raf)
        if s is None:
            continue
        s["lat"], s["lon"] = lignes[0].get("lat"), lignes[0].get("lon")
        stations[unit] = s
    return {"version": VERSION,
            "emis": jour0.strftime("%Y-%m-%d"),
            "step_s": MX.MIX_STEP_S,
            "n_balises_vues": len(par_unite),
            "stations": stations}


def publier(J, root: pathlib.Path, st, jour0: datetime, naiss, utc_offset_s: int,
            dry_run: bool = False, dormir=None) -> dict:
    """Lit la collecte de `jour0`, bâtit les antécédents, publie. `J` est le
    module `score` (passé par l'appelant : quand `score.py` est le
    programme, `import score` en chargerait une SECONDE copie)."""
    reduit_la = dry_run or attendre_reduit(J, root, st, jour0, dormir=dormir)
    rows, bilan = J.snapshot_rows_et_bilan(root, jour0, st)
    if not rows:
        print(f"  ⓘ glouton : aucune collecte pour {jour0:%Y-%m-%d} — rien publié")
        return {}
    doc = produire(rows, jour0, J.LEAD_BY_OFFSET,
                   J.prior_poids(root, jour0, naiss=naiss),
                   J.prior_biais(root, jour0, naiss=naiss),
                   J.prior_biais_fin(root, jour0, naiss=naiss),
                   utc_offset_s,
                   prior_raf=J.prior_rafale(root, jour0, naiss=naiss))
    doc["as_of"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if not reduit_la and st is not None and hasattr(st, "get"):
        try:
            brut = st.get(CLE)
            k = reporter(doc, json.loads(brut) if brut else None, jour0)
            print(f"  ⚠️ glouton : {k} balise(s) reportée(s) du fichier de la veille")
        except Exception as e:                          # jamais bloquant
            print(f"  ⚠️ glouton : report impossible ({e})", file=sys.stderr)
    n = len(doc["stations"])
    heures = sum(sum(j["n_heures"] for j in s["jours"]) for s in doc["stations"].values())
    par_jour = {o: sum(1 for s in doc["stations"].values()
                       if any(j["offset"] == o for j in s["jours"]))
                for o in J.LEAD_BY_OFFSET}
    print(f"  glouton : {n}/{doc['n_balises_vues']} balise(s) servie(s), {heures} heure(s) — "
          + ", ".join(f"J+{o} : {k}" for o, k in sorted(par_jour.items()))
          + f" — rafales : {sum(1 for s in doc['stations'].values() if 'gust' in s)} balise(s)")
    if n == 0:
        # ⛔ On ne remplace pas un fichier servi par un fichier vide : l'écran
        # lit `emis`, voit qu'il est vieux, et se tait de lui-même.
        print("  ⛔ glouton : aucune balise servie — fichier précédent laissé en place",
              file=sys.stderr)
        return doc
    if dry_run or st is None:
        print("  ⓘ glouton : rien publié (--dry-run ou pas de stockage)")
        return doc
    body = json.dumps(doc, separators=(",", ":")).encode("utf-8")
    # Clé STABLE réécrite chaque nuit → cache court (cf. `score._publish`).
    cache = getattr(J, "CACHE_REECRIT", None)
    if cache is None:
        from storage import CACHE_REECRIT as cache     # type: ignore
    st.put(CLE, body, cache_control=cache)
    print(f"  → {CLE} publié ({len(body) / 1024:.0f} Ko)")
    return doc


def main() -> int:
    import score as J
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default="/var/lib/bw-model-verif")
    ap.add_argument("--day", default=None, help="jour de la collecte (défaut : aujourd'hui UTC)")
    ap.add_argument("--utc-offset-h", type=float, default=2.0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--ecrire", default=None, help="écrire aussi le document dans ce fichier")
    a = ap.parse_args()
    jour0 = (datetime.strptime(a.day, "%Y-%m-%d").replace(tzinfo=timezone.utc) if a.day
             else datetime.now(timezone.utc)).replace(hour=0, minute=0, second=0, microsecond=0)
    doc = publier(J, pathlib.Path(a.out), J._storage(), jour0, None,
                  int(a.utc_offset_h * 3600), dry_run=a.dry_run)
    if a.ecrire and doc:
        pathlib.Path(a.ecrire).write_text(json.dumps(doc, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
