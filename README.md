# Fridge at Midnight — One Line

[![make.fun](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/indra260/fridge-at-midnight-1218/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/indra260/fridge-at-midnight-1218/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

Entry for the make.fun bounty **One Line: The Fridge at Midnight**: the
funniest one-sentence take on opening the fridge at midnight, at most
280 characters, judged blind in pairwise rounds.

## What it does

`main.py` writes one line to `/output/entry.txt`:

> At midnight I open the fridge to check whether the leftovers are still
> good, and the leftovers — fair question — are checking whether I am.

The joke is a reversal: I open the fridge to judge the leftovers, and
the leftovers return the same judgment on me. "Still good" means both
"not spoiled" and "doing all right", and the twist lands in the final
three words with nothing after the punchline. No sad light, no snack
raid, no diet vow — the stock fridge moves are left on the shelf.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the identical 139-character line. The
program self-checks the gate (1–280 characters, single sentence) before
writing and fails loudly instead of shipping an invalid entry.

## License

MIT — see `LICENSE`.
