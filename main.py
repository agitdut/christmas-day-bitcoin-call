#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: writes a short, evidence-based BTC outlook
with a concrete Christmas Day 2026 price call to /output/entry.txt.

Deterministic: the entry text is a fixed string; two runs produce
byte-identical output. Standard library only, no network access.

Figures are as of 7 December 2026 (CoinGecko/Coin Metrics price data,
Farside/TFTC ETF flow tables, CME Fed funds futures, CoinGlass funding
and open-interest data, Alternative.me Fear & Greed).
"""

import os

ENTRY = (
    "Bitcoin is near $46,500 on 7 December, up 7% after crashing to "
    "$40,907 on 5 December, its lowest since January 2024. The rebound "
    "is relief, not a turn. US spot ETFs lost $1.38bn in December's "
    "first four sessions and a record $6.2bn in November, IBIT alone "
    "-$1.13bn this month. The Fed is priced for a hike to 4.00-4.25% on "
    "9 December, 10-year yield 5.07%. Funding never turned "
    "negative and futures open interest rose about 7% in coin terms, "
    "so the flush was incomplete. Capitulation gauges sit "
    "at extremes: Fear & Greed 6-8, short-term holders a third "
    "underwater, and halving supply tight at about 450 new BTC a day. "
    "Christmas Day 2026 call: $48,000, range $42,000-$54,000, confidence "
    "55%. Wrong if ETF outflows top $1bn in a week after the Fed or BTC "
    "closes below $40,000: then $35,000 follows."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
