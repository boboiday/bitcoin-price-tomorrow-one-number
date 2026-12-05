#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single fixed prediction line to /output/entry.txt and prints it.
The price is fixed at build time from live market data (6 Dec 2026 ~01:05 WIB:
BTC ~$44,400 after a capitulation wick to ~$40,843, 24h high ~$50,083,
previous daily close $49,688). No network access at run time, so repeated
runs are byte-identical (run_deterministic).
"""

import os

# Fixed at build time: BTC ~$44,400 after the capitulation wick, buyers
# defended the low, short covering lifts price back toward $46,000.
PRICE_USD = 46200

ENTRY = (
    "$46,200 \u2014 the capitulation wick flushed leveraged longs and buyers "
    "defended the low, so short covering lifts price back toward the "
    "forty-six-thousand level into the daily close."
)


def main() -> None:
    # Self-check: the judged gate is 1-280 UTF-8 chars, one sentence.
    assert 1 <= len(ENTRY) <= 280, "entry outside the 1-280 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
