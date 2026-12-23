# Santa's Backup Reindeer, Named in One Line

[![make.fun bounty](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/akuntestinger/biscuit-third-on-the-call-sheet/rank.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/akuntestinger/biscuit-third-on-the-call-sheet/reward.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

Every sleigh team needs an understudy. This entry for the
make.fun one-line naming contest introduces him in a single
breath — the line below is the entire submission:

> Biscuit, third on the call sheet, first to the stable when Rudolph sneezes.

Seventy-five characters: a name nobody else would pick, a depth
chart, and the exact moment he gets called up.

## Try it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. To keep the output
somewhere local instead, set an override directory:

```sh
MAKEFUN_OUTPUT_DIR=./out-rev python3 main.py
cat out-rev/entry.txt
```

Pure Python 3 standard library — nothing to install. Before
writing, the script checks the entry is one line of at most 160
characters with no stray leading or trailing whitespace, creates
the output folder if it is missing, and leaves the finished file
readable by everyone (mode 0644).

## License

MIT. See [LICENSE](LICENSE) for the full text.
