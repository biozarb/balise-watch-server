// FICHIER GÉNÉRÉ par PWA/web/scripts/build_practice_engine.mjs — ne pas modifier à la main.
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// src/lib/practiceEngine.ts
var practiceEngine_exports = {};
__export(practiceEngine_exports, {
  FieldCache: () => FieldCache,
  gridDays: () => gridDays,
  levelsForDecos: () => levelsForDecos,
  localDay: () => localDay,
  pilotLimitsForSite: () => pilotLimitsForSite,
  practicesForDeco: () => practicesForDeco,
  rowsForDeco: () => rowsForDeco
});
module.exports = __toCommonJS(practiceEngine_exports);

// <define:import.meta.env>
var define_import_meta_env_default = {};

// src/lib/gridField.ts
function buildGridGeo(points) {
  if (points.length < 4) return null;
  const lats = [...new Set(points.map((p) => p.lat))].sort((a, b) => a - b);
  const lons = [...new Set(points.map((p) => p.lon))].sort((a, b) => a - b);
  let step = Infinity;
  for (let i = 1; i < lats.length; i++) step = Math.min(step, lats[i] - lats[i - 1]);
  for (let i = 1; i < lons.length; i++) step = Math.min(step, lons[i] - lons[i - 1]);
  if (!Number.isFinite(step) || step <= 0) return null;
  const lat0 = lats[0], lon0 = lons[0];
  return {
    step,
    lat0,
    lon0,
    nLat: Math.round((lats[lats.length - 1] - lat0) / step) + 1,
    nLon: Math.round((lons[lons.length - 1] - lon0) / step) + 1
  };
}
function bilinearAt(arr, geo, lat, lon) {
  const { step, lat0, lon0, nLat, nLon } = geo;
  const fy = (lat - lat0) / step, fx = (lon - lon0) / step;
  const j = Math.floor(fy), i = Math.floor(fx);
  if (j < 0 || j + 1 >= nLat || i < 0 || i + 1 >= nLon) return null;
  const ty = fy - j, tx = fx - i;
  const k = j * nLon + i, k2 = k + nLon;
  const v00 = arr[k], v10 = arr[k + 1], v01 = arr[k2], v11 = arr[k2 + 1];
  if (Number.isNaN(v00) || Number.isNaN(v10) || Number.isNaN(v01) || Number.isNaN(v11)) return null;
  return (v00 * (1 - tx) + v10 * tx) * (1 - ty) + (v01 * (1 - tx) + v11 * tx) * ty;
}
function prepareWindField(grid, timeIdx) {
  if (!grid || timeIdx < 0 || timeIdx >= grid.times.length) return null;
  const geo = buildGridGeo(grid.points);
  if (!geo) return null;
  const n = geo.nLat * geo.nLon;
  const u = new Float32Array(n).fill(NaN);
  const v = new Float32Array(n).fill(NaN);
  for (const p of grid.points) {
    const j = Math.round((p.lat - geo.lat0) / geo.step);
    const i = Math.round((p.lon - geo.lon0) / geo.step);
    if (j < 0 || j >= geo.nLat || i < 0 || i >= geo.nLon) continue;
    const speed = p.speed[timeIdx], dir = p.dir[timeIdx];
    if (speed == null || dir == null) continue;
    const r = dir * Math.PI / 180;
    u[j * geo.nLon + i] = -speed * Math.sin(r);
    v[j * geo.nLon + i] = -speed * Math.cos(r);
  }
  return { geo, u, v };
}
function readWindFieldUV(field, lat, lon) {
  if (!field) return null;
  const u = bilinearAt(field.u, field.geo, lat, lon);
  const v = bilinearAt(field.v, field.geo, lat, lon);
  if (u == null || v == null) return null;
  return { u, v };
}
function windFromUV(u, v) {
  return {
    speedKmh: Math.hypot(u, v),
    dirDeg: (Math.atan2(-u, -v) * 180 / Math.PI + 360) % 360
  };
}
function blendWindUV(a, b, w) {
  const k = Math.min(1, Math.max(0, w));
  return { u: a.u + (b.u - a.u) * k, v: a.v + (b.v - a.v) * k };
}
function prepareThermalField(grid, timeIdx) {
  if (!grid || timeIdx < 0 || timeIdx >= grid.times.length) return null;
  const geo = buildGridGeo(grid.points);
  if (!geo) return null;
  const n = geo.nLat * geo.nLon;
  const wstar = new Float32Array(n).fill(NaN);
  const zi = new Float32Array(n).fill(NaN);
  for (const p of grid.points) {
    const j = Math.round((p.lat - geo.lat0) / geo.step);
    const i = Math.round((p.lon - geo.lon0) / geo.step);
    if (j < 0 || j >= geo.nLat || i < 0 || i >= geo.nLon) continue;
    const k = j * geo.nLon + i;
    const w = p.wstar[timeIdx], z = p.zi[timeIdx];
    if (w != null) wstar[k] = w;
    if (z != null) zi[k] = z;
  }
  return { geo, wstar, zi };
}
function readThermalField(field, lat, lon) {
  if (!field) return null;
  return {
    wstar: bilinearAt(field.wstar, field.geo, lat, lon),
    zi: bilinearAt(field.zi, field.geo, lat, lon)
  };
}

// src/lib/config.ts
var APP_COMMIT = define_import_meta_env_default.VITE_APP_COMMIT ?? "dev";
var APP_BUILT_AT = define_import_meta_env_default.VITE_APP_BUILT_AT ?? "";
var MF_STATIONS_POLL_MS = 6 * 60 * 1e3;
var INFOCLIMAT_STATIONS_POLL_MS = 15 * 60 * 1e3;
var AEMET_STATIONS_POLL_MS = 20 * 60 * 1e3;
var WINDSMOBI_STATIONS_POLL_MS = 5 * 60 * 1e3;
var PRESSURE_STATIONS_POLL_MS = 10 * 60 * 1e3;
var GUST_FRONT_POLL_MS = 6 * 60 * 1e3;
var PRESSURE_SIGNAL_POLL_MS = 2 * 60 * 1e3;
var POLL_MS = 5 * 60 * 1e3;
var POLL_LOCAL_MS = 75 * 1e3;
var STALE_THRESHOLD_MS = 20 * 60 * 1e3;
var MODELS = [
  { key: "meteofrance_seamless", label: "AROME", color: "#f472b6", descKey: "models.arome", windyKey: "arome", meshKm: 1.3 },
  { key: "icon_seamless", label: "ICON", color: "#60a5fa", descKey: "models.icon", windyKey: "iconEu", meshKm: 2.2 },
  { key: "arpege_seamless", label: "ARPEGE", color: "#a78bfa", descKey: "models.arpege", windyKey: null, meshKm: 11 },
  { key: "gfs_seamless", label: "GFS", color: "#fbbf24", descKey: "models.gfs", windyKey: "gfs", meshKm: 13 },
  { key: "ecmwf_ifs025", label: "ECMWF", color: "#e879f9", descKey: "models.ecmwf", windyKey: null, meshKm: 25, profileLevels: 11 }
];
var FIXED_MODEL_KEYS = MODELS.map((m) => m.key);
var WIND_GRID_LEVELS = [1e3, 950, 925, 900, 850, 800, 700];
function windGridLevelAltM(hpa) {
  return Math.round(44330 * (1 - (hpa / 1013.25) ** (1 / 5.255)) / 50) * 50;
}
var WIND_GRID_LEVEL_ALTS = WIND_GRID_LEVELS.map(windGridLevelAltM);
function windGridBracket(targetM) {
  const alts = WIND_GRID_LEVEL_ALTS;
  if (targetM <= alts[0]) return { lo: WIND_GRID_LEVELS[0], hi: WIND_GRID_LEVELS[0], blend: 0 };
  const last = alts.length - 1;
  if (targetM >= alts[last]) return { lo: WIND_GRID_LEVELS[last], hi: WIND_GRID_LEVELS[last], blend: 0 };
  let i = 0;
  while (i < last - 1 && targetM >= alts[i + 1]) i++;
  const blend = (targetM - alts[i]) / (alts[i + 1] - alts[i]);
  return { lo: WIND_GRID_LEVELS[i], hi: WIND_GRID_LEVELS[i + 1], blend };
}
var WIND_GRID_POLL_MS = 5 * 60 * 1e3;
var THERMAL_MIN_WSTAR = 1;
var SUMMIT_NAME_CACHE_MS = 6 * 3600 * 1e3;
var SUMMIT_WIND_AGL_M = 1e3;
var SUMMIT_WIND_MIN_ABOVE_M = 200;
var CORRIDOR_FACE_MAX_DEG = 45;
var CORRIDOR_DOS_MIN_DEG = 135;
var SB_URL = define_import_meta_env_default.VITE_SUPABASE_URL ?? "https://dfufrvpoezglxxtunjni.supabase.co";
var SB_ANON_KEY = define_import_meta_env_default.VITE_SUPABASE_ANON_KEY ?? "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImRmdWZydnBvZXpnbHh4dHVuam5pIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODI2NDM2NDQsImV4cCI6MjA5ODIxOTY0NH0.zy3qB2s9IALyCm7r2PLqNkoZJD732t-dMmhj1kGKqj4";
var WIND_GRID_BASE_URL = define_import_meta_env_default.VITE_WIND_GRID_BASE_URL ?? "https://pub-7a401bae4fe54a6c8dbdd6b5a33a7bec.r2.dev";
var ISOBARS_BASE_URL = define_import_meta_env_default.VITE_ISOBARS_BASE_URL ?? `${SB_URL}/storage/v1/object/public/isobars`;
var TURNSTILE_SITE_KEY = define_import_meta_env_default.VITE_TURNSTILE_SITE_KEY ?? "0x4AAAAAAD-VhSLBnS8bp727";

// src/lib/decoPanel.ts
function windAxisConfrontation(windFromDeg, axisBearingDeg, faceMaxDeg, dosMinDeg) {
  let diff = Math.abs(windFromDeg - axisBearingDeg) % 360;
  if (diff > 180) diff = 360 - diff;
  const qualifier = diff < faceMaxDeg ? "face" : diff >= dosMinDeg ? "dos" : "travers";
  return { angleDeg: diff, qualifier };
}

// src/lib/crestWind.ts
var WIND_GRID_CEILING_M = WIND_GRID_LEVEL_ALTS[WIND_GRID_LEVEL_ALTS.length - 1];
function crestLevels(targetM) {
  if (targetM > WIND_GRID_CEILING_M) {
    return { status: "aboveCeiling", ceilingM: WIND_GRID_CEILING_M };
  }
  const { lo, hi, blend } = windGridBracket(targetM);
  const loAltM = windGridLevelAltM(lo);
  const hiAltM = windGridLevelAltM(hi);
  return { status: "ok", lo, hi, blend, loAltM, hiAltM, spanM: Math.abs(hiAltM - loAltM) };
}
function crestLevelsToFetch(levels) {
  if (levels.status !== "ok") return [];
  return levels.lo === levels.hi ? [levels.lo] : [levels.lo, levels.hi];
}
var WIND_GRID_TOP_LEVEL = WIND_GRID_LEVELS[WIND_GRID_LEVELS.length - 1];
function aloftTarget(siteAltM, summitAltM) {
  let altM;
  let reason;
  if (summitAltM != null && summitAltM <= WIND_GRID_CEILING_M) {
    altM = summitAltM;
    reason = "summit";
  } else if (summitAltM != null) {
    altM = WIND_GRID_CEILING_M;
    reason = "ceiling";
  } else if (siteAltM != null) {
    altM = Math.min(WIND_GRID_CEILING_M, Math.round((siteAltM + SUMMIT_WIND_AGL_M) / 50) * 50);
    reason = "agl";
  } else {
    return { status: "none" };
  }
  if (siteAltM != null && altM < siteAltM + SUMMIT_WIND_MIN_ABOVE_M) return { status: "none" };
  return { status: "ok", altM, reason };
}

// src/lib/siteColumn.ts
function convectiveCeilingAmsl(groundAltM, ziAglM) {
  if (groundAltM == null || ziAglM == null) return null;
  if (!Number.isFinite(groundAltM) || !Number.isFinite(ziAglM)) return null;
  return groundAltM + ziAglM;
}

// src/lib/layerWind.ts
var TOP_ALT_M = WIND_GRID_LEVEL_ALTS[WIND_GRID_LEVEL_ALTS.length - 1];
function layerLevelsFor(groundAltM) {
  if (groundAltM == null || !Number.isFinite(groundAltM) || groundAltM > TOP_ALT_M) return [];
  const { lo } = windGridBracket(groundAltM);
  return WIND_GRID_LEVELS.slice(WIND_GRID_LEVELS.indexOf(lo));
}
function decoLevelKmh(groundAltM, sample) {
  return layerMaxKmh(groundAltM, groundAltM, sample);
}
function layerMaxKmh(groundAltM, ceilingAmslM, sample) {
  if (groundAltM == null || !Number.isFinite(groundAltM) || groundAltM > TOP_ALT_M) return null;
  const bottom = groundAltM;
  const roof = Math.min(Math.max(ceilingAmslM ?? bottom, bottom), TOP_ALT_M);
  const heights = [bottom, ...WIND_GRID_LEVEL_ALTS.filter((a) => a > bottom && a < roof), roof];
  const cache = /* @__PURE__ */ new Map();
  const uvAt = (lv) => {
    if (!cache.has(lv)) {
      const s = sample(lv);
      if (!s) cache.set(lv, null);
      else {
        const r = s.dirDeg * Math.PI / 180;
        cache.set(lv, { u: -s.speedKmh * Math.sin(r), v: -s.speedKmh * Math.cos(r) });
      }
    }
    return cache.get(lv);
  };
  let max = 0;
  for (const z of heights) {
    const { lo, hi, blend } = windGridBracket(z);
    const a = uvAt(lo);
    if (!a) return null;
    let { u, v } = a;
    if (hi !== lo) {
      const b = uvAt(hi);
      if (!b) return null;
      const k = Math.min(1, Math.max(0, blend));
      u = a.u + (b.u - a.u) * k;
      v = a.v + (b.v - a.v) * k;
    }
    max = Math.max(max, Math.hypot(u, v));
  }
  return max;
}

// src/lib/siteDay.ts
var DAY_FIRST_HOUR = 7;
var DAY_LAST_HOUR = 20;
function faceQualifier(windFromDeg, orientations, faceMaxDeg, dosMinDeg) {
  if (!orientations) return null;
  const bearings = [...orientations.good, ...orientations.possible];
  if (bearings.length === 0) return null;
  let best = null;
  for (const b of bearings) {
    const c = windAxisConfrontation(windFromDeg, b, faceMaxDeg, dosMinDeg);
    if (!best || c.angleDeg < best.angleDeg) best = c;
  }
  return best ? best.qualifier : null;
}

// src/lib/dayProfile.ts
var ENERGY_EDGES_WSTAR = [THERMAL_MIN_WSTAR, 2, 3, 4];
function energyClassOf(wstar) {
  if (wstar == null || !Number.isFinite(wstar)) return null;
  let c = 0;
  for (const edge of ENERGY_EDGES_WSTAR) if (wstar >= edge) c++;
  return c;
}
function longestRun(rows, keep) {
  let best = null;
  let cur = null;
  for (const r of rows) {
    if (keep(r)) {
      if (cur && r.hour - cur.last === 1) {
        cur.last = r.hour;
        cur.n++;
      } else cur = { from: r.hour, last: r.hour, n: 1 };
      if (!best || cur.n > best.hours) best = { fromHour: cur.from, toHour: cur.last, hours: cur.n };
    } else cur = null;
  }
  return best;
}
var PRACTICES = ["plouf", "local", "distance"];
var PLOUF_MAX_KMH = 10;
var FLIGHT_MAX_KMH = 20;
var PLOUF_MAX_GUST_KMH = 15;
var FLIGHT_MAX_GUST_KMH = 25;
var PLOUF_MAX_CLASS = 1;
var LOCAL_MIN_CEIL_GAIN_M = 500;
var DIST_MIN_CLASS = 2;
var DIST_MIN_CEIL_GAIN_M = 1e3;
var LAYER_MAX_KMH = 25;
var DIST_MIN_HOURS = 4;
var PLOUF_MIN_HOURS = 1;
var LOCAL_MIN_HOURS = 2;
var STRONG_AIR_CLASS = 4;
function dayPractices(rows, opts) {
  const ok = (x) => x != null && Number.isFinite(x) && x > 0 ? x : null;
  const pilot = ok(opts.pilotMaxKmh);
  const pilotGust = ok(opts.pilotMaxGustKmh);
  const flightMaxKmh = pilot ?? FLIGHT_MAX_KMH;
  const ploufMaxKmh = Math.min(PLOUF_MAX_KMH, pilot ?? PLOUF_MAX_KMH);
  const flightMaxGustKmh = pilotGust ?? FLIGHT_MAX_GUST_KMH;
  const ploufMaxGustKmh = Math.min(PLOUF_MAX_GUST_KMH, pilotGust ?? PLOUF_MAX_GUST_KMH);
  const gustOk = (r, max) => r.gustKmh != null && r.gustKmh <= max;
  const layerOk = (r) => r.layerMaxKmh != null && r.layerMaxKmh <= LAYER_MAX_KMH;
  const decoAirCalm = (r) => r.decoLevelKmh != null && r.decoLevelKmh <= ploufMaxKmh;
  const g = opts.groundAltM;
  const base = (r) => r.face === "face" && r.deco != null && r.wstar != null;
  const cls = (r) => energyClassOf(r.wstar);
  const ceilGain = (r) => g != null && r.ceilingAmslM != null ? r.ceilingAmslM - g : null;
  const keep = {
    plouf: (r) => base(r) && r.deco.speedKmh <= ploufMaxKmh && gustOk(r, ploufMaxGustKmh) && decoAirCalm(r) && cls(r) <= PLOUF_MAX_CLASS,
    local: (r) => {
      if (!base(r) || r.deco.speedKmh > flightMaxKmh || !gustOk(r, flightMaxGustKmh) || !layerOk(r) || r.wstar < THERMAL_MIN_WSTAR) return false;
      const gain = ceilGain(r);
      return gain != null && gain >= LOCAL_MIN_CEIL_GAIN_M;
    },
    distance: (r) => {
      if (!keep.local(r) || cls(r) < DIST_MIN_CLASS) return false;
      const gain = ceilGain(r);
      return gain >= DIST_MIN_CEIL_GAIN_M;
    }
  };
  const minHours = { plouf: PLOUF_MIN_HOURS, local: LOCAL_MIN_HOURS, distance: DIST_MIN_HOURS };
  const windows = [];
  for (const p of PRACTICES) {
    const w = longestRun(rows, keep[p]);
    if (w && w.hours >= minHours[p]) windows.push({ ...w, practice: p });
  }
  windows.sort((a, b) => a.fromHour - b.fromHour || PRACTICES.indexOf(a.practice) - PRACTICES.indexOf(b.practice));
  let strongAir = null;
  for (const r of rows) {
    if (r.face === "face" && r.wstar != null && cls(r) >= STRONG_AIR_CLASS) {
      strongAir = { hour: r.hour, wstar: r.wstar };
      break;
    }
  }
  return {
    windows,
    strongAir,
    wind: { ploufMaxKmh, flightMaxKmh, ploufMaxGustKmh, flightMaxGustKmh, source: pilot != null || pilotGust != null ? "pilote" : "commun" },
    readable: rows.some(base)
  };
}

// src/lib/decos.ts
var SECTOR_ORDER = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"];
function decoOrientations(deco) {
  const sectors = deco.sectors;
  if (!sectors || sectors.length !== SECTOR_ORDER.length) return null;
  const good = [];
  const possible = [];
  for (let i = 0; i < SECTOR_ORDER.length; i++) {
    if (sectors[i] === "2") good.push(i * 45);
    else if (sectors[i] === "1") possible.push(i * 45);
  }
  return { good, possible };
}

// src/lib/practiceEngine.ts
function localDay(iso) {
  const d = /* @__PURE__ */ new Date(`${iso}Z`);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}
function levelsForDecos(decos) {
  const set = /* @__PURE__ */ new Set();
  for (const d of decos) {
    const t = aloftTarget(d.altM, null);
    if (t.status !== "ok") continue;
    for (const lv of crestLevelsToFetch(crestLevels(t.altM))) set.add(lv);
  }
  for (const d of decos) for (const lv of layerLevelsFor(d.altM)) set.add(lv);
  return [...set];
}
var FieldCache = class {
  wind = /* @__PURE__ */ new WeakMap();
  therm = /* @__PURE__ */ new WeakMap();
  windAt(g, iso) {
    if (!g) return null;
    let m = this.wind.get(g);
    if (!m) {
      m = /* @__PURE__ */ new Map();
      this.wind.set(g, m);
    }
    if (!m.has(iso)) m.set(iso, prepareWindField(g, g.times.indexOf(iso)));
    return m.get(iso) ?? null;
  }
  thermalAt(g, iso) {
    if (!g) return null;
    let m = this.therm.get(g);
    if (!m) {
      m = /* @__PURE__ */ new Map();
      this.therm.set(g, m);
    }
    if (!m.has(iso)) m.set(iso, prepareThermalField(g, g.times.indexOf(iso)));
    return m.get(iso) ?? null;
  }
};
function gridDays(grids) {
  const set = /* @__PURE__ */ new Set();
  for (const iso of grids.sol?.times ?? []) set.add(localDay(iso));
  return [...set].sort();
}
function rowsForDeco(deco, grids, dayKey, cache) {
  const orientations = decoOrientations(deco);
  const sol = grids.sol;
  if (!sol) return [];
  const target = aloftTarget(deco.altM, null);
  const crest = target.status === "ok" ? crestLevels(target.altM) : null;
  const out = [];
  for (const iso of sol.times) {
    if (localDay(iso) !== dayKey) continue;
    const hour = (/* @__PURE__ */ new Date(`${iso}Z`)).getHours();
    if (hour < DAY_FIRST_HOUR || hour > DAY_LAST_HOUR) continue;
    const uv = readWindFieldUV(cache.windAt(sol, iso), deco.lat, deco.lon);
    const decoW = uv ? windFromUV(uv.u, uv.v) : null;
    let gustKmh = null;
    const rg = grids.rafale;
    if (rg && rg.times.includes(iso) && (!rg.gustTimes || rg.gustTimes.includes(iso))) {
      const g = readWindFieldUV(cache.windAt(rg, iso), deco.lat, deco.lon);
      gustKmh = g ? windFromUV(g.u, g.v).speedKmh : null;
    }
    let aloft = null;
    if (crest && crest.status === "ok") {
      const lo = grids.alt[crest.lo] ?? null;
      const hi = grids.alt[crest.hi] ?? null;
      const a = lo && lo.times.includes(iso) ? readWindFieldUV(cache.windAt(lo, iso), deco.lat, deco.lon) : null;
      if (crest.lo === crest.hi) aloft = a ? windFromUV(a.u, a.v) : null;
      else {
        const b = hi && hi.times.includes(iso) ? readWindFieldUV(cache.windAt(hi, iso), deco.lat, deco.lon) : null;
        if (a && b) {
          const m = blendWindUV(a, b, crest.blend);
          aloft = windFromUV(m.u, m.v);
        }
      }
    }
    const th = grids.thermal && grids.thermal.times.includes(iso) ? readThermalField(cache.thermalAt(grids.thermal, iso), deco.lat, deco.lon) : null;
    const ceilingAmslM = convectiveCeilingAmsl(deco.altM, th?.zi ?? null);
    const sampleLevel = (lv) => {
      const g = grids.alt[lv] ?? null;
      if (!g || !g.times.includes(iso)) return null;
      const uv2 = readWindFieldUV(cache.windAt(g, iso), deco.lat, deco.lon);
      return uv2 ? windFromUV(uv2.u, uv2.v) : null;
    };
    const layer = layerMaxKmh(deco.altM, ceilingAmslM, sampleLevel);
    const decoLevel = decoLevelKmh(deco.altM, sampleLevel);
    out.push({
      iso,
      hour,
      deco: decoW,
      gustKmh,
      layerMaxKmh: layer,
      decoLevelKmh: decoLevel,
      face: decoW ? faceQualifier(decoW.dirDeg, orientations, CORRIDOR_FACE_MAX_DEG, CORRIDOR_DOS_MIN_DEG) : null,
      aloft,
      wstar: th?.wstar ?? null,
      ceilingAmslM
    });
  }
  return out;
}
function practicesForDeco(deco, grids, dayKey, cache, pilot = { maxKmh: null, maxGustKmh: null }) {
  return dayPractices(rowsForDeco(deco, grids, dayKey, cache), {
    groundAltM: deco.altM,
    pilotMaxKmh: pilot.maxKmh,
    pilotMaxGustKmh: pilot.maxGustKmh
  });
}
function pilotLimitsForSite(watched, key) {
  const mine = watched.filter((w) => w.originSite === key);
  const pick = (xs) => {
    const v = xs.filter((x) => Number.isFinite(x) && x > 0);
    return v.length ? Math.min(...v) : null;
  };
  return { maxKmh: pick(mine.map((w) => w.seuilMoy)), maxGustKmh: pick(mine.map((w) => w.seuilRafale)) };
}
// Annotate the CommonJS export names for ESM import in node:
0 && (module.exports = {
  FieldCache,
  gridDays,
  levelsForDecos,
  localDay,
  pilotLimitsForSite,
  practicesForDeco,
  rowsForDeco
});
