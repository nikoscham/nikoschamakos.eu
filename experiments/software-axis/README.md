# Does software have an axis?

For 11 releases of Debian, from 2005 to 2025: which programs of the PC exist for another processor too?

```
node experiments/software-axis/analyse.js
node experiments/software-axis/wheat.js
```

They need only Node.js and take a few seconds. To start from the package lists of Debian, about 400 MB, with Python:

```
python3 experiments/software-axis/build-data.py lists
python3 experiments/software-axis/waiting.py lists experiments/software-axis/debian.json
```

| File | What it is |
| --- | --- |
| `analyse.js`, `result.json` | Tables 1 and 3 of the post, and the strength of the axis |
| `wheat.js` | Table 2, the crop that adapts slowly |
| `waiting.py`, `result-waiting.json` | The programs that wait for another missing program. I looked for this after I saw the results |
| `build-data.py`, `debian.json` | The data: the name of each program, and in which releases it exists for each processor |

The lists were downloaded from archive.debian.org and deb.debian.org on December 30, 2026. The newest releases still get updates, so
a new download can differ a little.
