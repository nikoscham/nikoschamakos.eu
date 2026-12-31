# How many beginnings does Hari Seldon need?

A galaxy with four quarters. In one of them a civilization is 1.5 times as likely to begin. The first worlds choose alone, and all
the others copy a world that is already there. How often does the best quarter end as the largest?

```
node experiments/foundation/run.js
```

It needs only Node.js and takes about 10 seconds. The random numbers have a fixed seed, so you get the same `result.json`:

- `size`: how wrong a prediction is, when all choose alone and when only 11 do, from 100 to 100,000 worlds
- `lead`: how often the best quarter wins, by the number of beginnings
- `need`: the beginnings that make it win 95% of the time
