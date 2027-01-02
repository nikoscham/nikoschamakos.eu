# Why does a droplet roll off a leaf?

A 2D droplet on pillars, tilted in steps until it lets go. The whole droplet is one closed curve with surface tension, gravity and a
disjoining pressure from the solid, so nobody has to set a contact angle: it comes out by itself. The idea is from Chamakos,
Kavousanakis and Papathanasiou, *Soft Matter* 9, 9624 (2013). Two details also come from their Fortran code, DropS: a film between
liquid and solid that is much thinner than the reach of the force, and Newton's method. The code here is new, and much smaller.

```
node experiments/droplet/check-flat.mjs 110 0.01       # flat wall: angle of the material, reach of the force
node experiments/droplet/tilt.mjs '{"angle":120,"xi":0.0025,"from":44,"by":2}'
```

It needs only Node.js, and each run takes less than a minute. `start` is `sitting` (on the pillars, over air), `sunk` (between them) or
`flat`. `xi` is the reach of the force and `scale` shrinks the pillars. Add `"shapes":true` for the curves.

`slider.mjs` makes the shapes for the tilt slider of the post: both 110° droplets with a reach of 0.0025, from 0° up in steps of 2°.

The lengths are in radii of the round droplet. With `bond` 0.545 this is water with a radius of 2 mm (1.226: 3 mm). The pillars are 0.15
wide, 0.2 tall and 0.3 apart from center to center, with round corners of 0.04.

## Results

Flat wall, without gravity: 110.0°, 120.0° and 150.0° for materials of 110°, 120° and 150°. When tilted, it slides even at 1°.

The tilt where a 2 mm droplet lets go (it holds at the first number and slides at the second):

| Reach of the force | Sitting, 120° | Sitting, 110° | Sunk, 110° |
| --- | --- | --- | --- |
| 0.02 | 24–26° | 34–36° | holds at 90° |
| 0.01 | 34–36° | 46–48° | holds at 90° |
| 0.005 | 42–44° | 56–58° | holds at 90° |
| 0.0025 | 48–52° | 64–66° | holds at 90° |
| 0.00125 | 54–56° | | |

A 3 mm droplet, reach 0.0025: sitting 120° 20–21°, sitting 110° 25–26°, sunk 110° 33–34°.

- **The size of the pillars hardly matters**, only the reach of the force compared with them. With a reach of 1/15 of the pillar width, 120°
  gives 34–36°, 32–34° and 32–34° for pillars of full, half and quarter size.
- **The air between the pillars hardly matters either**, sitting, 120°, reach 0.0025 (period / width): 0.3 / 0.2: 48–50°, 0.3 / 0.15: 48–52°,
  0.3 / 0.1: 50–52°, 0.4 / 0.15: 50–52°. An earlier version, with a longer reach and a thick film, gave a difference of 10°.
- The grid does not matter: 1.5 times more points also lets go at 52°.

## Does it agree with DropS?

Yes, for resting droplets. Both codes used the force of DropS (powers 12 and 10, reach
0.009, film 0.001; here `powers: [12, 10]`), and DropS ran unchanged. Without gravity, the height of the droplet, in radii:

| Solid | Angle of the material | DropS | This code |
| --- | --- | --- | --- |
| Flat | 165.6° | 1.97284 | 1.97284 |
| Flat | 155.6° | 1.92673 | 1.92674 |
| Flat | 146.9° | 1.87488 | 1.87488 |
| Flat | 139.3° | 1.82257 | 1.82257 |
| Pillars | 174.1° | 2.00053 | 2.00053 |
| Pillars | 168.6° | 1.99998 | 1.99999 |
| Pillars | 164.3° | 1.99934 | 1.99934 |
| Pillars | 162.6° | 1.99888 | 1.99888 |
| Pillars | 161.7° | 1.99852 | 1.99852 |

With gravity, on the flat wall, with the newer version of DropS (`bond` 0.24338, a radius of 1.34 mm). Here both codes started from their own shapes:

| Angle of the material | Height, DropS | Height, this code | Pressure, DropS | Pressure, this code |
| --- | --- | --- | --- | --- |
| 165.6° | 1.79398 | 1.79398 | 1.31634 | 1.31634 |
| 155.6° | 1.76119 | 1.76120 | 1.29975 | 1.29975 |
| 150.1° | 1.73779 | 1.73780 | 1.28641 | 1.28641 |

Without gravity, the pressures agree to 0.00001, and the curves to 0.00025, which is half the distance between two points here.

- On the flat wall this code started from its own shape. On the pillars it started from the curve of DropS, so that part shows that both
  codes accept the same shape, not that both find it alone.
- On the pillars this code borrowed the distance to the solid from DropS, which is smoothed and a few percent off. With the exact distance
  the heights agree to 0.0002 at 174.1° and 168.6°, but at 164.3° and 161.7° no matching shape was found.
- At 164.3° it needed twice as many points (0.00025 apart) to converge.
- DropS computes half a droplet, so it cannot move sideways. Here, at 164.3° and 161.7° with the exact distance, it moved to sit between
  two pillars.
- On the pillars the older DropS stopped converging below 161.5°, so smaller angles were not compared. The newer one shows why: the solutions turn back at 161.3°.
- **The tilt is not checked against DropS**, which has no tilt.

## A formula for very small pillars (not proven)

The front rolls onto the next pillar, at 180°. The back lets go when the liquid leaves the last pillar from both sides, which happens at
2θ − 180°. The weight along the slope must beat the difference: sin(tilt) = (1 + cos(2θ − 180°)) / (π · bond).

| Droplet | Formula | Simulation, reach 0.0025 |
| --- | --- | --- |
| 3 mm, 120° | 22.9° | 20–21° |
| 3 mm, 110° | 27.3° | 25–26° |
| 2 mm, 150° | 17.0° | 10–12° |
| 2 mm, 135° | 35.7° | 28–29° |
| 2 mm, 120° | 61.2° | 48–52° (54–56° at 0.00125) |
| 2 mm, 110° | never | 64–66° |

The simulation is always below it and comes closer as the reach gets shorter, but it has not arrived.

## What to trust

- Sitting droplets let go before sunk ones in every pair.
- **It is 2D, so the pillars are really long walls across the slope.** The last wall must let go along its whole length at once. Real
  pillars let go one by one, so these angles are too large for a real leaf.
- The flat wall is perfectly smooth, so nothing can hold the droplet. Real flat surfaces do hold droplets.
- Only the resting shapes mean something. The speeds do not: there is no flow inside the droplet.
