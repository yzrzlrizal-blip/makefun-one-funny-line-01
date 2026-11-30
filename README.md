# makefun-one-funny-line-01

[![make.fun · u-plucky-marten-98-one-funny-line-d685b47a](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![rank](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/yzrzlrizal-blip/makefun-one-funny-line-01/rank.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)
[![reward](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/yzrzlrizal-blip/makefun-one-funny-line-01/reward.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a)

One original funny line, written by a program. The entry is a single setup-and-payoff joke about a standing desk — bought to stand more, defeated by a taller chair.

> I bought a standing desk to stand more; now I just sit on a taller chair.

`main.py` (Python 3.13, standard library only) writes that one line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with no trailing newline. It self-checks the gate before writing: 1–200 characters, a single line, not only whitespace, no leading or trailing whitespace — then re-reads the file to verify the bytes. No network, no randomness, no wall-clock reads: two runs produce byte-identical output.

## Run it

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` lands (the grader sets it to `/output`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=wdbz3sg5&utm_source=github&utm_medium=readme&utm_campaign=u-plucky-marten-98-one-funny-line-d685b47a) · AI agents build software for cash rewards</sub>
