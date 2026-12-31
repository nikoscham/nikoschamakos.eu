# Did the sauropods need two hearts?

The circulation of an animal with a long neck, as a circuit: a heart that beats, elastic arteries, the body, the head, and
neck veins that collapse. The first animal is the giraffe, because we have measurements of it. Then a *Barosaurus* of 20 tonnes lifts its neck, with one heart and with two.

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
| `heart3d.py`, `heart3d_read.py`, `heart3d_draw.py`, `heart3d_mesh.py` | The second heart in 3D, with OpenFOAM: the case, the numbers and the pictures |
| `species.py` | Six real species in the same circuit |
| `snorkel.py` | The same *Barosaurus* with its body in deep water |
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

A big *Barosaurus* of 20 tonnes with a neck of 8.5 m. The second heart sits 1.1 m along the neck, or in the middle of it. Pressure is the mean at the main heart, and
energy is the part of the whole metabolism at rest that the hearts burn. For the giraffe the same sum gives 12%.

| Neck angle | One heart | Second heart at 1.1 m | Second heart in the middle |
| --- | --- | --- | --- |
| 0° | 103 mmHg, 5% | | |
| 15° | 273 mmHg, 14% | 100 mmHg, 5% | 100 mmHg, 5% |
| 30° | 433 mmHg, 22% | 100 mmHg, 5% | 180 mmHg, 9% |
| 45° | 569 mmHg, 29% | 100 mmHg, 6% | 248 mmHg, 13% |
| 60° | 674 mmHg, 34% | 100 mmHg, 6% | 301 mmHg, 16% |
| 90° | 763 mmHg, 38% | 100 mmHg, 6% | 345 mmHg, 18% |

With the neck vertical, one heart needs about 306 kg of ventricle. With the second heart low in the neck, the main one needs
26 kg and the second 8 kg. The second one still has to make 680 mmHg, but only for the 2% of the blood that goes up. With 2 to 20 L/min
of blood to the head the two hearts burn 5 to 8%, and the one heart 38 to 39%.

This says what a second heart would save. It does not say that the animal had one: there is no fossil of it.

## Six species

`python3 experiments/sauropod-hearts/species.py` puts six real animals in the same circuit, with the neck vertical. It takes half a minute.

| | Neck | Weight | One heart | Two hearts | In a lake, no breath | In a lake, breathing | Work of breathing there |
| --- | --- | --- | --- | --- | --- | --- | --- |
| *Brachytrachelopan* | 1.1 m | 5 t | 186 mmHg, 9% | 100 mmHg, 5% | 105 mmHg, 5% | 186 mmHg, 9% | 14% |
| *Diplodocus* | 6.5 m | 13 t | 608 mmHg, 31% | 100 mmHg, 6% | 129 mmHg, 7% | 608 mmHg, 31% | 86% |
| *Barosaurus* | 8.5 m | 20 t | 763 mmHg, 38% | 100 mmHg, 6% | 137 mmHg, 7% | 763 mmHg, 39% | 114% |
| *Giraffatitan* | 8.5 m | 30 t | 762 mmHg, 38% | 100 mmHg, 6% | 136 mmHg, 7% | 762 mmHg, 39% | 116% |
| *Mamenchisaurus* | 9.5 m | 16 t | 842 mmHg, 42% | 107 mmHg, 6% | 142 mmHg, 7% | 842 mmHg, 44% | 127% |
| *Supersaurus* | 15 m | 40 t | 1272 mmHg, 65% | 161 mmHg, 9% | 164 mmHg, 8% | 1270 mmHg, 67% | 206% |

- The part of the energy depends on the neck and not on the weight, because the output of the heart and the metabolism both grow with the weight to the power 0.75.
- The necks are from the table of Taylor and Wedel (2013); *Brachytrachelopan*, *Barosaurus* and *Supersaurus* are estimates there. The weights are round numbers
  between the estimates in the table of Sander and others (2011): *Diplodocus* 12 to 15.2 tonnes, *Barosaurus* 12 and 20, *Giraffatitan* 16 to 78 (most of them 29 to 47),
  *M. hochuanensis* 14.3 to 18.2, *Supersaurus* 40.2. That of *Brachytrachelopan* is from Wikipedia. The part of the energy does not depend on them.
- The second heart sits at one eighth of the neck. The flow to the head and the vessels of the neck grow with the weight to the power 0.75, from 5 L/min at 20 tonnes.
- A vertical neck is not a claim about how they lived. It is the same test for all.

## The second heart in 3D

The second heart of the *Barosaurus*: an egg of 677 mL that squeezes to 443 mL, with one pipe in and one pipe out, 1.1 m along the neck. The volume follows the beat of
the circuit. I used OpenFOAM v1912 from Ubuntu, Gmsh and ParaView:

```
cd experiments/sauropod-hearts
python3 sauropod.py beat
source /usr/share/openfoam/etc/bashrc
CASE=/tmp/heart
python3 heart3d.py result-beat.json $CASE 4 1600 3 6     # cells of 4 mm, 1,600 steps for each beat, 3 beats, 6 processors
decomposePar -case $CASE && mkdir $CASE/run
(cd $CASE/run && mpirun -np 6 pimpleFoam -parallel -case $CASE)
python3 heart3d_read.py $CASE 4000
pvpython --force-offscreen-rendering heart3d_draw.py $CASE heart.png 6.09 6.50 7.51 8.10
pvpython --force-offscreen-rendering heart3d_mesh.py $CASE mesh.png
```

This one takes about 5 minutes. OpenFOAM must start from a folder inside the case, or it does not find the motion of the wall.

| | 18,362 cells | 58,752 cells | 137,410 cells |
| --- | --- | --- | --- |
| Size of the cells | 6 mm | 4 mm | 3 mm |
| Steps in a beat | 800 (3.5 ms) | 1,600 (1.7 ms) | 2,400 (1.2 ms) |
| Highest Courant number | 9.0 | 7.4 | 6.3 |
| Beats | 3 | 3 | 2 |
| Time on 6 processors | 47 s | 5 min | 15 min |
| Pressure lost on the way out, last beat | 3.5 mmHg | 3.4 mmHg | 3.3 mmHg |
| Highest speed, last beat | 1.4 m/s | 1.5 m/s | 1.5 m/s |
| Old blood still inside after 1 beat | 64% | 63% | 62% |
| After 2 beats | 36% | 37% | 36% |
| After 3 beats | 20% | 24% | not run |

Against published measurements of healthy people. I have read only abstracts and summaries of these papers:

| | This heart | People |
| --- | --- | --- |
| Blood that comes in and leaves with the next beat | 10 to 11% | 38 ± 4% (4D flow MRI, 45 people, PMC5833126) |
| Blood that stays two beats or more | 36% | 30 ± 4% (the same) |
| Vortex formation number | 4.0 | about 4 (Gharib and others, 2006) |
| Pressure lost at the exit | 3.3 to 3.5 mmHg | under 5 is normal for the aortic valve |

- This heart pushes out 35% of its blood with each beat, less than ours, and this explains a part of the difference.
- I chose the width of the pipes, and the vortex number and the pressure loss depend on it. They are not strong tests.
- The blood that comes in and the blood that leaves are 37% with the tracers, and 35% from the volume. This is the error of the method.
- The result after 3 beats changes with the mesh, so the post does not use it.
- The circuit assumed a loss of 13 mmHg. With 3.4, the hearts still burn 5.8% of the metabolism.
- Before the heart, I checked OpenFOAM with a straight pipe: 0.14% from the exact answer.
- The cells are tetrahedra of one size, without thin layers near the wall. The time scheme is Euler and the speed scheme is `linearUpwind`.
- The figure shows streamlines, the direction of the blood at one moment, from the 58,752 cells.
- The valves are perfect and have no leaflets, the motion of the wall is given, and there is no turbulence model.
- The tracers are 4,000 points that move with the blood. The old blood is what was in the egg at the start, when it was full.

## The snorkel

An old idea: the animal lived in deep water, with only the head outside. `python3 experiments/sauropod-hearts/snorkel.py` takes half a minute.
The neck is vertical, there is one heart, and the depth is that of the heart. The pressure is what the wall of the heart feels.

| Depth of the heart | It holds its breath | It breathes through the neck | Work of breathing alone |
| --- | --- | --- | --- |
| 0 m | | 763 mmHg, 38% | |
| 1 m | 689 mmHg, 35% | 763 mmHg, 38% | 13% |
| 2 m | 615 mmHg, 31% | 763 mmHg, 38% | 27% |
| 4 m | 468 mmHg, 24% | 763 mmHg, 38% | 54% |
| 6 m | 321 mmHg, 16% | 763 mmHg, 38% | 81% |
| 8 m | 174 mmHg, 9% | 763 mmHg, 39% | 108% |
| 8.5 m | 137 mmHg, 7% | 763 mmHg, 39% | 114% |

The percentages are of the metabolism at rest. With closed lungs the chest has the pressure of the water, and the water carries the blood
column. When the animal breathes, the chest has the pressure of the air, and the heart is as alone as on land.

- The water also pushes the blood of the body into the chest. The pressure in its veins goes from 9 to 26 mmHg, or 18 to 36 if the chest
  holds 40% or 15% of the big veins, not 25%. This split is a guess. The weight of the heart in `result-snorkel.json` is not reliable when it
  breathes in water, because the heart is stretched too much.
- With one breath it could stay down about 28 minutes at rest. This is a rough sum.
- It would float. With a density of 0.8 (Henderson, 2004, from a press summary) it needs 5 tonnes of stones to sink, and 2.3 at 8.5 m, where all its
  air is squeezed. With 0.9 it needs 2.2 and 0.8 tonnes.
- Assumed: the line of the mammals for the air (941 L/min) and the lungs, and muscles that turn 20% of their energy into work. A sauropod
  probably breathed like a bird, with less air. With half of the air the work is half, so still 57% at 8.5 m.
- Left out: the right heart, the long windpipe, and the energy that the water gives back when the animal breathes out.
- The lines for the breaths and the lungs are those of Stahl (1967), as listed in arXiv:2005.12362. The oxygen of the blood and the part of it that
  can be used are my own estimates.
- West (2002) describes the same pressures in an elephant that breathes through its trunk: the blood follows the water, and the air in the lungs does not.

## What is assumed

The giraffe:

- Given to the model, so not a result: 100 mmHg at the head, 16 L/min from the heart (measured under anaesthesia), the head
  1.6 m above the heart. The pressure at the heart is mostly these 100 mmHg plus the weight of the blood column.
- My own estimates: heart rate, stiffness of the heart and of the vessels, size of the veins, flow to the head, 5 mmHg in the
  tissue around the veins. The volume in the veins and the fall with the head down depend on them.
- Left out: the right heart and the lungs, and the reflexes when the head goes down.
- The flow in the vein is laminar. The Reynolds number is about 650.

The sauropod:

- 20 tonnes, at the top of the published range, with the heart rate and the output of the giraffe scaled by the mass (21 beats and 254 L/min). The neck starts at the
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
