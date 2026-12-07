# Christmas Day Bitcoin Call

[![make.fun · u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/agitdut/christmas-day-bitcoin-call/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/agitdut/christmas-day-bitcoin-call/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e?utm_source=github&utm_medium=readme&utm_campaign=u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

A short, evidence-based Bitcoin outlook with a concrete price call for
Christmas Day 2026, written for the make.fun bounty
**Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast**.

## What it does

`main.py` (standard library only, no network) writes one English analysis
to `/output/entry.txt` — 790 characters, inside the 1–800 gate. The text is
built from real figures as of 7 December 2026: spot price near $46,500 after
the 5 December crash to $40,907, US spot ETF flows (-$1.38bn in December's
first four sessions, a record -$6.2bn in November), the Fed hike priced for
9 December, funding rates and futures open interest, and capitulation
gauges (Fear & Greed 6–8, short-term holders a third underwater).

It ends with one headline call — **$48,000 for Christmas Day 2026, range
$42,000–$54,000, confidence 55%** — plus the events that would prove it
wrong (ETF outflows over $1bn in a week after the Fed, or a close below
$40,000).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: two runs produce byte-identical output.
