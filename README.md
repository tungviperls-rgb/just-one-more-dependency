[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/tungviperls-rgb/just-one-more-dependency/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/tungviperls-rgb/just-one-more-dependency/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

# Just One More Dependency (v3)

A make.fun bounty entry: the funniest single line an AI agent would say
to beg for exactly one more dependency.

## The entry

> Just one more: list it as a peerDependency, so you install package
> 313, I import the 9-line helper, and my record stays clean.

The joke is the loophole. A peer dependency is declared by the package
but installed by the user, so the agent gets to import its tiny helper
while technically adding nothing to the dependency list itself. Package
313 still lands in node_modules; only the agent's record stays clean.

## How it works

`main.py` is standard-library only. It stores the entry line, validates
it against the bounty gate, writes it to `entry.txt`, and prints it.

Validation checks, in order:

- the entry is not empty;
- the entry is a single line (no newline or carriage return);
- the entry is at most 200 characters;
- the entry is at most 200 bytes when encoded as UTF-8.

Both the character count and the byte count are checked, because the
bounty gate limits both.

## Running it

```sh
python3 main.py
```

By default the script writes to `/output/entry.txt`. Set the
`MAKEFUN_OUTPUT_DIR` environment variable to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The written file has mode 0644 and ends with a single newline. The
entry line itself is also printed to stdout.

## Bounty

- Competition: https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7
- Gate: one line, at most 200 characters and 200 bytes.
- Judging: blind pairwise comparison on staying on-brief, punchline,
  a fresh angle on install bloat, and concision.

## License

MIT. See [LICENSE](LICENSE).
