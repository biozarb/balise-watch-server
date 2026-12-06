// ══════════════════════════════════════════════════════════════════
//  practice-alert/job.cjs — calcul des créneaux de pratique de DEMAIN
//  pour les décos favoris qui suivent une tranche (06/12/2026 soir).
//
//  Lancé par index.js via child_process.fork, avec TZ=Europe/Paris :
//  le moteur (même code que le client, compilé dans
//  practice-engine.gen.cjs) lit les heures LOCALES, et le serveur tourne
//  en UTC. Changer TZ dans le processus principal décalerait tout le
//  reste du serveur ; ici, seul ce calcul voit l'heure de Paris.
//
//  Entrée (message IPC) : { favs: [{ id, user_id, site_key, label, lat, lon, practice }],
//    limits: { [user_id + '§' + site_key]: { maxKmh, maxGustKmh } }, baseUrl, decosUrl }
//  Sortie (message IPC) : { dayKey, hits: [{ id, user_id, label, practice, fromHour, toHour, strongAir }],
//    stats: { favs, tiles, noDeco, noGrid } }
//  Aucun envoi ici, aucune écriture Supabase : le parent s'en charge.
// ══════════════════════════════════════════════════════════════════
const E = require('./practice-engine.gen.cjs');

const TILE = 2; // WIND_GRID_TILE_DEG
const keyOf = (lat, lon) => `${lat.toFixed(4)}|${lon.toFixed(4)}`;

async function getJson(url) {
  try { const r = await fetch(url); return r.ok ? await r.json() : null; } catch { return null; }
}

async function run({ favs, limits, baseUrl, decosUrl }) {
  const stats = { favs: favs.length, tiles: 0, noDeco: 0, noGrid: 0 };
  const tomorrow = new Date(Date.now() + 24 * 3600e3);
  const dayKey = `${tomorrow.getFullYear()}-${String(tomorrow.getMonth() + 1).padStart(2, '0')}-${String(tomorrow.getDate()).padStart(2, '0')}`;

  const arr = await getJson(decosUrl);
  const byKey = new Map();
  if (Array.isArray(arr)) for (const d of arr) {
    if (!Array.isArray(d) || typeof d[0] !== 'number') continue;
    byKey.set(keyOf(d[0], d[1]), { lat: d[0], lon: d[1], name: d[2], altM: d[3] ?? null, sectors: d[4] ?? '', distKm: 0, src: d[5] ?? 'p', status: d[6] ?? '' });
  }

  // Regroupe par tuile : une tuile = ~11 Mo de JSON, chargée UNE fois,
  // puis relâchée avant la suivante (mémoire Render bornée).
  const byTile = new Map();
  for (const f of favs) {
    const deco = byKey.get(f.site_key) || byKey.get(keyOf(f.lat, f.lon));
    if (!deco) { stats.noDeco++; continue; }
    const tk = `${Math.floor(deco.lat / TILE) * TILE}_${Math.floor(deco.lon / TILE) * TILE}`;
    if (!byTile.has(tk)) byTile.set(tk, []);
    byTile.get(tk).push({ f, deco });
  }

  const hits = [];
  for (const [tk, items] of byTile) {
    stats.tiles++;
    const levels = E.levelsForDecos(items.map(x => x.deco));
    const [sol, rafale, thermal, ...alts] = await Promise.all([
      getJson(`${baseUrl}/arome/sol/${tk}.json`),
      getJson(`${baseUrl}/arome/rafale/${tk}.json`),
      getJson(`${baseUrl}/arome/thermal/${tk}.json`),
      ...levels.map(lv => getJson(`${baseUrl}/arome/alt/${lv}/${tk}.json`)),
    ]);
    if (!sol) { stats.noGrid += items.length; continue; }
    const alt = {}; levels.forEach((lv, i) => { alt[lv] = alts[i] || null; });
    const grids = { sol, rafale, thermal, alt };
    const cache = new E.FieldCache();
    for (const { f, deco } of items) {
      const lim = limits[`${f.user_id}§${f.site_key}`] || { maxKmh: null, maxGustKmh: null };
      const r = E.practicesForDeco(deco, grids, dayKey, cache, lim);
      const w = r.windows.find(x => x.practice === f.practice);
      if (w) hits.push({ id: f.id, user_id: f.user_id, label: f.label || deco.name, practice: f.practice, fromHour: w.fromHour, toHour: w.toHour, strongAir: !!r.strongAir });
    }
  }
  return { dayKey, hits, stats };
}

process.on('message', async (msg) => {
  try { process.send({ ok: true, ...(await run(msg)) }); }
  catch (e) { process.send({ ok: false, error: String(e && e.message || e) }); }
  process.exit(0);
});
