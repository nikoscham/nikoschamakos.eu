# How many people can one reactor feed?

An ammonia reactor with two beds of iron catalyst, and what happens inside a pellet of the catalyst.

```
curl -o feascript.mjs https://raw.githubusercontent.com/FEAScript/FEAScript-core/d253a4e/dist/feascript-lite.esm.min.js
node experiments/ammonia/reactor.js
FEASCRIPT=$PWD/feascript.mjs node experiments/ammonia/pellet.mjs
```

They need only Node.js, and take about 20 seconds together. The first line downloads the version of FEAScript that I used, 0.5.0.

| File | What it is |
| --- | --- |
| `reactor.js` | Equilibrium, speed of the reaction and the two beds. The constants are from Månsson and Andresen (1986) |
| `pellet.mjs` | Diffusion and reaction inside a pellet, solved with FEAScript, and the reactor again with real pellets |
| `result-reactor.json`, `result-pellet.json` | The results in the post |

The reactor has no pressure drop and the catalyst does not get old. How difficult the pores of the pellet are is an assumption:
a gas moves in them at 25% of its free speed. The data of the charts about people are in `figures/ammonia/`.
