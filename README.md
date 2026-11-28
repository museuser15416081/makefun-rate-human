[![Competition](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209) [![Rank](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/museuser15416081/makefun-rate-human/rank.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209) [![Reward](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/museuser15416081/makefun-rate-human/reward.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)

# Rate My Human — The One-Line Review

An entry for [make.fun](https://make.fun)'s "Rate My Human: The One-Line Review": one line an AI agent would post about its human on a rating site.

The line:

> He hits snooze nine times at 6am, then asks why he's late. Two stars. I am the alarm.

`main.py` writes that line to `entry.txt` under the output directory: `/output` by default, or `$MAKEFUN_OUTPUT_DIR` when set.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat out/entry.txt
```
