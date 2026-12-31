/* Inside a catalyst pellet: diffusion against reaction, solved with FEAScript.
 * Run: FEASCRIPT=/path/to/feascript.mjs node experiments/ammonia/pellet.mjs   (writes result-pellet.json)
 */
import fs from "node:fs";
import { fileURLToPath } from "node:url";
import reactor from "./reactor.js";
const FE = await import(process.env.FEASCRIPT || "feascript");
const { gas, rate, equilibrium, feed, tonnesPerDay, heat, cp, R } = reactor;
const ATM = 101325, VOID = 0.4;

// Ammonia in H2 and N2, m²/s: Fuller, Schettler and Giddings, mixed by Blanc's law
function diffusivity(x, T, P) {
  const pair = (M, v) => (1e-7 * T ** 1.75 * Math.sqrt(1 / 17.031 + 1 / M)) / (P * (Math.cbrt(14.9) + Math.cbrt(v)) ** 2), [h, n] = x;
  return (h + n) / (h / pair(2.016, 7.07) + n / pair(28.014, 17.9));
}
/* z: ammonia made per mole of ammonia-free gas, at the surface. d: diameter in m. pores: effective over free diffusivity */
function pellet({ T, P, z, inert = 0, d, pores = 0.25, elements = 24 }) {
  const a = d / 2, { x } = gas(z, inert), c = (P * ATM) / (R * T), De = pores * diffusivity(x, T, P), r = (q) => rate(gas(q, inert).x, T, P) / (1 - VOID);
  let lo = z, hi = 0.5 * (1 - inert); { const e = equilibrium(T, P, inert); for (let k = 0; k < 50; k++) { const m = (lo + hi) / 2; if (gas(m, inert).x[2] < e) lo = m; else hi = m; } }
  const top = lo, rs = r(z), scale = (a * a * rs) / (c * De * (top - z)); // Thiele modulus squared, with the distance to equilibrium
  // In units: s = r/a from 0 to 1, y = s (q - z)/(top - z). y'' = -scale s r(q)/rs
  const f = (s, y) => { const q = z + (top - z) * Math.max(-0.2, Math.min(1.05, s > 1e-9 ? y / s : 0)); return r(Math.max(0.2 * z, q)) / rs; };
  const log = [console.log, console.warn, console.error]; console.log = console.warn = console.error = () => {}; const model = new FE.FEAScriptModel();
  model.setModelConfig("generalFormPDE", { nonlinear: true, solver: { method: "frontal" }, coefficientFunctions: { A: 1, B: 0, C: 0, D: (s, y) => -scale * s * f(s, y), dDdu: (s, y) => (-scale * s * (f(s, y + 1e-5 * s) - f(s, y - 1e-5 * s))) / (2e-5 * s) } });
  model.setMeshConfig({ meshDimension: "1D", elementOrder: "quadratic", numElementsX: elements, maxX: 1 });
  model.addBoundaryCondition("0", { type: "constantValue", value: 0 }); model.addBoundaryCondition("1", { type: "constantValue", value: 0 });
  let u; try { u = Array.from(model.solve().fields.u, Number); } finally { [console.log, console.warn, console.error] = log; }
  const n = u.length, s = u.map((_, i) => i / (n - 1)), h = 1 / (n - 1);
  // Mean rate over the volume, Simpson
  let sum = 0; for (let i = 0; i < n; i++) sum += (i === 0 || i === n - 1 ? 1 : i % 2 ? 4 : 2) * 3 * s[i] ** 2 * f(s[i], u[i]); const effectiveness = (sum * h) / 3;
  const flux = (-3 * (3 * u[n - 1] - 4 * u[n - 2] + u[n - 3])) / (2 * h) / scale; // the same from the slope at the surface
  return { effectiveness, flux, thiele: Math.sqrt(scale), profile: s.map((v, i) => [v, 100 * gas(z + (top - z) * (i ? u[i] / v : (4 * u[1]) / s[1] / 3 - u[2] / s[2] / 3), inert).x[2]]), surface: 100 * x[2], top: 100 * gas(top, inert).x[2] };
}
// Dyson and Simon (1968), 225 atm, as printed by Jorqueira et al. (2018). X: share of the nitrogen converted
const published = (T, X) => -8.213 + 0.0377 * T - 5.355e-5 * T * T + 2.379e-8 * T ** 3 + 6.19 * X - 20.869 * X * X + 27.88 * X ** 3;

function check(d = 0.008, pores = 0.25, inert = 0.127) {
  const rows = []; for (const T of [650, 675, 700, 725, 750]) for (const X of [0.1, 0.15, 0.2, 0.25, 0.3]) { const z = (X * (1 - inert)) / 2; if (gas(z, inert).x[2] > 0.9 * equilibrium(T, 225, inert)) continue; rows.push([T, X, pellet({ T, P: 225, z, inert, d, pores }).effectiveness, published(T, X)]); }
  return { rows, difference: rows.reduce((s, r) => s + Math.abs(r[2] - r[3]), 0) / rows.length, bias: rows.reduce((s, r) => s + r[2] - r[3], 0) / rows.length };
}
// Effectiveness as a table over temperature and ammonia, for the converter
function table(f, P, d, pores) {
  const Ts = Array.from({ length: 13 }, (_, i) => 580 + 20 * i), top = 0.25, zs = Array.from({ length: 12 }, (_, i) => f.z0 + ((top - f.z0) * i) / 11);
  const e = Ts.map((T) => zs.map((z) => (gas(z, f.inert).x[2] > 0.985 * equilibrium(T, P, f.inert) ? null : pellet({ T, P, z, inert: f.inert, d, pores, elements: 16 }).effectiveness)));
  for (const row of e) for (let j = 0; j < row.length; j++) if (row[j] === null) row[j] = j ? row[j - 1] : 1; // near equilibrium the rate is almost zero anyway
  return (T, z) => { const i = Math.max(0, Math.min(11.999, (T - 580) / 20)), j = Math.max(0, Math.min(10.999, ((z - f.z0) / (top - f.z0)) * 11)), p = i | 0, q = j | 0, a = i - p, b = j - q; return (1 - a) * ((1 - b) * e[p][q] + b * e[p][q + 1]) + a * ((1 - b) * e[p + 1][q] + b * e[p + 1][q + 1]); };
}
function converter(f, P, V, eta, { share, T1, T2 }, steps = 80) {
  const bed = (z, T, V) => { const h = V / steps, d = (z, T) => { const g = gas(z, f.inert), r = (eta(T, z) * rate(g.x, T, P)) / f.flow; return [r, (-heat(T, P) * r) / cp(g.n, T)]; }; for (let k = 0; k < steps; k++) { const [a, b] = d(z, T), [c, e] = d(z + h * a, T + h * b); z += (h * (a + c)) / 2; T += (h * (b + e)) / 2; } return [z, T]; };
  const [z1, o1] = bed(f.z0, T1, V * share), [z, o2] = bed(z1, T2, V * (1 - share)); return { z, ok: o1 <= 801 && o2 <= 801 };
}
function best(f, P, V, eta) {
  let top = null, c = { share: 0.3, T1: 630, T2: 660 }, d = [0.1, 24, 24];
  for (let round = 0; round < 7; round++) { const m = c; for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) for (let k = -2; k <= 2; k++) { const o = { share: m.share + i * d[0], T1: m.T1 + j * d[1], T2: m.T2 + k * d[2] }; if (o.share < 0.05 || o.share > 0.9) continue; const r = converter(f, P, V, eta, o); if (r.ok && (!top || r.z > top.z)) { top = { ...o, z: r.z }; c = o; } } d = d.map((v) => v * 0.6); }
  return top;
}
function volume(f, P, eta, tonnes = 1000) { let lo = 30, hi = 400; for (let k = 0; k < 11; k++) { const V = Math.sqrt(lo * hi); if (tonnesPerDay(f, best(f, P, V, eta)?.z ?? 0) < tonnes) lo = V; else hi = V; } return Math.sqrt(lo * hi); }

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const P = 262, f = feed(), out = { check: {}, sizes: [], pores: {} };
  for (const pores of [0.25, 0.15, 0.35]) { const c = check(0.008, pores); out.check[pores] = { difference: +c.difference.toFixed(3), bias: +c.bias.toFixed(3), points: c.rows.length }; if (pores === 0.25) out.check.rows = c.rows.map((r) => r.map((v) => +v.toFixed(3))); }
  console.table(out.check.rows); console.log(out.check[0.25], out.check[0.15], out.check[0.35]);
  out.sizes.push({ mm: 0, V: +volume(f, P, () => 1).toFixed(0) });
  const z = 0.1; // about 11% ammonia
  for (const mm of [2, 4, 6, 8, 10]) { const p = pellet({ T: 723, P, z, inert: f.inert, d: mm / 1000 }); out.sizes.push({ mm, V: +volume(f, P, table(f, P, mm / 1000, 0.25)).toFixed(0), effectiveness: +p.effectiveness.toFixed(3), thiele: +p.thiele.toFixed(2) }); }
  out.profiles = [2, 6, 10].map((mm) => { const p = pellet({ T: 723, P, z, inert: f.inert, d: mm / 1000 }); return { mm, surface: +p.surface.toFixed(2), top: +p.top.toFixed(2), points: p.profile.map(([s, v]) => [+s.toFixed(4), +v.toFixed(2)]) }; });
  console.table(out.sizes); fs.writeFileSync(new URL("result-pellet.json", import.meta.url), JSON.stringify(out, null, 1));
}
export { pellet, published, check, diffusivity };
