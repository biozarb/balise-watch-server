#!/usr/bin/env python3
"""test_rafales.py — banc du lot RAFALES (09/12/2026).

Deux étages, comme `test_melange.py` : l'arithmétique (`scoring.pair_gust`,
`scoring.gust_error`) puis la chaîne (`score.daily_rows`), sur des lignes
de la forme EXACTE que `collect.py` écrit. Aucun réseau, aucune base.

    python3 test_rafales.py
"""
from __future__ import annotations

import os
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scoring as S      # noqa: E402
import score as J        # noqa: E402

OK = KO = 0


def check(label: str, cond: bool, detail: str = ""):
    global OK, KO
    if cond:
        OK += 1
    else:
        KO += 1
        print(f"  ✗ {label} {detail}")


def proche(a, b, tol=1e-6):
    return a is not None and b is not None and abs(a - b) <= tol


H = 3600 * 1000
MIN = 60 * 1000


def releves(debut_ms, fin_ms, pas_min, rafale):
    """Un relevé toutes les `pas_min` minutes sur ]debut ; fin], rafale = fonction(t)."""
    out, t = [], debut_ms + pas_min * MIN
    while t <= fin_ms:
        out.append((t, rafale(t)))
        t += pas_min * MIN
    return out


def test_fenetre_retrograde():
    print("── la fenêtre est ]H − 1 h ; H], pas ±20 min ──")
    T = 100 * H
    # une rafale de 50 à H − 45 min : DANS l'heure écoulée, HORS de ±20 min
    obs = releves(T - H, T, 4, lambda t: 50.0 if t == T - 44 * MIN else 10.0)
    p = S.pair_gust([T], [30.0], obs)
    check("l'heure est appariée", len(p) == 1)
    check("le maximum de l'heure écoulée est vu (50)", p and p[0].obs == 50.0, str(p))
    # une rafale de 80 à H + 10 min : dans ±20 min, HORS de l'heure écoulée
    obs2 = obs + [(T + 10 * MIN, 80.0)]
    p2 = S.pair_gust([T], [30.0], obs2)
    check("un relevé d'après H n'entre pas", p2 and p2[0].obs == 50.0, str(p2))
    # le relevé pile à H − 1 h appartient à l'heure d'AVANT (intervalle semi-ouvert)
    obs3 = obs + [(T - H, 99.0)]
    p3 = S.pair_gust([T], [30.0], obs3)
    check("le bord gauche est exclu", p3 and p3[0].obs == 50.0, str(p3))
    p4 = S.pair_gust([T - H, T], [30.0, 30.0],
                     releves(T - 2 * H, T - H, 4, lambda t: 10.0) + obs3)
    check("…et compté dans l'heure d'avant", len(p4) == 2 and p4[0].obs == 99.0, str(p4))
    check("deux heures consécutives ne partagent aucun relevé",
          len(p4) == 2 and p4[0].n_obs + p4[1].n_obs == 15 + 1 + 15,
          str([(x.n_obs) for x in p4]))


def test_couverture():
    print("── une heure mal regardée n'est pas notée ──")
    T = 200 * H
    plein4 = releves(T - H, T, 4, lambda t: 20.0)
    plein10 = releves(T - H, T, 10, lambda t: 20.0)
    check("réseau à 4 min : notée", len(S.pair_gust([T], [25.0], plein4)) == 1)
    check("réseau à 10 min : notée AUSSI (le critère est un trou, pas un compte)",
          len(S.pair_gust([T], [25.0], plein10)) == 1)
    trou_milieu = [r for r in plein4 if not (T - 40 * MIN < r[0] <= T - 16 * MIN)]
    check("trou de 24 min au milieu : absente", S.pair_gust([T], [25.0], trou_milieu) == [])
    trou_debut = [r for r in plein4 if r[0] > T - 36 * MIN]
    check("la balise s'est réveillée à H − 36 min : absente",
          S.pair_gust([T], [25.0], trou_debut) == [])
    trou_fin = [r for r in plein4 if r[0] <= T - 24 * MIN]
    check("la balise s'est tue à H − 24 min : absente",
          S.pair_gust([T], [25.0], trou_fin) == [])
    check("deux relevés seulement : absente",
          S.pair_gust([T], [25.0], [(T - 40 * MIN, 20.0), (T - 20 * MIN, 20.0)]) == [])
    sans = [(t, None) for t, _ in plein4]
    check("réseau sans rafale (None partout) : aucune paire",
          S.pair_gust([T], [25.0], sans) == [])
    check("prévision sans rafale : aucune paire",
          S.pair_gust([T], [None], plein4) == [] and S.pair_gust([T], None, plein4) == [])


def test_erreur_et_contingence():
    print("── erreur, biais signé, table de contingence ──")
    P = [S.GustPair(1, 40.0, 35.0, 15),   # annoncée, atteinte
         S.GustPair(2, 32.0, 20.0, 15),   # annoncée, pas atteinte
         S.GustPair(3, 10.0, 31.0, 15),   # atteinte, pas annoncée
         S.GustPair(4, 12.0, 14.0, 15),   # rien
         S.GustPair(5, 30.0, 30.0, 15)]   # pile au seuil des deux côtés : atteinte
    e = S.gust_error(P)
    check("n", e.n == 5)
    check("erreur absolue moyenne", proche(e.mae, (5 + 12 + 21 + 2 + 0) / 5), str(e.mae))
    check("biais signé (prévu − observé)", proche(e.bias, (5 + 12 - 21 - 2 + 0) / 5), str(e.bias))
    check("détectées", e.hit == 2, str(e))
    check("fausses alertes", e.false_alarm == 1, str(e))
    check("manquées", e.miss == 1, str(e))
    v = S.gust_error([])
    check("journée vide : None, pas 0", v.n == 0 and v.mae is None and v.bias is None)


# ── la chaîne ────────────────────────────────────────────────────────

DAY = datetime(2026, 11, 20)
T0 = int(DAY.replace(tzinfo=J.timezone.utc).timestamp())


def _obs(sid, jour_t0, vent, rafale, pas_min=4, source="pioupiou", avec_rafale=True):
    t = list(range(jour_t0 - 40 * 60, jour_t0 + 86400 + 40 * 60, pas_min * 60))
    return {"station_id": sid, "source": source, "lat": 45.0, "lon": 6.0, "t": t,
            "speed": [vent(x) for x in t],
            "gust": [rafale(x) if avec_rafale else None for x in t],
            "dir": [200.0] * len(t)}


def _fcst(sid, modele, t0, vent, rafale, source="pioupiou", **plus):
    r = {"station_id": sid, "source": source, "lat": 45.0, "lon": 6.0, "model": modele,
         "fetched_at": datetime.fromtimestamp(t0 + 3 * 3600, J.timezone.utc).isoformat(),
         "t0": t0, "step_s": 3600,
         "speed": [vent(t0 + i * 3600) for i in range(72)],
         "dir": [200.0] * 72}
    if rafale is not None:
        r["gust"] = [rafale(t0 + i * 3600) for i in range(72)]
    r.update(plus)
    return r


def test_chaine():
    print("── score.daily_rows : six colonnes, et rien d'autre ne bouge ──")
    vent = lambda t: 12.0 + 4.0 * ((t // 3600) % 5)                    # noqa: E731
    # rafale observée : 25, sauf UNE pointe à 45 entre 13:00 et 14:00 (à 13:16)
    pointe = T0 + 13 * 3600 + 16 * 60
    raf_obs = lambda t: 45.0 if t == pointe else 25.0                  # noqa: E731
    obs_j = [_obs("1", T0, vent, raf_obs), _obs("2", T0, vent, raf_obs, avec_rafale=False),
             _obs("3", T0, vent, raf_obs, pas_min=10)]
    obs_v = [_obs("1", T0 - 86400, vent, lambda t: 25.0)]
    # modèle A : 28 partout, 50 à 14:00 → la pointe est annoncée à l'heure qui la contient
    raf_a = lambda t: 50.0 if t == T0 + 14 * 3600 else 28.0            # noqa: E731
    # modèle B : 35 partout → 24 fausses alertes moins l'heure de la pointe
    raf_b = lambda t: 35.0                                             # noqa: E731
    snap = {0: [_fcst("1", "modele_a", T0, vent, raf_a),
                _fcst("1", "modele_b", T0, vent, raf_b),
                _fcst("1", "modele_sans_rafale", T0, vent, None),
                _fcst("1", "melange", T0, vent, raf_a, synthese=True),
                _fcst("2", "modele_a", T0, vent, raf_a),
                _fcst("3", "modele_a", T0, vent, raf_a)]}
    rows, _ = J.daily_rows(DAY, snap, obs_j, obs_v, utc_offset_s=3600)
    R = {(r["station_id"], r["model"]): r for r in rows}
    a = R.get(("1", "modele_a"))
    check("la ligne existe", a is not None)
    if not a:
        return
    check("24 heures notées en rafale (00:00 se lit dans la veille)",
          a["gust_n_hours"] == 24, str(a["gust_n_hours"]))
    # 23 heures à |28 − 25| = 3, une à |50 − 45| = 5
    check("erreur moyenne", proche(a["gust_mae"], (23 * 3 + 5) / 24, 1e-3), str(a["gust_mae"]))
    check("biais positif", proche(a["gust_bias"], (23 * 3 + 5) / 24, 1e-3), str(a["gust_bias"]))
    check("la pointe est détectée, à la bonne heure",
          (a["gust_hit"], a["gust_false_alarm"], a["gust_miss"]) == (1, 0, 0),
          str((a["gust_hit"], a["gust_false_alarm"], a["gust_miss"])))
    b = R[("1", "modele_b")]
    check("modèle qui crie tout le temps : 1 détectée, 23 fausses alertes",
          (b["gust_hit"], b["gust_false_alarm"], b["gust_miss"]) == (1, 23, 0),
          str((b["gust_hit"], b["gust_false_alarm"], b["gust_miss"])))
    check("le vent moyen ne dépend pas de la rafale (mêmes err_vec_med)",
          a["err_vec_med"] == b["err_vec_med"] == R[("1", "modele_sans_rafale")]["err_vec_med"])
    s = R[("1", "modele_sans_rafale")]
    check("flux sans rafale : la ligne de VENT existe et les six colonnes sont None",
          all(s[k] is None for k in ("gust_n_hours", "gust_mae", "gust_bias",
                                     "gust_hit", "gust_false_alarm", "gust_miss")))
    m = R[("1", "melange")]
    check("ligne de synthèse : notée en rafale elle aussi (lot GLOUTON)",
          m["gust_n_hours"] == 24)
    sr = a[J.CLE_RAFALE]
    check("les sommes de la pente : [Σof, Σff, n]",
          sr[2] == 24 and proche(sr[0], 23 * 25 * 28 + 45 * 50, 1e-2)
          and proche(sr[1], 23 * 28 * 28 + 50 * 50, 1e-2), str(sr))
    check("sans rafale : la clé existe et vaut None", J.CLE_RAFALE in s and s[J.CLE_RAFALE] is None)
    o = R[("2", "modele_a")]
    check("balise sans rafale : None, pas 0 fausse alerte",
          o["gust_n_hours"] is None and o["gust_false_alarm"] is None)
    d = R[("3", "modele_a")]
    # ⓘ 24 et pas 23, sans la veille : le fichier `obs/` du jour déborde de
    # 40 min, donc ]23:00 ; 00:00] y trouve 23:20 … 00:00 — trou de 20 min
    # pile au bord, qui n'est PAS « plus de 20 min ».
    check("balise à 10 min : notée sur 24 h",
          d["gust_n_hours"] == 24, str(d["gust_n_hours"]))
    base = J._SQL_PAR_COLONNE["model_verif_daily"]
    check("les six colonnes nomment leur .sql",
          all("lot_rafales" in base.get(k, "") for k in
              ("gust_n_hours", "gust_mae", "gust_bias", "gust_hit",
               "gust_false_alarm", "gust_miss")))

    # le décalage d'une heure : la même prévision lue avec une fenêtre CENTRÉE
    # aurait manqué la pointe de 13:16 à l'heure 14:00 (13:40-14:20).
    centree = [x for x in S.pair_series([(T0 + 14 * 3600) * 1000], [50.0], None,
                                        [S.ObsSample(t * 1000, g, None)
                                         for t, g in zip(obs_j[0]["t"], obs_j[0]["gust"])])]
    check("témoin : ±20 min ne voit pas la pointe (c'est pourquoi la fenêtre diffère)",
          centree and centree[0].obs_speed == 25.0, str(centree))


def test_vent_fort():
    print("── garde-fou anti-lissage : les heures où l'OBSERVÉ est fort ──")
    P = lambda f, o: S.VerifPair(0, f, 200.0, o, 200.0, 10)            # noqa: E731
    calme = [P(8.0, 9.0)] * 10
    v = S.vent_fort(calme)
    check("journée calme : n = 0, None", v.n == 0 and v.err is None and v.bias is None)
    jour = calme + [P(15.0, 30.0), P(22.0, 20.0), P(40.0, 19.9)]
    v = S.vent_fort(jour)
    check("seules les heures OBSERVÉES ≥ 20 comptent (pas le prévu à 40)", v.n == 2, str(v))
    check("biais signé", proche(v.bias, (-15 + 2) / 2), str(v.bias))
    check("erreur", proche(v.err, (15 + 2) / 2, 1e-6), str(v.err))
    # un « lisseur » : bat le franc en erreur moyenne, perd sur le vent fort
    obs = [5.0] * 20 + [30.0] * 4
    franc = [P(o + (6 if o < 20 else -6), o) for o in obs]
    lisse = [P(8.0 if o < 20 else 14.0, o) for o in obs]
    em = lambda ps: sum(S.pair_error(p)[0] for p in ps) / len(ps)      # noqa: E731
    check("le lisseur gagne en erreur moyenne…", em(lisse) < em(franc))
    check("…et le garde-fou le voit perdre sur le vent fort",
          S.vent_fort(lisse).err > S.vent_fort(franc).err
          and S.vent_fort(lisse).bias < S.vent_fort(franc).bias)
    # chaîne : les colonnes sortent, 0 un jour sans vent fort
    vent = lambda t: 12.0 + 4.0 * ((t // 3600) % 5)                    # noqa: E731  (12…28)
    snap = {0: [_fcst("1", "m", T0, lambda t: 10.0, None),
                _fcst("9", "m", T0, lambda t: 10.0, None)]}
    obs_j = [_obs("1", T0, vent, lambda t: None), _obs("9", T0, lambda t: 6.0, lambda t: None)]
    rows, _ = J.daily_rows(DAY, snap, obs_j, [], utc_offset_s=3600)
    R = {r["station_id"]: r for r in rows}
    check("jour venté : des heures fortes, biais négatif",
          R["1"]["fort_n_hours"] > 0 and R["1"]["fort_bias"] < -10, str(R["1"]["fort_n_hours"]))
    check("jour calme : 0 et None", R["9"]["fort_n_hours"] == 0 and R["9"]["fort_err"] is None)
    check("sans antécédent de biais : colonnes corrigées à None",
          R["1"]["fort_err_corr_fin"] is None)
    base = J._SQL_PAR_COLONNE["model_verif_daily"]
    check("les cinq colonnes nomment leur .sql",
          all("garde_fou" in base.get(k, "") for k in
              ("fort_n_hours", "fort_err", "fort_bias",
               "fort_err_corr_fin", "fort_bias_corr_fin")))


def main() -> int:
    for fn in (test_fenetre_retrograde, test_couverture,
               test_erreur_et_contingence, test_chaine, test_vent_fort):
        fn()
    print(f"\n{OK} assertions vertes, {KO} rouges")
    return 1 if KO else 0


if __name__ == "__main__":
    sys.exit(main())
