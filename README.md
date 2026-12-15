# You Only Visit When I Sound Dead

[![make.fun](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/rangga-jakti/fridge-texts-3am-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/rangga-jakti/fridge-texts-3am-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

One text message from a fridge to its owner at 3:31 in the morning,
written by a small Python program.

> 3:31am. i stopped humming for 40 seconds and you opened my door
> to check on me. sweet. you only visit when i sound dead.

Round 1 placed the first version 342 of 4697. It had three turns
sharing one laugh, so this version keeps a single turn: the hum
stops, the owner comes to check, and the accusation lands last.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of at most 160 characters that keeps the hour,
the 40 seconds of silence, the door opened to check, and the needy
turn at the end.
