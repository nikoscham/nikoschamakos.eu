# Figures

The data and the script behind the charts of the blog. To draw them again, with Python and nothing else:

```
python3 figures/draw.py              # all of them
python3 figures/draw.py pentium-4    # one post
```

The preview chart of each post also has a PNG version for social sites, which don't show SVG. After changing one of these
charts, make the PNG again (needs Chromium):

```
python3 figures/share.py
```

This folder is not published on the website (see `exclude` in `_config.yml`).

| Data | Where it comes from |
| --- | --- |
| `pentium-4/memory-bandwidth.csv`, `pentium-4/quake3-640.csv` | Tom's Hardware, 2001; the maeon row is my own STREAM result |
| `pentium-4/cache-curve.csv` | My own measurements on maeon |
| `dell-n5010/results.csv` | My own measurements on the second Dell. While numbers are missing, the charts are placeholders |
| `console-wars/first-vs-best.csv` | Wikipedia, "List of best-selling game consoles", read on December 30, 2026 |
| `ammonia/two-beds.csv`, `ammonia/pellet.csv` | My own simulations |
| `ammonia/population.csv` | Our World in Data, "World population with and without synthetic nitrogen fertilizers" (CC BY 4.0) |
| `ammonia/child-deaths.csv` | Our World in Data, "Global child mortality" (CC BY 4.0) |
| `ammonia/births-deaths.csv` | Our World in Data, "Births and deaths", from UN World Population Prospects 2024 (CC BY 4.0) |
| `software-axis/gap.csv` | My own count from the Debian package lists |
| `foundation/beginnings.csv` | My own simulation, 2,000 histories for each row |
| `sauropod/energy.csv` | My own simulation, from `experiments/sauropod-hearts/result-sauropod.json`; the drawing of the animal uses it too. The tree of 24 m is the middle of four fossil logs of Rainbow Draw, Utah, as a minimum height (Gee and others, 2019); its shape is mine, after today's *Araucaria* |
| `sauropod/snorkel.csv` | My own simulation, from `experiments/sauropod-hearts/result-snorkel.json` |
| `sauropod/species.csv` | My own simulation, from `experiments/sauropod-hearts/result-species.json`; the README there has the sources of the necks and the weights |
| `droplet/shapes.csv` | My own simulation, `experiments/droplet/tilt.mjs`: 2 mm, material of 110°, reach of the force 0.0025 |
| `droplet/flat.csv` | The same droplet from DropS, my PhD code, and from `experiments/droplet`, material of 139.26° |
