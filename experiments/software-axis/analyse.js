/* Does software have an axis? Run: node experiments/software-axis/analyse.js  (writes result.json, 10 s) */
const fs = require("node:fs"), path = require("node:path");
const data = JSON.parse(fs.readFileSync(path.join(__dirname, "debian.json"), "utf8"));
const names = Object.keys(data.releases), has = new Set(data.lists.map(([r, a]) => `${r} ${a}`));
const PAIRS = { A: { same: "mipsel", opposite: "mips" }, B: { same: "ppc64el", opposite: "s390x" } };
const home = data.programs.map((_, i) => data.in.i386[i] | data.in.amd64[i]);

// Seeded random numbers, so that every run gives the same intervals
let seed = 1; const random = () => { seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const interval = (v) => { v = v.filter(Number.isFinite).sort((a, b) => a - b); return [v[Math.floor(0.025 * v.length)], v[Math.floor(0.975 * v.length)]]; };

function pair({ same, opposite }) {
  const rel = names.map((r, i) => [r, i]).filter(([r]) => has.has(`${r} ${same}`) && has.has(`${r} ${opposite}`)).map(([, i]) => i);
  const on = (mask, i) => (mask >> i) & 1;
  const missing = rel.map((i) => {
    const n = { release: names[i], home: 0, [same]: 0, [opposite]: 0 };
    home.forEach((h, p) => { if (on(h, i)) { n.home++; for (const a of [same, opposite]) if (!on(data.in[a][p], i)) n[a]++; } });
    return n;
  });
  // One row per program: when it is new at home, whether it arrives at once, one release later, two releases later.
  // Programs of the first release of all are left out: whether they were new is not known.
  const rows = [];
  home.forEach((h, p) => {
    const first = names.findIndex((_, i) => on(h, i));
    if (first < 0 || !rel.includes(first) || first === 0) return;
    const row = {};
    for (const a of [same, opposite]) {
      const m = data.in[a][p], s = [on(m, first)];
      if (!s[0] && rel.includes(first + 1) && on(h, first + 1)) { s[1] = on(m, first + 1); if (!s[1] && rel.includes(first + 2) && on(h, first + 2)) s[2] = on(m, first + 2); }
      row[a] = s;
    }
    rows.push(row);
  });
  const measure = (list) => {
    const c = {};
    for (const a of [same, opposite]) {
      const n = [0, 0, 0], k = [0, 0, 0];
      for (const r of list) r[a].forEach((v, i) => { if (v !== undefined) { n[i]++; k[i] += v; } });
      c[a] = { n, k, at0: k[0] / n[0], h1: k[1] / n[1], h2: k[2] / n[2] };
    }
    return { ...c, kappa: Math.log(1 - c[same].at0) / Math.log(1 - c[opposite].at0), stuckOpposite: c[opposite].h2 / c[opposite].h1, stuckSame: c[same].h2 / c[same].h1 };
  };
  const best = measure(rows), boot = Array.from({ length: 2000 }, () => measure(rows.map(() => rows[(random() * rows.length) | 0])));
  return { same, opposite, missing, programs: rows.length, ...best, interval: Object.fromEntries(["kappa", "stuckOpposite", "stuckSame"].map((k) => [k, interval(boot.map((b) => b[k]))])) };
}
const run = () => Object.fromEntries(Object.entries(PAIRS).map(([n, p]) => [n, pair(p)]));
if (require.main === module) {
  const out = run();
  fs.writeFileSync(path.join(__dirname, "result.json"), JSON.stringify(out));
  for (const [n, r] of Object.entries(out)) {
    console.log(`\nPair ${n}`); console.table(r.missing.map((m) => ({ ...m, [`${r.same} %`]: ((100 * m[r.same]) / m.home).toFixed(1), [`${r.opposite} %`]: ((100 * m[r.opposite]) / m.home).toFixed(1) })));
    console.log(r.programs, "new programs", r[r.same], r[r.opposite], "kappa", r.kappa, r.interval.kappa, "h2/h1 opposite", r.stuckOpposite, r.interval.stuckOpposite, "same", r.stuckSame, r.interval.stuckSame);
  }
}
module.exports = { run };
