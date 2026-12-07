# Christmas Day Bitcoin Call

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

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
