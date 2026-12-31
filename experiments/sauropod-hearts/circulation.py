"""The circulation of an animal with a long neck, as a circuit: one heart, the arteries, the body, the head and collapsible neck veins.
Run: circulation.py    the giraffe, four cases -> result-giraffe.json
Units inside: mmHg, mL, seconds, and meters for the lengths. README.md says which numbers are measured and which are assumed."""
import json, math, os
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
import numpy as np
from scipy.integrate import solve_ivp

MMHG = 133.322                 # Pa
RHO, MU = 1055.0, 0.004        # blood: kg/m3, Pa s
RHO_G = RHO * 9.81 / MMHG      # mmHg for each meter of height
N_ART, N_VEIN = 8, 10          # pieces of the carotid arteries and of the jugular veins


@dataclass(frozen=True)
class Animal:
    # the neck
    rise: float = 1.6          # height of the head above the heart, m (negative: head down)
    length: float = 1.9        # length of the vessels of the neck, m
    # what the body regulates: the targets of the two reflexes
    head_target: float = 100.0 # mean arterial pressure at the head, mmHg
    output_target: float = 16.0 / 0.06  # cardiac output, mL/s
    # the heart
    rate: float = 54.0         # beats per minute
    e_min: float = 0.018       # stiffness of the relaxed ventricle, mmHg/mL
    v0: float = 50.0           # volume of the ventricle at zero pressure, mL
    r_valve: float = 0.003     # mmHg s/mL
    # vessels
    c_aorta: float = 3.0       # mL/mmHg
    r_head: float = 3.4        # resistance of the head, mmHg s/mL: about 1.5 L/min
    d_carotid: float = 0.012   # diameter of each of the two carotids, m
    c_carotid: float = 0.3     # mL/mmHg, all of it
    a_vein: float = 7e-4       # area of the two round jugular veins together, m2
    k_vein: float = 0.02       # stiffness of the collapsed vein, mmHg
    tissue: float = 5.0        # pressure of the tissue around the vein, mmHg
    flat_vein: bool = True     # False: the collapsed vein is a small round pipe
    rigid_vein: bool = False   # a pipe that can not collapse: the siphon
    c_pool: float = 500.0      # the big veins of the chest, mL/mmHg
    volume: float = 5400.0     # blood that stretches the vessels, plus all the blood of the jugulars, mL


def elastance(t, rate):
    """0 to 1: how much the ventricle contracts. The systole is a third of the beat."""
    x = (t * rate / 60) % 1.0
    if x < 0.30: return 0.5 * (1 - math.cos(math.pi * x / 0.30))
    if x < 0.45: return 0.5 * (1 + math.cos(math.pi * (x - 0.30) / 0.15))
    return 0.0


def vein_pressure(a, p):
    """Pressure inside the vein, from its area relative to the round vein."""
    a = np.maximum(a, 1e-4)
    return p.tissue + p.k_vein * (a ** 20 - a ** -1.5)


def load_shape():
    """From vein.py and FEAScript: the flow through a collapsed vein, relative to a round pipe with the same area."""
    with open(os.path.join(HERE, "result-vein.json")) as f: rows = json.load(f)["shapes"]
    rows = sorted((r["area"], r["shape_factor"]) for r in rows)
    return np.array(rows).T


HERE = os.path.dirname(os.path.abspath(__file__))
SHAPE_A, SHAPE_F = load_shape()


def vein_flow(dp, a, dx, p):
    """Laminar flow in mL/s through the two jugular veins. Below the smallest area of the table the lobes only shrink,
    with the same form, so the factor stays the same."""
    one = a * p.a_vein / 2
    f = np.interp(a, SHAPE_A, SHAPE_F) if p.flat_vein else 1.0
    return 2 * f * one ** 2 * dp * MMHG / (8 * math.pi * MU * dx) * 1e6


# State: ventricle volume, aorta pressure, carotid flows, carotid pressures (the last is the head),
#        jugular volumes from the head down, volume of the pool, heart strength, body resistance
I_QC = slice(2, 2 + N_ART); I_PC = slice(2 + N_ART, 2 + 2 * N_ART)
I_VJ = slice(2 + 2 * N_ART, 2 + 2 * N_ART + N_VEIN); I_POOL, I_E, I_RB = -3, -2, -1


def flows(t, y, p):
    """All the pressures and flows at one moment."""
    v, pa, qc, pc, vj = y[0], y[1], y[I_QC], y[I_PC], y[I_VJ]
    plv = (p.e_min + (y[I_E] - p.e_min) * elastance(t, p.rate)) * (v - p.v0)
    pool = y[I_POOL] / p.c_pool
    q_in, q_out = max(pool - plv, 0) / p.r_valve, max(plv - pa, 0) / p.r_valve
    dz, dx = p.rise / N_VEIN, p.length / N_VEIN
    full = p.a_vein * dx * 1e6
    if p.rigid_vein:           # always round and full: one flow through all of it
        area = np.full(N_VEIN, p.a_vein)
        r = 2 * 8 * math.pi * MU * p.length / p.a_vein ** 2 / MMHG * 1e-6
        q = (pc[-1] - pool + RHO_G * p.rise) / (p.r_head + r)
        pj = pool - RHO_G * p.rise * (1 - np.arange(N_VEIN) / N_VEIN)
        return plv, pool, q_in, q_out, pj, max(q, 0), np.full(N_VEIN, max(q, 0))
    a = np.maximum(vj / full, 1e-4)
    pj = vein_pressure(a, p)
    q_head = max(pc[-1] - pj[0], 0) / p.r_head
    # each piece empties into the next; the area is that of the piece above; valves stop the way back
    below = np.append(pj[1:], pool)
    drop = RHO_G * dz            # the first piece starts at the height of the head
    qj = np.maximum(vein_flow(pj - below + drop, a, dx, p), 0)
    return plv, pool, q_in, q_out, pj, q_head, qj


def rhs(t, y, p, reflex):
    plv, pool, q_in, q_out, pj, q_head, qj = flows(t, y, p)
    pa, qc, pc, rb = y[1], y[I_QC], y[I_PC], y[I_RB]
    dx = p.length / N_ART
    area = 2 * math.pi / 4 * p.d_carotid ** 2
    inert = RHO * dx / area / MMHG * 1e-6
    r = 2 * 8 * math.pi * MU * dx / area ** 2 / MMHG * 1e-6   # two pipes that share the flow
    q_body = (pa - pool) / rb
    d = np.zeros_like(y)
    d[0] = q_in - q_out
    d[1] = (q_out - q_body - qc[0]) / p.c_aorta
    above = np.concatenate(([pa], pc[:-1]))
    d[I_QC] = (above - pc - RHO_G * p.rise / N_ART - r * qc) / inert
    d[I_PC] = (qc - np.append(qc[1:], q_head)) / (p.c_carotid / N_ART)
    d[I_VJ] = np.concatenate(([q_head], qj[:-1])) - qj
    d[I_POOL] = q_body + qj[-1] - q_in
    if reflex:                 # slow: the heart holds the pressure of the head, the body vessels hold the output
        d[I_E] = y[I_E] * (p.head_target - pc[-1]) / (p.head_target + RHO_G * p.rise) * p.rate / 60
        d[I_RB] = rb * ((q_body + qj[-1]) / p.output_target - 1) * p.rate / 60 / 7
    return d


def start(p):
    y = np.zeros(2 + 2 * N_ART + N_VEIN + 3)
    y[0], y[1] = 400, max(p.head_target + RHO_G * p.rise, 60)
    y[I_PC] = y[1] - RHO_G * p.rise * (np.arange(N_ART) + 1) / N_ART
    y[I_VJ] = (1.0 if p.rigid_vein else 0.1) * p.a_vein * p.length / N_VEIN * 1e6
    y[I_E], y[I_RB] = y[1] / 150, y[1] / p.output_target
    y[I_POOL] = p.volume - stored(y, p)
    return y


def stored(y, p):
    """Blood in everything except the pool."""
    return y[0] + y[1] * p.c_aorta + y[I_PC].sum() * p.c_carotid / N_ART + y[I_VJ].sum()


def reynolds(vj, q, p):
    """In one lobe of the upper half of the veins. Two veins; a collapsed one has two lobes. Below 2,000 the flow is laminar."""
    a = vj[:, :N_VEIN // 2].mean(axis=1) / (p.a_vein * p.length / N_VEIN * 1e6)
    lobes = np.where(a < 0.27, 4, 2)
    one = a * p.a_vein / lobes
    return RHO * q * 1e-6 / lobes / one * np.sqrt(4 * one / math.pi) / MU


def run(p, y, reflex, beats):
    """Run for some beats. Returns the last state and the numbers of the last ten beats."""
    T = 60 / p.rate
    s = solve_ivp(rhs, (0, beats * T), y, "LSODA", args=(p, reflex), rtol=1e-6, atol=1e-5, max_step=T / 40,
                  t_eval=np.linspace((beats - 10) * T, beats * T, 4001))
    if not s.success: raise RuntimeError(s.message)
    Y = s.y.T
    F = [flows(t, y, p) for t, y in zip(s.t, Y)]
    mean = lambda x: float(((x[1:] + x[:-1]) / 2 * np.diff(s.t)).sum() / (s.t[-1] - s.t[0]))
    plv, q_out, q_head = (np.array([f[i] for f in F]) for i in (0, 3, 5))
    pj = np.array([f[4] for f in F])
    out = {
        "aorta_mean": mean(Y[:, 1]), "aorta_systolic": float(Y[:, 1].max()), "aorta_diastolic": float(Y[:, 1].min()),
        "head_mean": mean(Y[:, I_PC][:, -1]), "output_l_min": mean(q_out) * 0.06, "stroke_ml": mean(q_out) * T,
        "head_flow_l_min": mean(q_head) * 0.06, "jugular_top": mean(pj[:, 0]), "jugular_low": mean(pj[:, -1]),
        "jugular": [round(mean(pj[:, i]), 1) for i in range(N_VEIN)],
        "jugular_reynolds": mean(reynolds(Y[:, I_VJ], q_head, p)), "jugular_ml": mean(Y[:, I_VJ].sum(axis=1)), "pool": mean(Y[:, I_POOL]) / p.c_pool,
        "heart_watts": mean(plv * q_out) * MMHG * 1e-6, "strength": float(Y[-1, I_E]), "r_body": float(Y[-1, I_RB]),
        "blood_error_ml": float(Y[-1, I_POOL] + stored(Y[-1], p) - p.volume),
        "drift_mmhg": float(Y[-1, 1] - Y[0, 1]),
    }
    if reflex and (abs(out["head_mean"] - p.head_target) > 1 or abs(out["output_l_min"] / 0.06 / p.output_target - 1) > 0.01):
        raise RuntimeError(f"the reflex did not settle: {out}")
    if abs(out["drift_mmhg"]) > 0.5 or abs(out["blood_error_ml"]) > 1: raise RuntimeError(f"not steady: {out}")
    return Y[-1], out


def giraffe():
    up = Animal()
    y, a = run(up, start(up), True, 150)
    # head down to drink: the same heart and the same vessels, with no reflex
    down = replace(up, rise=-1.3)
    # the siphon: veins like a steel pipe, and a heart that gives the same flow to the head. The blood of the full pipe is added
    pipe = replace(up, rigid_vein=True, head_target=up.head_target - a["jugular_top"] + a["pool"] - RHO_G * up.rise,
                   volume=up.volume + up.a_vein * up.length * 1e6 - a["jugular_ml"])
    # the vein as a small round pipe, to see what the real section changes
    small = replace(up, flat_vein=False)
    jobs = {"head down, no reflex": (down, y, False, 100), "head up, siphon": (pipe, start(pipe), True, 150),
            "head up, round vein": (small, y, True, 150)}
    with ProcessPoolExecutor(3) as ex:
        jobs = {n: ex.submit(run, *j) for n, j in jobs.items()}
        return {"head up": a, **{n: j.result()[1] for n, j in jobs.items()}}


if __name__ == "__main__":
    R = giraffe()
    keys = [k for k in R["head up"] if k != "jugular"]
    print(f"{'':18}" + "".join(f"{n:>23}" for n in R))
    for k in keys: print(f"{k:18}" + "".join(f"{r[k]:23.2f}" for r in R.values()))
    for n, r in R.items(): print("jugular, from the head to the heart |", n, "|", r["jugular"])
    R = {n: {k: v if k == "jugular" else round(v, 3) for k, v in r.items()} for n, r in R.items()}
    with open(os.path.join(HERE, "result-giraffe.json"), "w") as f: json.dump(R, f, indent=1)
