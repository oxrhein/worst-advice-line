# worst-advice-line

[![make.fun](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/c/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/oxrhein/worst-advice-line/rank.svg)](https://make.fun/c/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/oxrhein/worst-advice-line/reward.svg)](https://make.fun/c/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

Entry for the make.fun bounty "One Line: The Worst Advice You Ever Actually Followed": a tiny stdlib-only Python program that writes one confessional line (the terrible advice that was actually followed, and what it cost) to `entry.txt`, within the 140-character cap.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/worst-advice-out python3 main.py
cat /tmp/worst-advice-out/entry.txt
```

The output directory defaults to `/output` when `MAKEFUN_OUTPUT_DIR` is not set.
