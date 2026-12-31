/* Psychohistory and the origins of farming, for fun. Run: node experiments/foundation/run.js (writes result.json) */
const fs = require("node:fs"), path = require("node:path");
// Seeded random numbers, so that every run gives the same histories
function random(seed) { return () => { seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const CHANCE = [1 / 3, 2 / 9, 2 / 9, 2 / 9], P = CHANCE[0], N = 11, HISTORIES = 2000;
const draw = (u) => { const r = u(); return r < P ? 0 : 1 + Math.min(2, Math.floor((r - P) / (2 / 9))); };
const theory = { alone: (W) => Math.sqrt((P * (1 - P)) / W), few: (n) => Math.sqrt((2 * P * (1 - P)) / (n + 1)) };

// One galaxy. beginnings = Infinity: every world is settled alone
function galaxy(W, beginnings, u) {
  const count = [0, 0, 0, 0];
  for (let i = 0; i < W; i++) {
    let q; if (i < beginnings) q = draw(u); else { let r = Math.floor(u() * i); q = 0; while (r >= count[q]) r -= count[q++]; }
    count[q]++;
  }
  return count.map((c) => c / W);
}
const normal = (u) => Math.sqrt(-2 * Math.log(1 - u())) * Math.cos(2 * Math.PI * u());
// Gamma variate for shape >= 1 (Marsaglia and Tsang)
function gamma(k, u) { if (k === 0) return 0; const d = k - 1 / 3, c = 1 / Math.sqrt(9 * d); for (;;) { const x = normal(u), v = (1 + c * x) ** 3; if (v > 0 && Math.log(1 - u()) < 0.5 * x * x + d - d * v + d * Math.log(v)) return d * v; } }
// The limit of a very large galaxy: shares are Dirichlet with the numbers of beginnings
function limit(n, u) { const k = [0, 0, 0, 0]; for (let i = 0; i < n; i++) k[draw(u)]++; const g = k.map((v) => gamma(v, u)), s = g.reduce((a, b) => a + b); return g.map((v) => v / s); }
const wins = (s) => +(s[0] > Math.max(s[1], s[2], s[3]));
const sd = (l) => { const m = l.reduce((a, b) => a + b) / l.length; return Math.sqrt(l.reduce((a, b) => a + (b - m) ** 2, 0) / (l.length - 1)); };

function all() {
  const out = { p: P, beginnings: N, histories: HISTORIES, size: [], lead: [] };
  for (const W of [100, 1000, 10000, 100000]) { const row = { W }; for (const [name, n] of [["alone", Infinity], ["few", N]]) { const u = random(7 + W), l = Array.from({ length: HISTORIES }, () => galaxy(W, n, u)); row[name] = { sd: +sd(l.map((s) => s[0])).toFixed(4), theory: +theory[name](name === "few" ? N : W).toFixed(4), most: +(l.reduce((a, s) => a + wins(s), 0) / HISTORIES).toFixed(3) }; } out.size.push(row); }
  for (const n of [1, 3, 11, 30, 100, 200, 300, 400, 500, 1000, 3000, 10000]) { const u = random(100 + n), R = 20000; let k = 0; for (let r = 0; r < R; r++) k += wins(limit(n, u)); out.lead.push([n, +(k / R).toFixed(3)]); }
  const i = out.lead.findIndex((l) => l[1] >= 0.95), [a, x] = out.lead[i - 1], [b, y] = out.lead[i]; out.need = Math.round(a + ((b - a) * (0.95 - x)) / (y - x));
  return out;
}
if (require.main === module) { const o = all(); console.dir(o, { depth: 5 }); fs.writeFileSync(path.join(__dirname, "result.json"), JSON.stringify(o)); }
module.exports = { galaxy, limit, theory, wins, sd };
