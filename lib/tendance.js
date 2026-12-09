// ══════════════════════════════════════════════════════════════════════
//  lib/tendance.js — la Tendance J+0 → J+15 d'un point  (07/12/2026)
//                    Profil du jour, phase P4
//
//  Lit le JSON PUBLIC que l'Action `ensemble-resume.yml` publie après
//  chaque run (`ensemble-verif/tendance.py` → `ensemble/tendance/latest.json`,
//  seau des grilles), choisit la cellule 0,25° du point et rend les jours
//  à partir d'AUJOURD'HUI (Paris). Aucun calcul météo ici : le calcul est
//  dans tendance.py, bancé par test_tendance.py.
//
//  ⛔ RÈGLES (non négociables, cf. tendance.py) : le désaccord entre membres
//  (VENT seulement depuis le 07/12, décision de Yann) est un niveau RELATIF
//  (0/1/2), jamais « confiance » ni un % ; la pluie
//  est un FAIT (« jusqu'à X membres sur N ») ; aucune probabilité de
//  couvert ; `null` reste `null` (un zéro publié n'est pas une absence).
//
//  ⚠️ L'ARRONDI DE LA CELLULE EST CELUI DE PYTHON. `ensemble_resume.cellule_de`
//  fait `round(lat / 0,25) × 0,25`, et `round` de Python arrondit les
//  demis AU PAIR (45,125 → 45,00) quand `Math.round` arrondit vers le haut
//  (→ 45,25). Un déco posé pile sur une demi-maille tomberait dans une
//  cellule voisine, peut-être non archivée. D'où `arrondiPair`.
//
//  ⚠️ CE MODULE N'IMPORTE RIEN DU DÉPÔT WEB (cf. lib/piaf-eta.js).
// ══════════════════════════════════════════════════════════════════════

'use strict';

const PAS_DEG = 0.25;
/** Un jour vu par un seul pas (ex. la 360e heure, 1 h du matin) ne dit rien
 *  de la journée : il n'est pas rendu. 2 pas sur 4 = journée « partielle ». */
const PAS_MIN_JOUR = 2;

/** `round` de Python : demi au pair. */
function arrondiPair(x) {
  const f = Math.floor(x);
  const d = x - f;
  if (Math.abs(d - 0.5) < 1e-9) return f % 2 === 0 ? f : f + 1;
  return Math.round(x);
}

function celluleDe(lat, lon) {
  return [arrondiPair(lat / PAS_DEG) * PAS_DEG, arrondiPair(lon / PAS_DEG) * PAS_DEG];
}

function cleCellule(lat, lon) {
  const [a, b] = celluleDe(lat, lon);
  return `${a.toFixed(2)},${b.toFixed(2)}`;
}

function dansEmprise(lat, lon, e) {
  return lat >= e.lat_min && lat <= e.lat_max && lon >= e.lon_min && lon <= e.lon_max;
}

/** Date civile de Paris, « AAAA-MM-JJ ». */
function jourParis(date) {
  return new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Paris', year: 'numeric', month: '2-digit', day: '2-digit' }).format(date);
}

function ecartJours(a, b) {
  return Math.round((Date.parse(`${b}T00:00:00Z`) - Date.parse(`${a}T00:00:00Z`)) / 86400000);
}

/**
 * Réponse de GET /site-tendance pour (lat, lon), à l'instant `maintenant`.
 * `doc` : le JSON publié (ou null s'il n'a jamais été lu).
 * Rend { status, body }.
 */
function reponseTendance(doc, lat, lon, maintenant = new Date()) {
  if (!doc) return { status: 503, body: { disponible: false, raison: 'pas_encore_lue', message: 'tendance pas encore chargée par le serveur' } };
  if (!dansEmprise(lat, lon, doc.emprise)) {
    return { status: 200, body: { disponible: false, raison: 'hors_emprise', message: "point hors de l'emprise archivée (Pyrénées, Massif central, Jura, Alpes et pourtour)", emprise: doc.emprise } };
  }
  const cle = cleCellule(lat, lon);
  const lignes = doc.cellules[cle];
  if (!lignes) {
    return { status: 200, body: { disponible: false, raison: 'cellule_absente', message: "aucun site connu dans cette maille de 0,25° : elle n'est pas archivée", cellule: cle } };
  }
  const I = Object.fromEntries(doc.champs.map((k, i) => [k, i]));
  const auj = jourParis(maintenant);
  const jours = [];
  doc.jours.forEach((date, k) => {
    const l = lignes[k];
    if (!l || date < auj) return;
    const nPas = l[I.n_pas];
    if (!(nPas >= PAS_MIN_JOUR)) return;
    jours.push({
      date,
      j: ecartJours(auj, date),
      partiel: nPas < 4,
      t: { min: l[I.t_min], max: l[I.t_max] },
      vent: { moy: l[I.v_moy], p10: l[I.v_p10], p90: l[I.v_p90], max: l[I.v_max], desaccord: l[I.desaccord_v] },
      pluie: { membresMax: l[I.pluie_membres_max], sur: doc.membres, tranches: l[I.n_pas_pluie] },
      // Ajouts du 09/12 (schéma 3). `?? null` : un document de schéma 2
      // n'a pas ces champs, ils restent des trous, jamais des zéros.
      pression: { moy: l[I.p_moy] ?? null, p10: l[I.p_p10] ?? null, p90: l[I.p_p90] ?? null, desaccord: l[I.desaccord_p] ?? null },
      cielClair: { membres: l[I.clair_membres] ?? null, sur: doc.membres, heure: l[I.clair_heure] ?? null },
      flux: { dir: l[I.flux_dir] ?? null, kmh: l[I.flux_kmh] ?? null, membres: l[I.flux_membres] ?? null, sur: doc.membres },
      // Fiabilité ABSOLUE du jour (schéma 4, 09/12) : 0 bonne, 1 moyenne, 2 faible.
      fiabilite: l[I.fiab] ?? null,
    });
  });
  const initMs = Date.parse(doc.init);
  return {
    status: 200,
    body: {
      disponible: jours.length > 0,
      ...(jours.length ? {} : { raison: 'run_trop_ancien', message: 'le dernier run lu ne couvre plus aucun jour à venir' }),
      source: doc.source, membres: doc.membres, attribution: doc.attribution,
      init: doc.init, ageH: Math.round((maintenant.getTime() - initMs) / 360000) / 10,
      cellule: cle, jours,
    },
  };
}

module.exports = { arrondiPair, celluleDe, cleCellule, dansEmprise, jourParis, reponseTendance, PAS_MIN_JOUR };
