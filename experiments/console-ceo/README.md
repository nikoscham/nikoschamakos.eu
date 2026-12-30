# Can a language model run Sega?

A local language model takes six real decisions of console companies, from the facts of that time. It gets each one with
invented names, and again with the real names and the year. Every question is asked in both orders and with two wordings,
because the model prefers answer B. In the end it tries to guess the real companies.

Run it with a llama.cpp server on port 8123:

```
llama-server -m Qwen3-8B-Q4_K_M.gguf -c 12288 -np 4 --port 8123
python3 experiments/console-ceo/ceo.py qwen3
```

To let the model think first, with a limit of 6,000 tokens (in 8 GB of memory it can do two answers at a time):

```
llama-server -m Qwen3-8B-Q4_K_M.gguf -c 14336 -np 2 --port 8123 \
  --reasoning-budget 6000 --reasoning-budget-message "I have to answer now."
THINK_TOKENS=6600 python3 experiments/console-ceo/ceo.py qwen3-long think
```

The runs of December 30, 2026, all with Q4_K_M files on an Intel Arc A750, except the first one:

| File | Model |
| --- | --- |
| `result-qwen3-cpu.json` | Qwen3-8B, on the CPU |
| `result-qwen3.json` | Qwen3-8B |
| `result-llama31.json` | Llama 3.1 8B Instruct |
| `result-mistral.json` | Mistral 7B Instruct v0.3 |
| `result-qwen3-think.json` | Qwen3-8B, thinking up to 1,800 tokens; 10 of the 24 answers were cut |
| `result-qwen3-long-think.json` | Qwen3-8B, thinking up to 6,000 tokens; 3 of the 24 answers were cut |

`votes_for_taken` is how many of the four versions chose what the company really did, and `better` is the choice that worked out
better, in my judgment. The post uses the runs with invented names.

The limits: small models, six decisions, and the questions were written by somebody who knew the result.
