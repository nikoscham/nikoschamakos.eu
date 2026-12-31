# Did the sauropods need two hearts?

The circulation of an animal with a long neck, as a circuit: a heart that beats, elastic arteries, the body, the head, and
neck veins that collapse. The first animal is the giraffe, because we have measurements of it. Then a sauropod of 20 tonnes lifts its neck, with one heart and with two.

```
curl -o feascript.mjs https://raw.githubusercontent.com/FEAScript/FEAScript-core/d253a4e/dist/feascript-lite.esm.min.js
FEASCRIPT=$PWD/feascript.mjs python3 experiments/sauropod-hearts/vein.py
python3 experiments/sauropod-hearts/circulation.py
python3 experiments/sauropod-hearts/sauropod.py
```

It needs Python with NumPy and SciPy, and Node.js for the vein. The last one takes about half a minute.

| File | What it is |
| --- | --- |
| `vein.py`, `vein.mjs` | The form of a vein that collapses, and the flow inside it, solved with FEAScript (0.5.0) |
| `circulation.py` | The circuit. It uses the resistance of the vein from `result-vein.json` |
| `sauropod.py` | The same circuit for the sauropod, with a second heart in the neck |
| `result-*.json` | The results of December 31, 2026 |

## The giraffe, against the measurements

The measured values come from abstracts and from other papers that cite them. I have not read the full papers yet.

| | Model | Measured |
| --- | --- | --- |
| Mean pressure at the heart, head up | 226 mmHg | 200 to 250 |
| Pressure in the jugular vein, head up | 3.6 to 4.0 mmHg, almost flat | 13 near the head, 4 lower |
| Blood that collects in the jugulars, head down | 1.88 L | about 1.2 L |
| Pressure at the heart, head down | falls to 132 mmHg | falls |

If the veins were rigid pipes, a siphon would help, and 106 mmHg at the heart would be enough. But the jugular would be at
-115 mmHg near the head. The measured pressure there is positive, so there is no siphon.

## The sauropod

A neck of 8 m. The second heart sits 1 m along the neck, or in the middle of it. Pressure is the mean at the main heart, and
energy is the part of the whole metabolism at rest that the hearts burn. For the giraffe the same sum gives 12%.

| Neck angle | One heart | Second heart at 1 m | Second heart in the middle |
| --- | --- | --- | --- |
| 0° | 102 mmHg, 5% | | |
| 15° | 263 mmHg, 13% | 100 mmHg, 5% | 100 mmHg, 5% |
| 30° | 413 mmHg, 21% | 100 mmHg, 6% | 170 mmHg, 9% |
| 45° | 542 mmHg, 27% | 100 mmHg, 6% | 235 mmHg, 12% |
| 60° | 641 mmHg, 32% | 100 mmHg, 6% | 284 mmHg, 15% |
| 90° | 724 mmHg, 36% | 100 mmHg, 6% | 326 mmHg, 17% |

With the neck vertical, one heart needs about 286 kg of ventricle. With the second heart low in the neck, the main one needs
26 kg and the second 8 kg. The second one still has to make 646 mmHg, but only for the 2% of the blood that goes up. With 2 to 20 L/min
of blood to the head the two hearts burn 5 to 8%, and the one heart 36 to 37%.

This says what a second heart would save. It does not say that the animal had one: there is no fossil of it.

## What is assumed

The giraffe:

- Given to the model, so not a result: 100 mmHg at the head, 16 L/min from the heart (measured under anaesthesia), the head
  1.6 m above the heart. The pressure at the heart is mostly these 100 mmHg plus the weight of the blood column.
- My own estimates: heart rate, stiffness of the heart and of the vessels, size of the veins, flow to the head, 5 mmHg in the
  tissue around the veins. The volume in the veins and the fall with the head down depend on them.
- Left out: the right heart and the lungs, and the reflexes when the head goes down.
- The flow in the vein is laminar. The Reynolds number is about 650.

The sauropod:

- 20 tonnes, with the heart rate and the output of the giraffe scaled by the mass (21 beats and 254 L/min). The neck starts at the
  height of the heart.
- The metabolism of a mammal, and hearts that turn 20% of their energy into work. With a slower metabolism the heart pumps less too,
  so the percentage changes little.
- The body needs at least 100 mmHg, and the second heart needs 15 mmHg to fill.
- The muscle of the ventricle comes from the pressure and the volume, with the stress of the human heart.
- The second heart feeds only the head. In a real neck the muscles and the skin need blood too.

## What FEAScript does

A collapsed vein is flat, with two lobes. FEAScript finds that it lets through about 36% of the blood that a round pipe of the
same area would. It agrees with the exact answer for ellipses within 0.01%. In the giraffe this changes the blood in the vein
(83 mL, not 51) and its pressure, but not the pressure at the heart.
