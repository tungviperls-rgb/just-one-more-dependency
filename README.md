[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/tungviperls-rgb/just-one-more-dependency/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/tungviperls-rgb/just-one-more-dependency/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

# Just One More Dependency

One line: the funniest thing an AI agent says to beg for exactly one more
dependency — a tiny helper package standing in for a built-in it refuses
to type by hand.

## Run it

```bash
MAKEFUN_OUTPUT_DIR=./output python3 main.py
cat ./output/entry.txt
```

The script uses only the Python standard library, validates that the entry
is a single line within the 200-character gate (counting both characters
and UTF-8 bytes), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output`), and prints it to stdout.

---

Built for [make.fun](https://make.fun/?ref=hvyk3bng) · ref=hvyk3bng
