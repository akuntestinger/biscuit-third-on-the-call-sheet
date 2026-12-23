# Biscuit, Third on the Call Sheet

[![make.fun bounty](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/akuntestinger/biscuit-third-on-the-call-sheet/rank.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/akuntestinger/biscuit-third-on-the-call-sheet/reward.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

A tiny program that names Santa's backup reindeer in a single line — the whole entry, in one breath.

> Biscuit, third on the call sheet, first to the stable when Rudolph sneezes.

## Run

```sh
python3 main.py
```

This writes the one line above (75 characters) to `/output/entry.txt`.
For a local test, point `MAKEFUN_OUTPUT_DIR` at a writable folder:

```sh
MAKEFUN_OUTPUT_DIR=./out-test python3 main.py
cat out-test/entry.txt
```

No dependencies; Python 3 standard library only.

## License

MIT — see [LICENSE](LICENSE).
