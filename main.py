"""Turn $25 into more in 7 days: one line.

The entry is a single concrete plan: a door-to-door driveway car-wash
service. The $25 splits into a $12 wash kit and $13 for gas and flyers;
five $25 washes by Sunday is $125, and the fallback is two free washes
for reviews if nobody bites at first.
"""

from pathlib import Path

# The plan, built from its named parts so each figure is checkable:
# supplies, offer, running costs, weekly target, fallback.
SUPPLIES = "Spend $12 on soap, sponge and bucket Monday"
OFFER = "knock on doors offering $25 driveway washes"
RUNNING_COSTS = "$13 covers gas and flyers"
TARGET = "5 washes by Sunday is $125"
FALLBACK = "if nobody bites, wash two cars free for reviews, then charge"

LINE = f"{SUPPLIES}, {OFFER}; {RUNNING_COSTS} \u2014 {TARGET}, and {FALLBACK}."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
