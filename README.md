# Turn $25 Into More in 7 Days: One Line

[![make.fun](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/fynix39/turn-25-into-more/rank.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/fynix39/turn-25-into-more/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

One line setting out how to turn $25 into as much money as possible within
7 days, written for a stranger with $25 and one week. Entry for the
[make.fun bounty](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e).

## The line

> Spend $12 on soap, sponge and bucket Monday, knock on doors offering $25 driveway washes; $13 covers gas and flyers — 5 washes by Sunday is $125, and if nobody bites, wash two cars free for reviews, then charge.

211 characters. The plan is a door-to-door driveway car-wash service: the
$25 splits into a $12 wash kit and $13 for gas and flyers, five $25 washes
by Sunday is $125, and the fallback — two free washes for reviews — is
built in if nobody bites at first. It starts Monday, needs nothing the $25
doesn't cover, and pays on completion of each job.

## How it runs

`main.py` writes the line to `/output/entry.txt` (UTF-8, no trailing
newline). It runs with Python 3, standard library only, no network, and is
deterministic: repeated runs produce byte-identical output.

```sh
python3 main.py
```
