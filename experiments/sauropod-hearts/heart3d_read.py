"""Reads a finished case of heart3d.py: the pressure that the blood loses in the two openings, and the old blood that stays inside.
Run: heart3d_read.py CASE [PARTICLES]"""
import glob, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy.spatial import cKDTree

RHO, MMHG = 1055.0, 133.322


def numbers(path, width):
    """The internal field, or a list of points, of an ASCII file of OpenFOAM."""
    s = open(path).read()
    if "internalField" in s:
        s = s[s.index("internalField"):]
        if s.startswith("internalField   uniform"): return np.array(re.findall(r"[-\d.e+]+", s[23:s.index(";")]), float).reshape(1, -1)
    m = re.search(r"\n(\d+)\s*\n?\(", s); n, i = int(m[1]), m.end()
    j = s.index("\n)", i)
    return np.array(s[i:j].replace("(", " ").replace(")", " ").split(), float).reshape(n, width)


class Part:
    """The mesh of one processor."""
    def __init__(self, d):
        m = d + "/constant/polyMesh/"; self.d = d; self.points = numbers(m + "points", 3)
        f = open(m + "faces").read(); self.faces = np.array(re.findall(r"3\((\d+) (\d+) (\d+)\)", f), int)
        self.owner, self.neigh = numbers(m + "owner", 1)[:, 0].astype(int), numbers(m + "neighbour", 1)[:, 0].astype(int)
        n = max(self.owner.max(), self.neigh.max()) + 1; c = [set() for _ in range(n)]
        for k, o in enumerate(self.owner): c[o].update(self.faces[k])
        for k, o in enumerate(self.neigh): c[o].update(self.faces[k])
        self.cells = np.array([sorted(s) for s in c])                  # the four corners of each cell

    def read(self, t):
        f = f"{self.d}/{t}/polyMesh/points"; x = numbers(f, 3) if os.path.exists(f) else self.points
        q = x[self.cells]; vol = abs(np.einsum("ij,ij->i", q[:, 1] - q[:, 0], np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 0]))) / 6
        g = lambda name, w: np.broadcast_to(numbers(f"{self.d}/{t}/{name}", w), (len(vol), w))
        return q.mean(axis=1), vol, g("U", 3), g("p", 1)[:, 0]


def load(case):
    parts = [Part(d) for d in sorted(glob.glob(case + "/processor[0-9]*"))]
    times = sorted((t for t in os.listdir(parts[0].d) if re.fullmatch(r"[\d.]+", t) and float(t) > 0), key=float)
    with ThreadPoolExecutor(4) as ex: frames = list(ex.map(lambda t: [np.concatenate(k) for k in zip(*(p.read(t) for p in parts))], times))
    return np.array(times, float), frames


def components(t, F, T, particles):
    """The four parts of the blood of a full heart, as MRI studies count them: did it come in during this beat, and does it leave in the next?"""
    k = int(np.argmin(abs(t - T))); f = F[k]; prob = f[1] * (f[0][:, 2] < 0); start = f[0][np.random.default_rng(2).choice(len(prob), particles, p=prob / prob.sum())]
    trees = {}
    def vel(n, x):
        if n not in trees: trees[n] = cKDTree(F[n][0])
        d, j = trees[n].query(x, 6); w = 1 / (d + 1e-6) ** 2; return (F[n][2][j] * w[..., None]).sum(1) / w.sum(1)[:, None]
    def crossed(way, until):                                              # follow the blood forward, or back in time
        x, gone, n = start.copy(), np.zeros(particles, bool), k
        while way * (until - t[n]) > 0:
            h = (t[n + way] - t[n]) / 6
            for a in np.arange(6) / 6:
                i = np.flatnonzero(~gone); p = x[i]; m = p + h / 2 * ((1 - a) * vel(n, p) + a * vel(n + way, p)); a += 1 / 12
                x[i] = p + h * ((1 - a) * vel(n, m) + a * vel(n + way, m))
            n += way; i = np.flatnonzero(~gone); d, j = trees[n].query(x[i]); far = (d > 0.006) & (x[i, 2] < 0); x[i[far]] = F[n][0][j[far]]
            gone[i[x[i, 2] > 0.002]] = True
        return gone
    leaves, came = crossed(1, T + 0.45 * T), crossed(-1, T - 0.55 * T)    # the squeeze is over at 0.4 of a beat, and the filling starts at 0.5
    return {"direct": float((came & leaves).mean()), "retained": float((came & ~leaves).mean()), "delayed": float((~came & leaves).mean()), "residual": float((~came & ~leaves).mean())}


def main(case, particles=20000):
    t, F = load(case); v = np.loadtxt(case + "/volume.txt"); T = v[-1, 0]; beats = round(t[-1] / T)
    q = np.array([np.interp(x % T if x % T > 1e-6 else T, v[:, 0], v[:, 2]) for x in t]) * 1e6      # mL/s, plus: in
    out = {"cells": len(F[0][1]), "beats": beats, "loss": []}
    def mean_p(f, low, high):                                            # mmHg, over the volume between two heights
        k = (f[0][:, 2] > low) & (f[0][:, 2] < high) if high < 0 else (f[0][:, 2] > low) & (f[0][:, 0] < 0)
        return float((f[3][k] * f[1][k]).sum() / f[1][k].sum()) * RHO / MMHG
    egg = np.array([mean_p(f, -1, -0.03) for f in F]); inlet = np.array([mean_p(f, 0.03, 1) for f in F])
    speed = np.array([np.linalg.norm(f[2], axis=1).max() for f in F])
    for b in range(beats):
        k = (t > b * T + 1e-6) & (t < (b + 1) * T + 1e-6); o, i = np.maximum(-q, 0) * k, np.maximum(q, 0) * k
        # Weighted by the flow, the part of the pressure that only speeds the blood up and down is zero over a beat
        out["loss"].append({"out_mmhg": (egg * o).sum() / o.sum(), "in_mmhg": ((inlet - egg) * i).sum() / i.sum(), "top_speed": speed[k].max()})
    # Tracers: the blood that is in the egg at the start. Which part of it is still inside after each beat?
    if particles:
        r = np.random.default_rng(1); f = F[0]; k = f[0][:, 2] < 0; prob = f[1] * k / (f[1] * k).sum()
        x = f[0][r.choice(len(prob), particles, p=prob)]; inside = np.ones(particles, bool); left = []
        trees = [cKDTree(f[0]) for f in F]
        def vel(n, x):
            d, j = trees[n].query(x, 6); w = 1 / (d + 1e-6) ** 2; return (F[n][2][j] * w[..., None]).sum(1) / w.sum(1)[:, None]
        for n in range(len(t) - 1):
            h = (t[n + 1] - t[n]) / 6
            for s in range(6):
                a = s / 6; p = x[inside]; u = (1 - a) * vel(n, p) + a * vel(n + 1, p); m = p + u * h / 2; a += 1 / 12
                p = p + h * ((1 - a) * vel(n, m) + a * vel(n + 1, m)); x[inside] = p
            near = trees[n + 1].query(x[inside])                          # a tracer that crossed the wall goes back to the nearest cell
            p = x[inside]; lost = near[0] > 0.006; p[lost & (p[:, 2] < 0)] = F[n + 1][0][near[1]][lost & (p[:, 2] < 0)]; x[inside] = p
            i = np.flatnonzero(inside); inside[i[p[:, 2] > 0.005]] = False   # it went out through a pipe
            if abs(t[n + 1] % T) < 1e-5 or abs(t[n + 1] % T - T) < 1e-5: left.append(float(inside.mean()))
        out["components"] = components(t, F, T, particles)
        out["old_blood_left"] = left; np.save(case + "/tracers.npy", x[inside])
    print(json.dumps(out, indent=1)); return out, t, q, egg, inlet


if __name__ == "__main__":
    out, t, q, egg, inlet = main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 20000)
    json.dump({**out, "t": t.tolist(), "flow": q.tolist(), "egg": egg.tolist(), "inlet": inlet.tolist()}, open(sys.argv[1] + "/read.json", "w"))
