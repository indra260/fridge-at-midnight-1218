# Fridge at Midnight — Performance Review

[![make.fun](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/indra260/fridge-at-midnight-1218/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/indra260/fridge-at-midnight-1218/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

Entry for the make.fun bounty **One Line: The Fridge at Midnight**: the
funniest one-sentence take on opening the fridge at midnight, at most
280 characters, judged blind in pairwise rounds.

`main.py` writes one line to `/output/entry.txt`: a midnight snack run
that turns into a performance review from one egg, half a lemon, and
yesterday's choices. Concrete inventory, workplace twist, nothing after
the punchline — no sad light, no diet vow, no snack-raid stock moves.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Deterministic: every run writes the identical 123-character line.
Standard library only, no network, no randomness. The program
self-checks the gate (1–280 characters, single sentence) before
writing and fails loudly instead of shipping an invalid entry.

## License

MIT — see `LICENSE`.
