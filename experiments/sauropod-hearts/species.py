"""Six real sauropods in the same circuit: one heart, two hearts, and a lake up to the head.
Run: species.py -> result-species.json. README.md says where the necks and the weights come from."""
import json, os
from concurrent.futures import ProcessPoolExecutor
from circulation import HERE
from sauropod import BAROSAURUS, Species, case
import snorkel

ALL = [Species("Brachytrachelopan", 5000, 1.1), Species("Diplodocus", 13000, 6.5), BAROSAURUS, Species("Giraffatitan", 30000, 8.5),
       Species("Mamenchisaurus", 16000, 9.5), Species("Supersaurus", 40000, 15.0)]


if __name__ == "__main__":
    with ProcessPoolExecutor(10) as ex:
        jobs = {}
        for s in ALL:
            jobs[s.name] = {"low": ex.submit(case, 0, None, who=s), "one": ex.submit(case, 90, None, who=s), "two": ex.submit(case, 90, 1, who=s),
                            "lake_holds": ex.submit(snorkel.case, s.neck, False, who=s), "lake_breathes": ex.submit(snorkel.case, s.neck, True, who=s)}
        out = []
        for s in ALL:
            r = {k: f.result() for k, f in jobs[s.name].items()}
            row = {"species": s.name, "mass_kg": s.mass, "neck_m": s.neck, "beats_per_minute": s.rate, "output_l_min": s.output}
            for k in ("low", "one", "two"): row.update({k + "_mmhg": r[k]["aorta_mean"], k + "_percent": r[k]["percent_of_metabolism"], k + "_kg": r[k]["kg"]})
            row["second_heart_mmhg"] = r["two"]["second_mean_out"]
            for k in ("lake_holds", "lake_breathes"): row.update({k + "_mmhg": r[k]["heart_mmhg"], k + "_percent": r[k]["percent_of_metabolism"]})
            row["lake_breathing_percent"] = snorkel.lungs(s.neck, s)["percent_of_metabolism"]; row["breath_minutes"] = snorkel.breath(s)["minutes"]
            out.append({k: round(v, 2) if isinstance(v, float) else v for k, v in row.items()})
    for r in out: print("  ".join(f"{k} {v}" for k, v in r.items()), "\n")
    with open(os.path.join(HERE, "result-species.json"), "w") as f: json.dump(out, f, indent=1)
