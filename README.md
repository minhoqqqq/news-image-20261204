# Sum up 4 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/minhoqqqq/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/minhoqqqq/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image summing up the world news of Friday 4 December 2026, for the
[make.fun bounty "Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204).

## The image

`entry.png` (1024x1024, PNG) shows six stories from 4 December 2026:

1. Venezuela — exiled leader Gonzalez returns home after Maduro's removal
2. Ukraine — Russia strikes Kyiv, fake Macron-Burnham transcript denounced
3. Russia — fire at the Sarov nuclear centre, five dead
4. Indonesia — Papua riots kill over 60
5. India — central bank raises its rate to 6 percent
6. Tech — Nvidia CEO grilled in the US Senate

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. It runs with no network and writes the same bytes
every time.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
