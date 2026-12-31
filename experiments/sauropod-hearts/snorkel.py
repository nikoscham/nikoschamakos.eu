"""The snorkel: the Barosaurus of sauropod.py stands in water with its neck vertical. Does the water help the heart?
Two ways to be there: it holds its breath, so the chest has the pressure of the water, or it breathes, so the chest has the pressure of the air.
All the pressures inside are relative to the chest, because this is what the wall of the heart feels.
Run: snorkel.py -> result-snorkel.json. README.md says what is assumed."""
import json, os
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.integrate import solve_ivp
from circulation import Animal, HERE, I_E, I_PC, I_POOL, I_RB, MMHG, N_ART, N_VEIN, RHO_G, flows, rhs, start, stored
from sauropod import BAROSAURUS, HEAD, wall_kg

WATER = 1000 * 9.81 / MMHG     # mmHg for each meter of water
AIR = 101325.0                 # Pa


def case(depth, breathes, in_chest=0.25, beats=200, who=BAROSAURUS):
    """depth: of the heart, m. in_chest: the part of the big veins that is inside the chest."""
    SCALE, RATE, OUTPUT, NECK = who.scale, who.rate, who.output, who.neck
    C_VEINS = 500 * SCALE                            # all the big veins, mL/mmHg
    R_RETURN = 5 / (OUTPUT / 0.06)                   # from the veins of the body to the chest: 5 mmHg at the normal flow
    T, out, q_head = 60 / RATE, OUTPUT / 0.06, 5 / 0.06 * who.pipes
    chest = 0.0 if breathes else WATER * depth       # against the air
    around = WATER * depth - chest                   # the water around the body, against the chest
    heights = NECK * (1 - np.arange(N_VEIN) / N_VEIN)
    tissue = 5 + WATER * np.maximum(depth - heights, 0) - chest
    main = HEAD + RHO_G * NECK - chest               # what the heart must give, at least in theory
    e_min = 0.018 / SCALE
    p = Animal(rise=NECK, length=NECK, head_target=HEAD - chest, output_target=out, rate=RATE, e_min=e_min, v0=50 * SCALE, tissue=tissue,
               r_valve=0.15 * T * e_min, c_aorta=2.3 * T * out / main, r_head=(HEAD - 4) / q_head, d_carotid=0.02 * who.pipes ** 0.5,
               c_carotid=1.5 * who.pipes * NECK / 8, a_vein=12e-4 * who.pipes, c_pool=C_VEINS * in_chest)
    c_body = C_VEINS * (1 - in_chest); stroke = out * T
    y = start(p); y[0] = 1.3 * stroke + p.v0; y[1] = main; y[I_E] = main / (stroke / 2); y[I_RB] = (main - around) / out
    y[I_PC] = main - RHO_G * NECK * (np.arange(N_ART) + 1) / N_ART
    y[I_POOL] = 8.4 * p.c_pool; y = np.append(y, 13.4 * c_body)      # the same blood in every case
    blood = lambda y: y[I_POOL - 1] + y[-1] + stored(y[:-1], p)
    # the neck vein starts almost empty in all of them, so nothing else has to be added

    def body(y):
        pool, veins = y[I_POOL - 1] / p.c_pool, around + max(y[-1], 0) / c_body
        # a vein that enters a chest with less pressure than the water collapses at the door: a waterfall
        return pool, (y[1] - veins) / y[I_RB - 1], max(veins - max(pool, around), 0) / R_RETURN

    def f(t, y):
        b = y[:-1]; d = rhs(t, b, p, True); pool, q_body, q_back = body(y); old = (b[1] - pool) / b[I_RB]
        d[1] += (old - q_body) / p.c_aorta; d[I_POOL] += q_back - old
        d[I_RB] += b[I_RB] * (q_body - old) / out * RATE / 60 / 7
        return np.append(d, q_body - q_back)

    s = solve_ivp(f, (0, beats * T), y, "LSODA", rtol=1e-6, atol=1e-5, max_step=T / 40, t_eval=np.linspace((beats - 10) * T, beats * T, 4001))
    if not s.success: raise RuntimeError(s.message)
    Y = s.y.T; mean = lambda x: float(((x[1:] + x[:-1]) / 2 * np.diff(s.t)).sum() / (s.t[-1] - s.t[0]))
    F = [flows(t, b[:-1], p) for t, b in zip(s.t, Y)]
    plv, q_in, q_out, qh = (np.array([g[i] for g in F]) for i in (0, 2, 3, 5)); watts = mean(plv * (q_out - q_in)) * MMHG * 1e-6
    R = {"species": who.name, "depth_m": depth, "breathes": breathes, "in_chest": in_chest, "heart_mmhg": mean(Y[:, 1]), "simple_sum_mmhg": main, "heart_peak": float(plv.max()),
         "against_air_mmhg": mean(Y[:, 1]) + chest, "head_mean": mean(Y[:, I_PC.stop - 1]) + chest, "head_flow_l_min": mean(qh) * 0.06,
         "output_l_min": mean(q_out) * 0.06, "watts": watts, "percent_of_metabolism": 100 * watts / 0.2 / who.metabolism,
         "muscle_kg": wall_kg(Y[:, 0].max(), plv.max()), "chest_veins_mmhg": mean(Y[:, I_POOL - 1]) / p.c_pool,
         "chest_veins_l": mean(Y[:, I_POOL - 1]) / 1000, "body_veins_l": mean(Y[:, -1]) / 1000,
         "blood_error_ml": float(blood(Y[-1]) - blood(y)), "drift_mmhg": float(Y[-1, 1] - Y[0, 1])}
    if (abs(R["head_mean"] - HEAD) > 1.5 or abs(R["output_l_min"] / OUTPUT - 1) > 0.01 or abs(R["drift_mmhg"]) > 0.5
            or abs(R["blood_error_ml"]) > 20): raise RuntimeError(f"did not settle: {R}")
    return R


def lungs(depth, who=BAROSAURUS):
    """Breathing through the neck: the muscles open the chest against the water, with each breath."""
    air = 7.69 * who.mass ** 1.041 * 53.5 * who.mass ** -0.26 / 60e6     # m3/s at rest: one breath times the breaths in a minute, mammals (Stahl, 1967)
    work = WATER * depth * MMHG * air
    return {"depth_m": depth, "mmhg": WATER * depth, "air_l_min": air * 6e4, "watts": work, "percent_of_metabolism": 100 * work / 0.2 / who.metabolism}


def breath(who=BAROSAURUS):
    """Minutes with one breath, at rest: the oxygen of the lungs and of the blood."""
    lung = 53.5 * who.mass ** 1.06 / 1000 * 0.15         # L of oxygen: full lungs, and 15% of the air can be used
    blood = 0.07 * who.mass * 0.2 * 0.7                  # 70 mL/kg of blood, 200 mL of oxygen in a liter, and 70% of it can be used
    use = who.metabolism / 20.1 * 60 / 1000              # L/min, 20.1 J for each mL
    return {"lungs_l": lung, "blood_l": blood, "use_l_min": use, "minutes": (lung + blood) / use}


def floats(depth, density, who=BAROSAURUS):
    """density: of the whole animal at the surface, with its air. All the air is soft here and shrinks with the depth."""
    flesh = who.mass / 1050; air = who.mass / (1000 * density) - flesh
    air *= AIR / (AIR + 1000 * 9.81 * depth)
    return {"depth_m": depth, "density_at_surface": density, "density": who.mass / (flesh + air) / 1000, "stones_kg": ((flesh + air) * 1000 - who.mass)}


if __name__ == "__main__":
    jobs = [(0, True)] + [(d, b) for b in (True, False) for d in (1, 2, 4, 6, 8, 8.5)] + [(8.5, b, c) for b in (True, False) for c in (0.15, 0.4)]
    with ProcessPoolExecutor(8) as ex: F = [ex.submit(case, *j) for j in jobs]
    R, bad = [], 0
    for j, f in zip(jobs, F):
        if f.exception(): print(j, "FAILED", f.exception()); bad += 1; continue
        r = f.result(); R.append(r)
        print(f"{r['depth_m']} m, {'breathes' if r['breathes'] else 'holds   '} {r['in_chest']:.2f}  heart {r['heart_mmhg']:4.0f} mmHg (sum {r['simple_sum_mmhg']:4.0f})  {r['percent_of_metabolism']:4.1f}%"
              f"  muscle {r['muscle_kg']:4.0f} kg  head {r['head_flow_l_min']:.1f} L/min  veins of the chest {r['chest_veins_mmhg']:5.1f} mmHg, {r['chest_veins_l']:4.0f} L")
    out = {"heart": R, "lungs": [lungs(d) for d in (1, 2, 4, 6, 8, 8.5)], "breath": breath(), "floats": [floats(d, q) for q in (0.8, 0.9) for d in (0, 8.5)]}
    for k in ("lungs", "breath", "floats"): print(k, json.dumps(out[k], default=float))
    if bad: raise SystemExit("some cases failed: nothing written")
    clean = lambda x: {k: round(v, 3) if isinstance(v, float) else v for k, v in x.items()}
    out = {k: clean(v) if isinstance(v, dict) else [clean(x) for x in v] for k, v in out.items()}
    with open(os.path.join(HERE, "result-snorkel.json"), "w") as f: json.dump(out, f, indent=1)
