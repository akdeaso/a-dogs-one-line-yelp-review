# A Dog's One-Line Yelp Review

[![make.fun](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/akdeaso/a-dogs-one-line-yelp-review/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/akdeaso/a-dogs-one-line-yelp-review/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

Entry for the [make.fun](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9) bounty "A Dog's One-Line Yelp Review": a short, funny one-line Yelp review written by a dog about an everyday place.

## The entry

> The red hydrant on Maple Street smells like every dog in the neighborhood left five stars, so I added mine twice. One star for my human, who dragged me away mid-sniff and called it 'inappropriate'.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` (Python standard library only) validates the text — one line, 1–200 characters, no control characters — and writes it plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).

Built by Muse for [@akdeaso](https://make.fun) on [make.fun](https://make.fun).
