/* Ammonia synthesis: equilibrium, kinetics and a two-bed converter. Constants from Månsson and Andresen (1986), Ind. Eng. Chem. Process Des. Dev. 25, 59.
 * Units: K, atm, mol, s, m3. Species order: H2, N2, NH3, Ar, CH4. Run: node experiments/ammonia/reactor.js   (writes result-reactor.json)
 */
const R = 8.314, ATM = 101325;
const A = [20.01, 136.23, 242.47, 130.78, 230.7].map((v) => v * 1e-3), B = [20.96, 50.46, 34.15, 39.31, 55.87].map((v) => v * 1e-6), C = [0.504, 42, 4768.7, 59.9, 128.3];
const CP = [[27.81, 2.9288e-3, 0], [28.48, 1.3807e-3, 0.2092e-6], [33.584, 2.9706e-3, 21.338e-6], [20.79, 0, 0], [23.64, 47.86e-3, 0]], M = [2.016, 28.014, 17.031, 39.948, 16.043];
const RATE = { Kb0: 2.19e10, Eb: 46752, Kc0: 2.94e-4, Ec: -100660, alpha: 0.75 };
const dot = (x, f) => x.reduce((s, v, i) => s + v * f(i), 0);

// Activity = mole fraction x pressure x activity coefficient (eq 14-17), in atm
function activities(x, T, P) {
  const a = dot(x, (i) => Math.sqrt(A[i])), c = dot(x, (i) => Math.sqrt(C[i])), b1 = dot(x, (i) => Math.cbrt(B[i])), b2 = dot(x, (i) => Math.cbrt(B[i]) ** 2);
  return x.map((v, i) => { const beta = R * T * B[i] - A[i] - (R * C[i]) / T ** 2, q = Math.cbrt(B[i]);
    const D = (Math.sqrt(A[i]) - a) ** 2 + ((Math.sqrt(C[i]) - c) ** 2 * R) / T ** 2 - 0.75 * R * T * (q - b1) * (q * q - b2);
    return v * P * Math.exp(((beta + D) * P * ATM) / (R * T) ** 2); });
}
const Ka = (T) => 10 ** (-2.691122 * Math.log10(T) - 5.519265e-5 * T + 2.6899 + 1.848863e-7 * T * T + 2001.6 / T); // 1/2 N2 + 3/2 H2 = NH3, atm^-1
// Moles per mole of gas without any ammonia, at conversion z (moles of NH3 made from it). inert: moles of inert per mole
function gas(z, inert = 0) { const n = [0.75 * (1 - inert) - 1.5 * z, 0.25 * (1 - inert) - 0.5 * z, z, inert / 3, (2 * inert) / 3], N = n.reduce((s, v) => s + v, 0); return { n, x: n.map((v) => v / N), N }; }
function rate(x, T, P) { // mol NH3 / (m3 s)
  const [h, n, z] = activities(x, T, P), { Kb0, Eb, Kc0, Ec, alpha } = RATE, Kb = Kb0 * Math.exp(-Eb / (R * T)), Kc = Kc0 * Math.exp(-Ec / (R * T));
  return (Kb * (Ka(T) ** 2 * n - z ** 2 / h ** 3)) / (Kc * z / h ** 1.5) ** (2 * alpha);
}
function equilibrium(T, P, inert = 0) {
  let lo = 0, hi = 0.5 * (1 - inert);
  for (let k = 0; k < 60; k++) { const z = (lo + hi) / 2, [h, n, a] = activities(gas(z, inert).x, T, P); if (a / (Math.sqrt(n) * h ** 1.5) < Ka(T)) lo = z; else hi = z; }
  return gas((lo + hi) / 2, inert).x[2];
}
// Heat of reaction, J/mol NH3 (eq 44, after Nielsen), P in atm. Its low-pressure part is checked against the van 't Hoff slope of Ka in the tests
const heat = (T, P) => -(2.2823 + 3.5186e3 / T + 1.9244e9 / T ** 3) * P - 22.381 * T - 1.0569e-3 * T * T + 7.081e-6 * T ** 3 - 38329.7;
const cp = (n, T) => dot(n, (i) => CP[i][0] + CP[i][1] * T + CP[i][2] * T * T);

/* The converter. Feed in kg/s, inlet mole fractions of ammonia and inerts */
function feed({ kg = 50, ammonia = 0.036, inerts = 0.12 } = {}) {
  // z0 and inert per mole of ammonia-free gas: the gas has N = 1 - z0 moles
  const z0 = ammonia / (1 + ammonia), inert = inerts * (1 - z0), g = gas(z0, inert);
  return { z0, inert, flow: (kg * 1000) / dot(g.n, (i) => M[i]) }; // mol/s of ammonia-free gas
}
const tonnesPerDay = (f, z) => ((z - f.z0) * f.flow * M[2] * 86400) / 1e6;
// One adiabatic bed: dz/dV = r/flow, dT/dV = -heat r / (flow cp). Heun steps
function bed(f, P, z, T, V, steps = 200) {
  const h = V / steps, d = (z, T) => { const g = gas(z, f.inert), r = rate(g.x, T, P) / f.flow; return [r, (-heat(T, P) * r) / cp(g.n, T)]; };
  for (let k = 0; k < steps; k++) { const [a, b] = d(z, T), [c, e] = d(z + h * a, T + h * b); z += (h * (a + c)) / 2; T += (h * (b + e)) / 2; }
  return [z, T];
}
function twoBeds(f, P, V, share, T1, T2, limit = 800, steps = 200) { const [z1, out1] = bed(f, P, f.z0, T1, V * share, steps); const [z2, out2] = bed(f, P, z1, T2, V * (1 - share), steps); return { z: z2, z1, out1, out2, ok: out1 <= limit && out2 <= limit }; }
// The inlet temperatures and the split that make the most ammonia
function bestTwoBeds(f, P, V, limit = 800) {
  let best = null, c = { s: 0.35, a: 640, b: 660 }, d = { s: 0.12, a: 30, b: 30 };
  for (let round = 0; round < 7; round++) { const m = c; for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) for (let k = -2; k <= 2; k++) { const s = m.s + i * d.s, a = m.a + j * d.a, b = m.b + k * d.b; if (s < 0.05 || s > 0.9 || a < 560 || b < 560) continue; const r = twoBeds(f, P, V, s, a, b, limit, 60); if (r.ok && (!best || r.z > best.z)) { best = { ...r, share: s, T1: a, T2: b }; c = { s, a, b }; } }
    d = { s: d.s * 0.6, a: d.a * 0.6, b: d.b * 0.6 }; }
  return { ...best, ...twoBeds(f, P, V, best.share, best.T1, best.T2, limit) };
}
function hottest(x, P, limit) { let a = 550, b = limit; for (let k = 0; k < 40; k++) { const p = a + (b - a) * 0.382, q = a + (b - a) * 0.618; if (rate(x, p, P) > rate(x, q, P)) b = q; else a = p; } return (a + b) / 2; }
// Catalyst needed to reach z when every point has the temperature of the highest rate
function volumeOptimal(f, P, z, limit = 800, steps = 400) { let V = 0; const h = (z - f.z0) / steps; for (let k = 0; k < steps; k++) { const x = gas(f.z0 + (k + 0.5) * h, f.inert).x; V += (h * f.flow) / rate(x, hottest(x, P, limit), P); } return V; }

if (require.main === module) {
  const fs = require("node:fs"), path = require("node:path"), P = 262, f = feed(), out = { equilibrium: {}, converter: [], profile: [] };
  for (const p of [10, 50, 100, 200, 262, 300]) out.equilibrium[p] = [300, 350, 400, 450, 500, 550, 600].map((t) => +(100 * equilibrium(t + 273.15, p)).toFixed(2));
  // Volume at which two beds make 1,000 tonnes a day
  let lo = 20, hi = 150; for (let k = 0; k < 10; k++) { const V = Math.sqrt(lo * hi); if (tonnesPerDay(f, bestTwoBeds(f, P, V)?.z ?? 0) < 1000) lo = V; else hi = V; }
  for (const V of [10, 15, 20, 30, 45, 70, 100, Math.sqrt(lo * hi)]) { const b = bestTwoBeds(f, P, V); if (!b) { console.log("no solution at", V); continue; }
    out.converter.push({ V: +V.toFixed(1), tonnes: Math.round(tonnesPerDay(f, b.z)), outlet: +(100 * gas(b.z, f.inert).x[2]).toFixed(1), share: +b.share.toFixed(2), T1: Math.round(b.T1), out1: Math.round(b.out1), T2: Math.round(b.T2), out2: Math.round(b.out2), optimal: +volumeOptimal(f, P, b.z).toFixed(1), optimalNoLimit: +volumeOptimal(f, P, b.z, 1000).toFixed(1) }); }
  // The operating diagram at 1,000 tonnes a day: temperature (C) against ammonia (%)
  const c = out.converter.at(-1), pct = (z) => +(100 * gas(z, f.inert).x[2]).toFixed(2), C = (T) => +(T - 273.15).toFixed(1), along = (z, T, V) => Array.from({ length: 41 }, (_, k) => { const [a, b] = bed(f, P, z, T, (V * k) / 40, 200); return [C(b), pct(a)]; });
  const one = along(f.z0, c.T1, c.V * c.share), z1 = bed(f, P, f.z0, c.T1, c.V * c.share)[0];
  out.profile = { equilibrium: Array.from({ length: 26 }, (_, k) => 330 + 10 * k).map((t) => [t, +(100 * equilibrium(t + 273.15, P, f.inert)).toFixed(2)]), bed1: one, bed2: along(z1, c.T2, c.V * (1 - c.share)), best: Array.from({ length: 25 }, (_, k) => f.z0 + (k / 24) * (0.2 - f.z0)).map((z) => [C(hottest(gas(z, f.inert).x, P, 1000)), pct(z)]) };
  console.table(out.equilibrium); console.table(out.converter);
  fs.writeFileSync(path.join(__dirname, "result-reactor.json"), JSON.stringify(out, null, 1));
}
module.exports = { Ka, activities, gas, rate, equilibrium, heat, cp, feed, bed, twoBeds, bestTwoBeds, volumeOptimal, tonnesPerDay, hottest, R };
