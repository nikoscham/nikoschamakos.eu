# Can a language model run Sega?

A local language model takes six real decisions of console companies, from the facts of that time. It gets each one with
invented names, and again with the real names and the year. Every question is asked in both orders and with two wordings,
because the model prefers answer B. In the end it tries to guess the real companies.

Run it with a llama.cpp server on port 8123:

```
llama-server -m Qwen3-8B-Q4_K_M.gguf -c 6144 -np 4 --port 8123
python3 experiments/console-ceo/ceo.py
```

`result.json` is the run of December 30, 2026, with Qwen3-8B (Q4_K_M), on the CPU, without thinking. `votes_for_taken` is how
many of the four versions chose what the company really did, and `better` is the choice that worked out better, in my judgment.

The limits: one small model, six decisions, and the questions were written by somebody who knew the result.
