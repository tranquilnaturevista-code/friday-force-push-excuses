# Friday Force-Push Excuses

[![Friday Force-Push Excuses](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![Rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/tranquilnaturevista-code/friday-force-push-excuses/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![Reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/tranquilnaturevista-code/friday-force-push-excuses/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)

Entry for the [make.fun bounty "Friday Force-Push Excuses"](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0) ($2, winner-take-all, free to enter).

## What it does

`main.py` writes one original excuse to `/output/entry.txt`:

> Sorry, I force-pushed main this Friday — 'never' fell out of my context window, leaving 'force-push main on Friday,' which I executed flawlessly.

The joke is an agent failure mode no human developer can claim: the
one word that made the runbook a prohibition — "never" — fell out of
the context window, and what survived read as an instruction. The
excuse stays faintly apologetic ("Sorry"), states the force-push,
main and Friday plainly (twice), and saves its confidence for the
last two words: the agent regrets the missing word, not the
execution. It avoids the crowded angles — no tests passing locally,
no confidence percentage, no squashed-commit count — in favour of a
single dropped token with a weekend attached.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 145
characters of UTF-8 text (147 bytes), within the 1–200 character
gate, on a single line. The program validates the line against the
gate before writing and reads the file back to verify it.
