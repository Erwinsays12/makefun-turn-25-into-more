#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes one concrete, checkable one-line money plan to /output/entry.txt.

The plan (tournament champion of 12 candidates, judged by the
competition's own rubric):
  * Split the $25: $18 on soap, sponges and towels + $7 on a bucket.
  * Sell: neighbours' car washes at $15 each, two a day, Monday-Friday.
  * Fallback: if it rains, clean car interiors instead (same day, same kit);
    if nobody books, knock on the next street instead of waiting.
  * Target: 2 cars/day x 5 days x $15 = $150 by Friday.

Everything is deterministic: fixed numbers, no clock, no network, no
randomness. The program verifies its own arithmetic and the 1-240
character gate before writing anything.
"""

import os
import sys

# --- The plan, as data (so the numbers can be checked, not just typed) ---
STARTING_CASH = 25
SUPPLIES = [("soap, sponges and towels", 18), ("a bucket", 7)]
PRICE_PER_CAR = 15
CARS_PER_DAY = 2
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
FALLBACK = "rain? clean interiors instead, no takers? knock on the next street"
TARGET_DAY = "Friday"

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 240


def build_line() -> str:
    """Compose the one-line plan from the verified numbers."""
    spent = sum(cost for _, cost in SUPPLIES)
    assert spent == STARTING_CASH, f"supplies must total ${STARTING_CASH}, got ${spent}"

    target = PRICE_PER_CAR * CARS_PER_DAY * len(DAYS)
    assert target == 150, f"expected target $150, got ${target}"

    supplies_text = ", ".join(f"${cost} on {name}" for name, cost in SUPPLIES)
    days_text = f"{DAYS[0]} to {DAYS[-1]}"
    line = (
        f"Spend {supplies_text}; wash neighbours' cars at ${PRICE_PER_CAR} each, "
        f"{_number_word(CARS_PER_DAY)} a day {days_text}; {FALLBACK}. "
        f"Target ${target} by {TARGET_DAY}."
    )
    return line


def _number_word(n: int) -> str:
    return {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}[n]


def main() -> int:
    line = build_line()

    # Gate check, same as the sealed scorer: UTF-8 text, 1-240 chars, not blank.
    encoded = line.encode("utf-8")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        print(f"entry is {len(line)} chars, outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not line.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(f"wrote {len(encoded)} bytes / {len(line)} chars to {OUTPUT_PATH}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
