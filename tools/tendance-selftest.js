// Auto-test hors ligne de `lib/tendance.js` (aucun réseau).
//
//   node tools/tendance-selftest.js
//
// Ce qu'il protège :
//  1. l'arrondi de cellule est celui de Python (demi au pair), sinon un
//     déco pile sur une demi-maille lirait la cellule voisine ;
//  2. hors emprise / maille non archivée / tendance non chargée : une
//     réponse EXPLICITE, jamais des jours remplis de zéros ;
//  3. les jours passés (Paris) ne sont pas rendus, un jour vu par un seul
//     pas non plus, J se compte depuis aujourd'hui à Paris ;
//  4. `null` reste `null`.

const T = require('../lib/tendance');

let failures = 0;
function check(label, ok, detail) {
  if (ok) console.log(`ok  ${label}`);
  else { failures++; console.log(`KO  ${label}${detail !== undefined ? '  ' + JSON.stringify(detail) : ''}`); }
}

// 1. Arrondi
check('arrondiPair(180,5) = 180 (comme Python)', T.arrondiPair(180.5) === 180);
check('arrondiPair(181,5) = 182', T.arrondiPair(181.5) === 182);
check('arrondiPair(180,4) = 180', T.arrondiPair(180.4) === 180);
check('arrondiPair(-0,5) = 0 (Python : round(-0.5) = 0)', T.arrondiPair(-0.5) === 0);
check('cellule de 45,125 → 45,00 (et non 45,25)', T.cleCellule(45.125, 6.74) === '45.00,6.75', T.cleCellule(45.125, 6.74));
check('Aussois 45,226 / 6,741 → 45.25,6.75', T.cleCellule(45.226, 6.741) === '45.25,6.75');

// Document synthétique
const champs = ['t_min', 't_max', 'v_moy', 'v_p10', 'v_p90', 'v_max', 'desaccord_v', 'pluie_membres_max', 'n_pas', 'n_pas_pluie', 'p_moy', 'p_p10', 'p_p90', 'desaccord_p', 'clair_membres', 'clair_heure', 'flux_dir', 'flux_kmh', 'flux_membres', 'fiab'];
const doc = {
  source: 'AIFS ENS, ECMWF', membres: 51, attribution: 'test', init: '2026-12-07T00:00:00Z',
  emprise: { lat_min: 41, lat_max: 48.5, lon_min: -2.5, lon_max: 15.5 }, champs,
  jours: ['2026-12-06', '2026-12-07', '2026-12-08', '2026-12-09'],
  cellules: {
    '45.25,6.75': [
      [1, 0, 2, 5, 9, 0, 0, 0, 4, 4],
      [-8.6, -2.6, 1, 1, 2, 4, 0, 0, 4, 4, 1026, 1025, 1027, null, 15, 13, 320, 72, 51, 0],
      [null, null, null, null, null, null, null, null, 2, 0],
      [-3, -3, 6, 1, 12, 12, 1, null, 1, 0],
    ],
  },
};
const midi = new Date('2026-12-07T11:00:00Z');

// 2. Réponses explicites
let r = T.reponseTendance(null, 45.2, 6.7, midi);
check('tendance non chargée → 503 explicite', r.status === 503 && r.body.disponible === false && r.body.raison === 'pas_encore_lue');
r = T.reponseTendance(doc, -21.3, 165.5, midi);
check('Nouvelle-Calédonie → hors_emprise, sans jours', r.status === 200 && r.body.raison === 'hors_emprise' && !('jours' in r.body));
r = T.reponseTendance(doc, 44.0, 0.0, midi);
check('maille sans site → cellule_absente', r.body.raison === 'cellule_absente' && r.body.cellule === '44.00,0.00');

// 3. Jours
r = T.reponseTendance(doc, 45.226, 6.741, midi);
const dates = r.body.jours.map(j => j.date);
check('jour passé (06/12) retiré', !dates.includes('2026-12-06'), dates);
check('jour à un seul pas (09/12) retiré', !dates.includes('2026-12-09'), dates);
check('J = 0 pour aujourd\'hui (Paris)', r.body.jours[0].date === '2026-12-07' && r.body.jours[0].j === 0);
check('J = 1 pour demain', r.body.jours[1].j === 1);
check('2 pas → partiel', r.body.jours[1].partiel === true && r.body.jours[0].partiel === false);
check('âge du run : 11 h', r.body.ageH === 11, r.body.ageH);
check('source et attribution nommées', r.body.source === 'AIFS ENS, ECMWF' && r.body.attribution === 'test' && r.body.membres === 51);
const minuit = new Date('2026-12-07T23:30:00Z'); // 00 h 30 le 08 à Paris
r = T.reponseTendance(doc, 45.226, 6.741, minuit);
check('23 h 30 UTC = le 08 à Paris : le 07 n\'est plus rendu', r.body.jours[0].date === '2026-12-08' && r.body.jours[0].j === 0, r.body.jours.map(j => j.date));

// 4. null
r = T.reponseTendance(doc, 45.226, 6.741, midi);
const j1 = r.body.jours[1];
check('pluie null reste null (pas 0)', j1.pluie.membresMax === null);
check('température null reste null', j1.t.min === null && j1.t.max === null && j1.vent.desaccord === null);
check('mini / maxi rendus', r.body.jours[0].t.min === -8.6 && r.body.jours[0].t.max === -2.6);
check('aucun désaccord de température rendu', !('desaccord' in r.body.jours[0]) && !('desaccord' in r.body.jours[0].t));
check('vrai zéro de pluie reste 0', r.body.jours[0].pluie.membresMax === 0);
check('aucun mot « confiance »', !JSON.stringify(r.body).toLowerCase().includes('confiance'));

// Schéma 3 (09/12)
r = T.reponseTendance(doc, 45.226, 6.741, midi);
const j0 = r.body.jours[0];
check('pression rendue', j0.pression.moy === 1026 && j0.pression.p10 === 1025 && j0.pression.desaccord === null);
check('ciel clair rendu (15/51 à 13 h)', j0.cielClair.membres === 15 && j0.cielClair.sur === 51 && j0.cielClair.heure === 13);
check('flux rendu (de 320°, 72 km/h, 51 membres)', j0.flux.dir === 320 && j0.flux.kmh === 72 && j0.flux.membres === 51);
check('fiabilité rendue (0 = bonne)', j0.fiabilite === 0);
check('fiabilité absente → null', r.body.jours[1].fiabilite === null);
check('ligne courte (ancien schéma) : champs absents → null, pas 0', r.body.jours[1].pression.moy === null && r.body.jours[1].flux.dir === null);

// Run trop ancien
r = T.reponseTendance(doc, 45.226, 6.741, new Date('2026-12-20T12:00:00Z'));
check('run trop ancien → disponible false, raison nommée', r.body.disponible === false && r.body.raison === 'run_trop_ancien');

console.log(failures ? `\n${failures} ÉCHEC(S)` : '\nTOUT VERT');
process.exit(failures ? 1 : 0);
