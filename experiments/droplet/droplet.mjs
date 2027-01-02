// A 2D droplet on a solid, as one closed curve. Nobody tells it its contact angle: the curve feels surface
// tension, gravity and a disjoining pressure from the solid, and the angle comes out by itself.
// The idea is from Chamakos, Kavousanakis and Papathanasiou, Soft Matter 9, 9624 (2013), and so are two details from
// their code DropS: a film between liquid and solid that is much thinner than the reach of the force, and Newton's method.
// The curve slides downhill in energy until it rests, so the resting shapes mean something, but the speeds do not.
//
// Units: the radius of the droplet when it is round is 1, and the surface tension is 1.

/** Distance from a point to the solid, and its gradient. pillars = null is a flat wall at y = 0. */
export function makeSolid(pillars) {
  if (!pillars) return (x, y, out) => { out[0] = y; out[1] = 0; out[2] = 1; };
  const { period, width, height, round } = pillars;
  const hw = width / 2 - round;
  return (x, y, out) => {
    // floor between the pillars
    out[0] = y + height; out[1] = 0; out[2] = 1;
    // nearest pillar: a box with round corners, its top at y = 0
    const dx = x - period * Math.round(x / period), side = dx < 0 ? -1 : 1;
    const qx = Math.abs(dx) - hw, qy = y + round;
    let d, gx, gy;
    if (qx > 0 && qy > 0) { const r = Math.hypot(qx, qy); d = r - round; gx = (side * qx) / r; gy = qy / r; }
    else if (qx > qy) { d = qx - round; gx = side; gy = 0; }
    else { d = qy - round; gx = 0; gy = 1; }
    if (d < out[0]) { out[0] = d; out[1] = gx; out[2] = gy; }
  };
}

export class Droplet {
  /** points: [[x, y], ...] counterclockwise. bond = density * g * R^2 / tension. angle: of the material, in degrees. */
  constructor({ points, solid, angle, bond, xi = 0.01, film = xi / 10, ds = xi / 2, area = Math.PI, powers = [4, 3] }) {
    // xi: reach of the force. film: distance where the force is zero, so the liquid rests there.
    // powers: of the repulsion and of the attraction. DropS uses 12 and 10.
    Object.assign(this, { powers, solid, bond, xi, film, ds, area, tilt: 0, pressure: 1, dt: 1e-4 });
    const c = Math.cos((angle * Math.PI) / 180);
    const [a, b] = powers;
    this.A = ((b - 1) * (a - 1) * (1 + c)) / ((a - b) * xi);
    this.x = Float64Array.from(points, (p) => p[0]);
    this.y = Float64Array.from(points, (p) => p[1]);
    this.remesh();
  }

  length() {
    const { x, y } = this; let L = 0;
    for (let i = 0, n = x.length; i < n; i++) { const j = (i + 1) % n; L += Math.hypot(x[j] - x[i], y[j] - y[i]); }
    return L;
  }

  measure() {
    const { x, y } = this; let a = 0, cx = 0, cy = 0;
    for (let i = 0, n = x.length; i < n; i++) {
      const j = (i + 1) % n, k = x[i] * y[j] - x[j] * y[i];
      a += k / 2; cx += (k * (x[i] + x[j])) / 6; cy += (k * (y[i] + y[j])) / 6;
    }
    return { area: a, cx: cx / a, cy: cy / a };
  }

  /** Equal distances between the points, about ds */
  remesh() {
    const { x, y } = this, n = x.length, L = this.length(), N = Math.round(L / this.ds);
    const X = new Float64Array(N), Y = new Float64Array(N);
    let i = 0, start = 0, seg = Math.hypot(x[1 % n] - x[0], y[1 % n] - y[0]);
    for (let k = 0; k < N; k++) {
      const s = (k * L) / N;
      while (start + seg < s && i < n - 1) { start += seg; i++; const j = (i + 1) % n; seg = Math.hypot(x[j] - x[i], y[j] - y[i]); }
      const t = Math.min(1, (s - start) / seg), j = (i + 1) % n;
      X[k] = x[i] + t * (x[j] - x[i]); Y[k] = y[i] + t * (y[j] - y[i]);
    }
    this.x = X; this.y = Y;
    this.C = new Float64Array(4 * N); this.R = new Float64Array(8 * N); this.D = new Float64Array(2 * N); this.N = new Float64Array(3 * N);
  }

  /**
   * One linear-implicit step downhill (backward Euler with one Newton iteration), with the pressure as an unknown that
   * keeps the area. The matrix is cyclic, with a 2x2 block for each point. Returns the largest move of the curve across itself.
   */
  solve(dt) {
    const { x, y, A, xi, film, bond, C, R, D, N } = this, n = x.length, m = n - 1, o = [0, 0, 0];
    const sx = bond * Math.sin(this.tilt), cy = bond * Math.cos(this.tilt), L = this.length(), k = (n / L) ** 2, p = this.pressure;
    // Border: the last point (2 unknowns) and the pressure. R keeps 4 right-hand sides for each point.
    const [rep, att] = this.powers, S = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]];
    let area = 0, pa = 0, pb = 0, pc = 0, pd = 0; // previous block of C
    let w00 = 0, w01 = 0, w10 = 0, w11 = 0; // not used for the first point
    for (let i = 0; i < n; i++) {
      const a = i ? i - 1 : m, b = i < m ? i + 1 : 0;
      const tx = x[b] - x[a], ty = y[b] - y[a], l = Math.hypot(tx, ty), nx = ty / l, ny = -tx / l;
      N[3 * i] = nx; N[3 * i + 1] = ny; N[3 * i + 2] = l / 2;
      area += (x[i] * y[b] - x[b] * y[i]) / 2;
      this.solid(x[i], y[i], o);
      const q = Math.min(2, xi / Math.max(o[0] + xi - film, 0.5 * xi)), qr = q ** rep, qa = q ** att;
      const f = A * (qr - qa) + cy * y[i] - sx * x[i], slope = (-A * q * (rep * qr - att * qa)) / xi;
      const gx = slope * o[1] - sx, gy = slope * o[2] + cy, g = p - f, e = g / l;
      const r0 = k * (x[a] - 2 * x[i] + x[b]) + g * nx, r1 = k * (y[a] - 2 * y[i] + y[b]) + g * ny;
      // Diagonal block, and the blocks of the neighbors: before = [-k, e; -e, -k], after = [-k, -e; e, -k]
      let d00 = 1 / dt + 2 * k + nx * gx, d01 = nx * gy, d10 = ny * gx, d11 = 1 / dt + 2 * k + ny * gy;
      if (i === m) { // the last point goes to the border
        S[0][0] += d00; S[0][1] += d01; S[1][0] += d10; S[1][1] += d11; S[0][2] -= nx; S[1][2] -= ny; S[0][3] += r0; S[1][3] += r1;
        this.edge = [[-k, e], [-e, -k], [-k, -e], [e, -k]];
        break;
      }
      const j = 8 * i;
      // right-hand sides: 0 = residual, 1 and 2 = last point, 3 = pressure
      let q00 = r0, q01 = 0, q02 = 0, q03 = nx, q10 = r1, q11 = 0, q12 = 0, q13 = ny;
      if (i === 0) { q01 += k; q02 -= e; q11 += e; q12 += k; }
      if (i === m - 1) { q01 += k; q02 += e; q11 -= e; q12 += k; }
      if (i > 0) { // remove the block before
        d00 -= -k * pa + e * pc; d01 -= -k * pb + e * pd; d10 -= -e * pa - k * pc; d11 -= -e * pb - k * pd;
        const u = j - 8;
        q00 -= -k * R[u] + e * R[u + 4]; q01 -= -k * R[u + 1] + e * R[u + 5]; q02 -= -k * R[u + 2] + e * R[u + 6]; q03 -= -k * R[u + 3] + e * R[u + 7];
        q10 -= -e * R[u] - k * R[u + 4]; q11 -= -e * R[u + 1] - k * R[u + 5]; q12 -= -e * R[u + 2] - k * R[u + 6]; q13 -= -e * R[u + 3] - k * R[u + 7];
      }
      const det = d00 * d11 - d01 * d10; w00 = d11 / det; w01 = -d01 / det; w10 = -d10 / det; w11 = d00 / det;
      if (i < m - 1) { pa = -w00 * k + w01 * e; pb = -w00 * e - w01 * k; pc = -w10 * k + w11 * e; pd = -w10 * e - w11 * k; } else pa = pb = pc = pd = 0;
      C[4 * i] = pa; C[4 * i + 1] = pb; C[4 * i + 2] = pc; C[4 * i + 3] = pd;
      R[j] = w00 * q00 + w01 * q10; R[j + 1] = w00 * q01 + w01 * q11; R[j + 2] = w00 * q02 + w01 * q12; R[j + 3] = w00 * q03 + w01 * q13;
      R[j + 4] = w10 * q00 + w11 * q10; R[j + 5] = w10 * q01 + w11 * q11; R[j + 6] = w10 * q02 + w11 * q12; R[j + 7] = w10 * q03 + w11 * q13;
    }
    for (let i = m - 2; i >= 0; i--) {
      const c = 4 * i, j = 8 * i, u = j + 8;
      for (let t = 0; t < 4; t++) {
        const X = R[u + t], Y = R[u + 4 + t];
        R[j + t] -= C[c] * X + C[c + 1] * Y; R[j + 4 + t] -= C[c + 2] * X + C[c + 3] * Y;
      }
    }
    // Small system for the last point and the pressure: each other point is R0 + R1 * X + R2 * Y + R3 * dp
    const last = 8 * (m - 1), E = this.edge;
    for (let row = 0; row < 2; row++) {
      const [b0, b1] = E[row], [a0, a1] = E[row + 2]; // before: point m - 1, after: point 0
      const sum = (t) => b0 * R[last + t] + b1 * R[last + 4 + t] + a0 * R[t] + a1 * R[4 + t];
      S[row][3] -= sum(0); for (let t = 1; t < 4; t++) S[row][t - 1] += sum(t);
    }
    const s2 = S[2]; s2[3] = this.area - area;
    for (let i = 0; i < m; i++) {
      const j = 8 * i, ax = N[3 * i] * N[3 * i + 2], ay = N[3 * i + 1] * N[3 * i + 2];
      s2[3] -= ax * R[j] + ay * R[j + 4];
      for (let t = 1; t < 4; t++) s2[t - 1] += ax * R[j + t] + ay * R[j + 4 + t];
    }
    s2[0] += N[3 * m] * N[3 * m + 2]; s2[1] += N[3 * m + 1] * N[3 * m + 2];
    const [X, Y, P] = solve3(S);
    let top = 0;
    for (let i = 0; i < n; i++) {
      const j = 8 * i, dx = i < m ? R[j] + R[j + 1] * X + R[j + 2] * Y + R[j + 3] * P : X, dy = i < m ? R[j + 4] + R[j + 5] * X + R[j + 6] * Y + R[j + 7] * P : Y;
      D[2 * i] = dx; D[2 * i + 1] = dy;
      const v = Math.abs(dx * N[3 * i] + dy * N[3 * i + 1]); if (v > top) top = v;
    }
    this.dp = P;
    return top;
  }

  /** Would the last solved step push the curve into the solid? */
  inside() {
    const o = [0, 0, 0], least = this.film - 0.3 * this.xi;
    for (let i = 0; i < this.x.length; i++) { this.solid(this.x[i] + this.D[2 * i], this.y[i] + this.D[2 * i + 1], o); if (o[0] < least) return true; }
    return false;
  }

  /** Run until it rests, until it has moved by `far`, or until `steps` are over. The time step follows the motion. */
  settle({ rest = 1e-5, far = Infinity, steps = 20000, most = 2 } = {}) {
    const x0 = this.measure().cx, limit = 0.25 * this.xi;
    this.dt = Math.min(this.dt, 1e-3);
    let time = 0, v = Infinity, calm = 0;
    for (let i = 1; i <= steps; i++) {
      const move = this.solve(this.dt);
      // Too far, or into the solid: try again with a shorter step
      if (!(move < 2 * limit) || this.inside()) {
        this.dt *= 0.3; if (this.dt < 1e-12) throw new Error("the curve broke"); continue; }
      for (let j = 0; j < this.x.length; j++) { this.x[j] += this.D[2 * j]; this.y[j] += this.D[2 * j + 1]; }
      this.pressure += this.dp; time += this.dt; v = move / this.dt;
      const moved = () => this.measure().cx - x0;
      // At rest: slower than `rest`, several times in a row, with long time steps
      calm = v < rest ? calm + 1 : 0;
      if (calm >= 5 && this.dt > 0.1) return { state: "rests", time, steps: i, v, moved: moved() };
      if (i % 20 === 0) {
        if (Math.abs(this.length() / this.x.length / this.ds - 1) > 0.05) this.remesh();
        if (Math.abs(moved()) > far) return { state: "slides", time, steps: i, v, moved: moved() };
      }
      this.dt = Math.min(most, this.dt * Math.max(0.3, Math.min(1.5, limit / move)));
    }
    return { state: "unsettled", time, steps, v, moved: this.measure().cx - x0 };
  }
}

/** Solves a 3x3 system with its right-hand side in the fourth column */
function solve3(M) {
  for (let i = 0; i < 3; i++) {
    let b = i; for (let r = i + 1; r < 3; r++) if (Math.abs(M[r][i]) > Math.abs(M[b][i])) b = r;
    [M[i], M[b]] = [M[b], M[i]];
    for (let r = 0; r < 3; r++) if (r !== i) { const q = M[r][i] / M[i][i]; for (let c = i; c < 4; c++) M[r][c] -= q * M[i][c]; }
  }
  return [M[0][3] / M[0][0], M[1][3] / M[1][1], M[2][3] / M[2][2]];
}

/** A circular cap with the given angle, its flat side at height y0 */
export function cap(angle, y0, count = 800) {
  const t = (angle * Math.PI) / 180, r = Math.sqrt(Math.PI / (t - Math.sin(t) * Math.cos(t)));
  const half = r * Math.sin(t), yc = y0 - r * Math.cos(t);
  const out = [];
  for (let i = 0; i <= count; i++) { const a = Math.PI / 2 - t + (2 * t * i) / count; out.push([r * Math.cos(a), yc + r * Math.sin(a)]); }
  for (let i = 1; i < 200; i++) out.push([-half + (2 * half * i) / 200, y0]);
  return out;
}

/** A droplet that has sunk between the pillars: a cap from the top of pillar -k to the top of pillar k */
export function sunk({ period, width, height }, k, xi, area = Math.PI) {
  const half = k * period, e = xi, out = [], low = [];
  for (let i = -k; i < k; i++) {
    const l = i * period + width / 2 + e, r = (i + 1) * period - width / 2 - e;
    low.push([i * period, e], [l, e], [l, e - height], [r, e - height], [r, e]);
  }
  const grooves = 2 * k * (period - width - 2 * e) * height;
  // The angle of the cap that gives the right area
  let a = 0.1, b = 3.1;
  for (let i = 0; i < 60; i++) { const t = (a + b) / 2, r = half / Math.sin(t); if (r * r * (t - Math.sin(t) * Math.cos(t)) + grooves < area) a = t; else b = t; }
  const r = half / Math.sin(a), yc = e - r * Math.cos(a);
  for (let i = 0; i < 800; i++) { const q = Math.PI / 2 - a + (2 * a * i) / 800; out.push([r * Math.cos(q), yc + r * Math.sin(q)]); }
  return out.concat(low);
}
