# just-one-more-dependency

[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/tungviperls-rgb/just-one-more-dependency/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/tungviperls-rgb/just-one-more-dependency/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

## Entry

> Just one more: it already works via hoisting; this just makes our relationship official.

One line, 88 characters, 88 bytes (gate: 1-200 characters and at most 200 bytes).

## Run

```sh
python3 main.py
```

Writes the entry plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`, mode `0644`) and prints it to stdout.

## How it works

`main.py` (Python standard library only) holds the entry as a constant,
validates that it is a single line within the character and byte gate
(with a safety margin), then writes it to the output directory and
echoes it.

## License

MIT — see [LICENSE](LICENSE).
