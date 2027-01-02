// Tilt one droplet in steps until it lets go. Prints one line of JSON.
//   node tilt.mjs '{"start":"sitting","angle":110,"bond":0.545,"from":0,"to":90,"by":5}'
// "shapes":true adds the curve of the last angle where it holds, and "frames":true the curves of all of them.
// Lengths in radii of the round droplet. Every length of the pillars is multiplied by `scale`.
import { Droplet, makeSolid, cap, sunk } from "./droplet.mjs";
const o = { start: "sitting", angle: 110, bond: 0.545, xi: 0.02, period: 0.3, width: 0.15, height: 0.2, round: 0.04, from: 5, to: 90, by: 5, scale: 1, budget: 50, shapes: false, frames: false, ...JSON.parse(process.argv[2] ?? "{}") };
for (const k of ["period", "width", "height", "round"]) o[k] *= o.scale; // smaller or larger pillars of the same shape
const film = o.film ?? o.xi / 10;
const t0 = Date.now(), pillars = o.start === "flat" ? null : o;
const points = o.start === "sunk" ? sunk(o, o.k ?? Math.round(0.9 / o.period), film) : cap(o.start === "flat" ? o.angle : 150, film);
const d = new Droplet({ points, solid: makeSolid(pillars), angle: o.angle, bond: o.bond, xi: o.xi, film, ds: o.ds ?? o.xi / 2 });
const shape = () => Array.from(d.x, (x, i) => [+x.toFixed(3), +d.y[i].toFixed(3)]);
const level = d.settle(), rows = [], shapes = { level: shape() }, frames = [];
// How deep the droplet reaches between the pillars
const depth = () => +(-Math.min(...d.y)).toFixed(3);
const out = { start: o.start, angle: o.angle, bond: o.bond, period: o.period, width: o.width, xi: o.xi, film, level: level.state, depth: depth(), lets_go: null, holds: 0 };
for (let t = o.from; t <= o.to; t += o.by) {
  if ((Date.now() - t0) / 1000 > o.budget) { out.stopped = "time"; break; }
  d.tilt = (t * Math.PI) / 180;
  const r = d.settle({ far: 2 });
  rows.push([t, r.state, +r.moved.toFixed(3), +r.v.toFixed(4), depth()]);
  if (r.state === "slides") { out.lets_go = t; break; }
  if (r.state === "rests") { out.holds = t; shapes.last = shape(); if (o.frames) frames.push([t, shapes.last]); } // "unsettled" counts as neither
}
out.rows = rows; out.seconds = (Date.now() - t0) / 1000;
if (o.shapes) out.shapes = shapes;
if (o.frames) out.frames = frames;
console.log(JSON.stringify(out));
