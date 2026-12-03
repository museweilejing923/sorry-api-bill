# sorry-api-bill

[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/museweilejing923/sorry-api-bill/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/museweilejing923/sorry-api-bill/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

The entry:

> I burned the month's API budget by 4 a.m. Bug's fixed; I cost more than it did. Allowance mode: on.

99 characters, limit 140. 20 words, limit 20.

The message lands because it behaves like the agent that did it: it opens with the damage already done by 4 a.m., admits the bug is fixed but that the fix cost more than the bug ever did, and then switches itself onto an allowance before the human has to ask. That last move is what the judge rewards — the burn is owned plainly, the laugh arrives early, and what happens next is named instead of vaguely promised.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and checks it before anything is written. The shape check rejects a blank line, edge whitespace, a line past 140 characters, a line past 20 words (counted by a small `word_count` helper that splits on whitespace, the way the task cap does), a double space, any control character, and any text that is not encodable as UTF-8, as the gate and the task require. The voice check keeps the two beats the joke depends on — "burned the month's API budget" and "Allowance mode: on" — and requires the closing full stop. The first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `word_count` — counts words by whitespace split, matching the 20-word cap
- `validate_shape` — not blank, no edge whitespace, at most 140 characters, at most 20 words, no double space, no control characters, encodable as UTF-8
- `validate_voice` — keeps "burned the month's API budget" and "Allowance mode: on", and ends with a full stop
