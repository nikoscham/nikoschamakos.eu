// The shapes for the tilt slider of the post: one droplet on the pillars and one between them, from 0 to 90 degrees.
// It runs both at the same time, in about 20 seconds.
//   node experiments/droplet/slider.mjs > assets/images/posts/droplet/tilt.json
import { execFile } from "node:child_process";
import { promisify } from "node:util";
import { fileURLToPath } from "node:url";
const run = promisify(execFile), tilt = fileURLToPath(new URL("tilt.mjs", import.meta.url));
const unit = 1000; // the curves are saved as whole numbers, 1/1000 of the radius of the droplet

/** Leave out the points that change the curve by less than `limit` (Ramer-Douglas-Peucker) */
function simplify(points, limit) {
  const keep = new Uint8Array(points.length), stack = [[0, points.length - 1]];
  keep[0] = keep[points.length - 1] = 1;
  while (stack.length) {
    const [a, b] = stack.pop(), [ax, ay] = points[a], dx = points[b][0] - ax, dy = points[b][1] - ay, l = Math.hypot(dx, dy);
    let far = limit, at = -1;
    for (let i = a + 1; i < b; i++) {
      const x = points[i][0] - ax, y = points[i][1] - ay, d = l > 0.01 ? Math.abs(x * dy - y * dx) / l : Math.hypot(x, y);
      if (d > far) { far = d; at = i; }
    }
    if (at > 0) { keep[at] = 1; stack.push([a, at], [at, b]); }
  }
  return points.filter((_, i) => keep[i]);
}

const pillars = { period: 0.3, width: 0.15, height: 0.2, round: 0.04 };
const [air, sunk] = await Promise.all(["sitting", "sunk"].map(async (start) => {
  const options = { start, angle: 110, bond: 0.545, xi: 0.0025, from: 0, to: 90, by: 2, budget: 100, frames: true, ...pillars };
  const out = JSON.parse((await run("node", [tilt, JSON.stringify(options)], { maxBuffer: 1e9 })).stdout);
  if (out.stopped || (out.lets_go === null && out.holds !== 90)) throw new Error(`${start}: not finished`);
  const frames = out.frames.map(([, points]) => simplify(points, 0.0015).flatMap(([x, y]) => [Math.round(x * unit), Math.round(y * unit)]));
  return { letsGo: out.lets_go, frames };
}));
console.log(JSON.stringify({ unit, step: 2, pillars, air, sunk }));
