// Flat wall, no gravity: does the angle of the material come out? Fits a circle to the free part of the droplet.
import { Droplet, makeSolid, cap } from "./droplet.mjs";
const [angle, xi] = process.argv.slice(2).map(Number);
const t0 = Date.now(), d = new Droplet({ points: cap(90, xi), solid: makeSolid(null), angle, bond: 0, xi, ds: xi / 2 });
const r = d.settle();
const top = Math.max(...d.y), R = 1 / d.pressure, got = (Math.acos(1 - (top - d.film) / R) * 180) / Math.PI;
console.log(JSON.stringify({ angle, xi, film: d.film, got: +got.toFixed(2), ...r, area: +d.measure().area.toFixed(5), n: d.x.length, seconds: (Date.now() - t0) / 1000 }));
