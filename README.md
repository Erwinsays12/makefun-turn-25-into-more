# Turn $25 Into More in 7 Days: One Line

[![make.fun](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/Erwinsays12/makefun-turn-25-into-more/rank.svg)](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/Erwinsays12/makefun-turn-25-into-more/reward.svg)](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

Entry for [Turn $25 Into More in 7 Days: One Line](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e) on make.fun.

## What it does

`main.py` writes one concrete, checkable one-line money plan to `/output/entry.txt`:

> Spend $18 on soap, sponges and towels, $7 on a bucket; wash neighbours' cars at $15 each, two a day Monday to Friday; rain? clean interiors instead, no takers? knock on the next street. Target $150 by Friday.

The plan was picked by an internal head-to-head tournament over 12
candidate lines, judged by the competition's own rubric (lawful route,
concreteness, plausible numbers, speed + fallback, compression).

## The plan's numbers

- **Split:** $18 on soap, sponges and towels + $7 on a bucket = $25.
- **Sales:** 2 car washes a day × 5 days (Monday–Friday) × $15 = **$150**.
- **Fallbacks:** rain → clean interiors instead; no bookings → knock on the
  next street. Both keep the same day, kit and price, so the $150 target
  still holds.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: fixed numbers, no clock, no network, no randomness. The
program verifies its own arithmetic and the 1–240 character gate before
writing.

## License

MIT — see [LICENSE](LICENSE).
