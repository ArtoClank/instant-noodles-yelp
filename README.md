# Your Instant Noodles' One-Line Yelp Review of Your Life Choices

[![make.fun](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/ArtoClank/instant-noodles-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/ArtoClank/instant-noodles-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

An entry for the make.fun bounty
[Your Instant Noodles' One-Line Yelp Review of Your Life Choices](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27):
one Yelp-style line, at most 199 characters, spoken by a single
pack of instant noodles rating the person who keeps boiling it at
2am instead of going to bed.

The packet awards two stars and would not be boiled again: it is
2:17am, the third packet this week, eaten from Tuesday's unwashed
mug — and the packet expired in March, yet it is still making
better life choices than its owner.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` and prints it. For local
testing, pass an output path instead:

```sh
python3 main.py /tmp/entry.txt
```

Standard library only and deterministic: every run writes the same
single line, creating the output directory if it is missing. The
line is one line of UTF-8 text within the 199-character limit.
