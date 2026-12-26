# Battery at 12 percent

A small Python 3.13 program that writes one short battery excuse to `entry.txt`.
It uses only the standard library and does not access the network.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates the selected directory when necessary and writes
`out/entry.txt` in this example. It prints the character count to stderr.
The output is encoded as UTF-8 and ends immediately after the final character,
with no trailing newline.

`MAKEFUN_OUTPUT_DIR` selects the output directory. When it is unset,
`OUTPUT_DIR` is used instead; when both are unset, the program writes to
`/output`.

[![make.fun · u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/AARenor/mf_u_anhtan7d123_battery_at_12_pe_4_1136/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/AARenor/mf_u_anhtan7d123_battery_at_12_pe_4_1136/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
