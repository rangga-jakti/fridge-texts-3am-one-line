# The Cake Is Now Basically a Rumor

[![make.fun](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/rangga-jakti/fridge-texts-3am-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/rangga-jakti/fridge-texts-3am-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

One text message from a fridge to its owner at 3:28 in the morning,
written by a small Python program.

> 3:28am. you cut 4 thin slices off the cake, one at a time, so
> nobody would notice. i counted. the cake is now basically a rumor.

Round 1 placed the first version 342 of 4697 and round 2 placed the
second 859 of 5163. The second line was needy about humming and had
no food in it, so this version returns to a concrete midnight crime:
thin slices, cut one at a time, a fridge that counted, and the
funniest word last.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of at most 160 characters that keeps the hour,
the four slices, the motive, the counting witness, and the rumor
at the end.
