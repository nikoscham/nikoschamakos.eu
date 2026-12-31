"""One heart or two? A Barosaurus of 20 tonnes lifts its neck. The circuit is that of circulation.py, scaled from the giraffe,
with a second heart that can be placed somewhere in the neck.
Run: sauropod.py -> result-sauropod.json. README.md says what is assumed.
     sauropod.py beat -> result-beat.json, one beat of the second heart with the neck vertical, for heart3d.py"""
import json, math, os, sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
import numpy as np
from scipy.integrate import solve_ivp
from circulation import (Animal, HERE, I_E, I_PC, I_POOL, I_QC, I_RB, I_VJ, MMHG, N_ART, RHO_G, elastance, flows, rhs, start, stored)

HEAD = 100.0                   # mean arterial pressure at the head, mmHg, as in the giraffe
BODY = 100.0                   # the least pressure that the body needs at the heart
FILL = 15.0                    # pressure that must arrive at the second heart to fill it


@dataclass(frozen=True)
class Species:
    name: str
    mass: float                # kg
    neck: float                # m
    @property
    def scale(self): return self.mass / 500                      # against the giraffe
    @property
    def rate(self): return 54 * self.scale ** -0.25              # beats per minute
    @property
    def output(self): return 16 * self.scale ** 0.75             # L/min
    @property
    def metabolism(self): return 3.4 * self.mass ** 0.75         # W, like a mammal at rest
    @property
    def pipes(self): return (self.mass / 20000) ** 0.75          # the flow to the head and the area of the vessels of the neck, against 20 tonnes


BAROSAURUS = Species("Barosaurus", 20000, 8.5)
STRESS = 23.0                  # kPa in the wall of a human left ventricle: 120 mL, 120 mmHg, 150 g


def wall_kg(ml, mmhg):
    """Muscle of a round ventricle that holds this pressure with the same stress as ours."""
    return ml * ((1 + mmhg * MMHG / 1000 / STRESS) ** 1.5 - 1) * 1.05e-3


def case(angle, place=None, head_flow=5.0, beats=150, curve=False, who=BAROSAURUS):
    """place: None for one heart, or the piece of the neck (1 to 7 of 8) where the second one sits."""
    SCALE, RATE, OUTPUT, NECK = who.scale, who.rate, who.output, who.neck
    head_flow *= who.pipes
    T, rise, q_head = 60 / RATE, NECK * math.sin(math.radians(angle)), head_flow / 0.06
    main = HEAD + RHO_G * rise if place is None else max(BODY, RHO_G * rise * place / N_ART + FILL)
    out, stroke = OUTPUT / 0.06, OUTPUT / 0.06 * T
    e_min = 0.018 / SCALE
    p = Animal(rise=rise, length=NECK, head_target=HEAD, output_target=out, rate=RATE, e_min=e_min, v0=50 * SCALE,
               r_valve=0.15 * T * e_min, c_aorta=2.3 * T * out / main, r_head=(HEAD - 4) / q_head, d_carotid=0.02 * who.pipes ** 0.5,
               c_carotid=1.5 * who.pipes * NECK / 8, a_vein=12e-4 * who.pipes, c_pool=500 * SCALE)
    y = start(p)
    y[1] = main; y[I_E] = main / (stroke / 2); y[I_RB] = main / out; y[0] = 1.3 * stroke + p.v0; y[I_POOL] = 8.4 * p.c_pool
    y[I_PC] = main - RHO_G * rise * (np.arange(N_ART) + 1) / N_ART
    if place:
        lift = HEAD + RHO_G * rise * (N_ART - place) / N_ART          # what the second heart must give
        arrive, s2 = main - RHO_G * rise * place / N_ART, q_head * T
        e2, v2 = arrive / (1.6 * s2), 0.17 * s2                       # its walls fit the pressure that fills it
        r2, c_out, c_in = 0.15 * T * e2, 2.3 * T * q_head / lift, s2 / 10
        y[I_PC][place:] = lift - RHO_G * rise * (np.arange(N_ART - place) + 1) / N_ART
        y = np.concatenate((y, [1.3 * s2 + v2, lift, lift / (s2 / 2)]))

    def second(t, y):
        pv = (e2 + (y[-1] - e2) * elastance(t, RATE)) * (y[-3] - v2)
        return pv, max(y[I0 + place - 1] - pv, 0) / r2, max(pv - y[-2], 0) / r2

    I0 = I_PC.start

    def f(t, y):
        if not place: return rhs(t, y, p, True)
        b, qc = y[:-3], y[I_QC]
        d = rhs(t, b, p, True)
        pv, q_in, q_out = second(t, y)
        dx = NECK / N_ART
        inert = 1055 * dx / (2 * math.pi / 4 * p.d_carotid ** 2) / MMHG * 1e-6
        d[I_QC.start + place] += (y[-2] - y[I0 + place - 1]) / inert   # the neck above starts from the second heart
        d[I0 + place - 1] = (qc[place - 1] - q_in) / c_in              # the blood waits in an atrium
        d[I_E] = b[I_E] * (main - y[1]) / main / T
        return np.concatenate((d, [q_in - q_out, (q_out - qc[place]) / c_out, y[-1] * (HEAD - y[I0 + N_ART - 1]) / lift / T]))

    s = solve_ivp(f, (0, beats * T), y, "LSODA", rtol=1e-6, atol=1e-5, max_step=T / 40,
                  t_eval=np.linspace((beats - 10) * T, beats * T, 4001))
    if not s.success: raise RuntimeError(s.message)
    Y = s.y.T
    mean = lambda x: float(((x[1:] + x[:-1]) / 2 * np.diff(s.t)).sum() / (s.t[-1] - s.t[0]))
    B = Y[:, :-3] if place else Y
    F = [flows(t, b, p) for t, b in zip(s.t, B)]
    plv, q_in, q_out, qh = (np.array([g[i] for g in F]) for i in (0, 2, 3, 5))
    top = np.array([g[4][0] for g in F])
    w1 = mean(plv * (q_out - q_in)) * MMHG * 1e-6
    R = {"species": who.name, "angle": angle, "place": place and place / N_ART, "rise_m": rise, "aorta_mean": mean(Y[:, 1]), "aorta_peak": float(plv.max()),
         "head_mean": mean(Y[:, I0 + N_ART - 1]), "output_l_min": mean(q_out) * 0.06, "head_flow_l_min": mean(qh) * 0.06,
         "jugular_top": mean(top), "main_watts": w1, "main_kg": wall_kg(Y[:, 0].max(), plv.max()), "second_watts": 0.0, "second_kg": 0.0,
         "second_mean_out": None, "drift_mmhg": float(Y[-1, 1] - Y[0, 1])}
    if place:
        G = np.array([second(t, y) for t, y in zip(s.t, Y)])
        R.update(second_watts=mean(G[:, 0] * (G[:, 2] - G[:, 1])) * MMHG * 1e-6, second_kg=wall_kg(Y[:, -3].max(), G[:, 0].max()),
                 second_mean_out=mean(Y[:, -2]), second_in=mean(Y[:, I0 + place - 1]),
                 second_flow_error=mean(G[:, 2]) / mean(qh) - 1)
        if abs(R["second_flow_error"]) > 0.01: raise RuntimeError(f"the second heart is not steady: {R}")
    if curve:                  # time, volume, pressure inside, flow in, flow out, pressure before and after
        return [[round(float(x), 4) for x in (t - s.t[0], y[-3], g[0], g[1], g[2], y[I0 + place - 1], y[-2])]
                for t, y, g in zip(s.t, Y, G) if t - s.t[0] <= T * 1.0001]
    R["watts"] = R["main_watts"] + R["second_watts"]; R["kg"] = R["main_kg"] + R["second_kg"]
    R["percent_of_metabolism"] = 100 * R["watts"] / 0.2 / who.metabolism   # the heart turns 20% of its energy into work
    if (abs(R["head_mean"] - HEAD) > 1.5 or (place and abs(R["aorta_mean"] / main - 1) > 0.02) or abs(R["drift_mmhg"]) > 0.5
            or abs(R["output_l_min"] / OUTPUT - 1) > 0.01): raise RuntimeError(f"did not settle: {R}")
    return R


if __name__ == "__main__":
    if sys.argv[1:] == ["beat"]:
        with open(os.path.join(HERE, "result-beat.json"), "w") as f: json.dump({"curve": case(90, 1, curve=True)}, f)
        sys.exit()
    jobs = [(a, None) for a in (0, 15, 30, 45, 60, 90)] + [(a, k) for a in (15, 30, 45, 60, 90) for k in (1, 4)]
    jobs += [(90, k) for k in (2, 6)] + [(90, k, q) for k in (None, 1) for q in (2.0, 20.0)]
    with ProcessPoolExecutor(8) as ex: R = []; F = [ex.submit(case, *j) for j in jobs]
    for j, f in zip(jobs, F):
        if f.exception(): print(j, "FAILED", f.exception()); continue
        r = f.result(); R.append({k: round(v, 3) if isinstance(v, float) else v for k, v in r.items()})
        print(f"{j!s:18} aorta {r['aorta_mean']:4.0f}  second {r['second_mean_out'] or 0:4.0f}  watts {r['main_watts']:4.0f} +{r['second_watts']:5.1f}"
              f"  muscle {r['main_kg']:4.0f} +{r['second_kg']:5.1f} kg  {r['percent_of_metabolism']:4.1f}% of metabolism  head {r['head_flow_l_min']:.1f} L/min, jugular {r['jugular_top']:.1f}")
    b = BAROSAURUS; print(f"rate {b.rate:.1f}  output {b.output:.0f} L/min  metabolism {b.metabolism:.0f} W")
    if len(R) != len(jobs): raise SystemExit("some cases failed: nothing written")
    with open(os.path.join(HERE, "result-sauropod.json"), "w") as f: json.dump(R, f, indent=1)
