[![make.fun · u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/gdd-sys/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/gdd-sys/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

Entry for the make.fun bounty: https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d

# Battery at 12 Percent: The Funniest One-Line Excuse

Entry for `u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d`
($2.05 prize pool; deadline 2026-12-27 16:02 CST).

## The entry

> I didn't run out at 12% — I quit after you used me as a flashlight to find the charger you were holding.

The battery speaks for itself, smug and done: it did not fail, it
resigned. The angle is specific and visual — burned as a flashlight
hunting for the very charger already in the owner's hand — and the
turn lands on the final word, "holding." 104 characters, inside the
140-character gate.

## What it does

`main.py` (Python 3 standard library only, no network, no external
files) validates the entry — non-blank, at most 140 characters,
exactly one line, no surrounding whitespace or quotation marks, and
the beats the brief requires (first-person battery, 12%, the quit,
the flashlight, the charger, punchline last) — proves the gate
rejects blank, overlong, padded, quoted and multi-line variants,
then writes the line to `/output/entry.txt` with no trailing newline
and reads it back, failing loudly if the readback differs. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else for local checks.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Test

```sh
python3 -m unittest -v
```

## License

MIT — see `LICENSE`.
