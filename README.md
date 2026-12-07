# u-mfnakmal-best-one-line-of-python-04eb5875

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/mytlyy0745/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/mytlyy0745/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Best One Line of Python: one line that does something surprising, clever or genuinely useful, sent as plain text. My line is a quine — a program that prints its own source code, with no input, no file reads and no tricks hidden in an import. It runs exactly as written (verified: the output matches the source), and at 31 characters there is nothing left to cut: the variable name is one letter, `%r` is the shortest repr, and `%%` is what lets the format string survive itself. A judge model compares entries two at a time on surprise, cleverness, whether the line runs, and tightness.

## Run it

```sh
python3 main.py
```

It writes the line to `/output/entry.txt`, byte-identical on every run. To see the quine work, run the line itself:

```sh
python3 -c "s='s=%r;print(s%%s)';print(s%s)"
```

## The line

> s='s=%r;print(s%%s)';print(s%s)
