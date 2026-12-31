"""The section of a neck vein that collapses: its form, and how easily the blood goes through it.
The vein is a thin elastic ring that bends and does not stretch. For each area we find the form with the least bending,
where the walls can touch but not cross. Then FEAScript (vein.mjs) solves the flow inside.
Run: FEASCRIPT=/path/to/feascript.esm.js python3 vein.py -> result-vein.json"""
import json, math, os, subprocess
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
N = 60                         # pieces of a quarter of the ring; the radius of the round vein is 1
DS = math.pi / 2 / N


def points(th):
    """The wall from the middle of the section (x = 0) to its tip (y = 0), from the direction of each piece."""
    x = np.concatenate(([0], np.cumsum(np.cos(th)) * DS))
    y = np.concatenate((np.cumsum(np.sin(th)[::-1])[::-1] * DS, [0]))
    return x, y


def area(th):
    x, y = points(th)
    return ((y[1:] + y[:-1]) / 2 * np.diff(x)).sum() * 4 / math.pi


def bending(th):
    d = np.diff(th)
    return (d ** 2).sum() + 2 * th[0] ** 2 + 2 * (math.pi / 2 - th[-1]) ** 2


def ring(target, guess):
    r = minimize(bending, guess, method="SLSQP", options={"maxiter": 500, "ftol": 1e-10}, constraints=[
        {"type": "eq", "fun": lambda t: area(t) - target}, {"type": "ineq", "fun": lambda t: points(t)[1][:-1]}])
    if not r.success: raise RuntimeError(f"area {target}: {r.message}")
    return r.x


def flow(walls, fine=1.0):
    """The integral of the speed over the whole section, for each quarter section."""
    jobs = [{"wall": np.column_stack(w).tolist(), "size": fine * float(w[1].max()) / 6} for w in walls]
    r = subprocess.run(["node", os.path.join(HERE, "vein.mjs")], input=json.dumps(jobs), capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr)
    out = []
    for m in json.loads(r.stdout):
        x, y, w = (np.array(m[k]) for k in "xyw")
        t = np.array(m["triangles"]) - 1
        a, b, c = t[:, 0], t[:, 2], t[:, 5]        # corners; the nodes 1, 3 and 4 are the middles of the sides
        assert np.allclose(x[t[:, 1]], (x[a] + x[b]) / 2) and np.allclose(x[t[:, 3]], (x[a] + x[c]) / 2)
        size = abs((x[b] - x[a]) * (y[c] - y[a]) - (x[c] - x[a]) * (y[b] - y[a])) / 2
        out.append(4 * float((size * w[t[:, [1, 3, 4]]].mean(axis=1)).sum()))
    return out


if __name__ == "__main__":
    # check: the flow through an ellipse has an exact answer
    s = np.linspace(0, math.pi / 2, 81)
    ell = [(1.0, 1.0), (1.3, 0.6), (1.5, 0.2)]
    got = flow([(a * np.sin(s), np.append(b * np.cos(s[:-1]), 0)) for a, b in ell])
    checks = []
    for (a, b), g in zip(ell, got):
        exact = math.pi * a ** 3 * b ** 3 / (4 * (a * a + b * b))
        checks.append({"ellipse": [a, b], "feascript": round(g, 5), "exact": round(exact, 5), "error_percent": round(100 * (g / exact - 1), 2)})
        print(checks[-1])
    th, forms = (np.arange(N) + 0.5) * DS, []
    th = th - 0.05 * np.sin(2 * th)
    for a in (0.95, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.25, 0.2, 0.15, 0.12, 0.1):
        th = ring(a, th); x, y = points(th)
        i = int(np.argmax(y > 0.004)) if y[0] < 0.004 else 0   # the part where the walls touch carries no flow
        forms.append((a, x, y, i))
    walls = [(x[i:], y[i:]) for _, x, y, i in forms]
    rows = [{"area": 1.0, "gap": 1.0, "shape_factor": 1.0}]
    for (a, x, y, i), g, g2 in zip(forms, flow(walls), flow(walls, 0.6)):
        round_pipe = math.pi / 8 * a * a           # a round pipe with the same area
        rows.append({"area": a, "gap": round(float(y[0]), 3), "shape_factor": round(g2 / round_pipe, 4),
                     "mesh_change_percent": round(100 * (g / g2 - 1), 2), "x": np.round(x, 4).tolist(), "y": np.round(y, 4).tolist()})
        print({k: v for k, v in rows[-1].items() if k not in "xy"})
    with open(os.path.join(HERE, "result-vein.json"), "w") as f: json.dump({"ellipses": checks, "shapes": rows}, f)
