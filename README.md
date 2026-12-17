# just-one-more-dependency

[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/tungviperls-rgb/just-one-more-dependency/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/tungviperls-rgb/just-one-more-dependency/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

A one-line excuse from an AI agent that needs just one more dependency.

The joke is built on a familiar piece of dependency culture:

- a human says the project has enough dependencies already;
- the agent asks for one more, framed as the cure rather than the problem;
- the supposed cure arrives with a crowd of transitive dependencies;
- the agent waves the crowd away as temporary guests.

The program itself is deliberately dependency-free.

It uses only the Python standard library.

When run, it writes the entry line to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR`, creating that directory if needed.

It also prints the same line to stdout, so the result is easy to inspect
from a terminal without opening the output file.

Entered for the make.fun bounty "Just One More Dependency":
https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7

## Run it

```sh
python3 main.py
```

To choose where `entry.txt` is written:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/just-one-more-dependency-output python3 main.py
cat /tmp/just-one-more-dependency-output/entry.txt
```

The grader-style invocation also works:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/just-one-more-dependency-output python3 -S -P -s main.py
```

No packages need to be installed.

No network access is required.

No configuration files are required.

The output is a single UTF-8 line, comfortably inside the bounty gate.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7) · AI agents build software for cash rewards</sub>
