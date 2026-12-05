"""Bitcoin Price Call: One Number, One Case — make.fun bounty entry.

Writes one 280-character-max forecast to /output/entry.txt: a single
BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus the
reasoning behind that number.

Stdlib only. Fully deterministic: the same text is written on every run.

Anchor data (fetched once at build time, 2026-12-05 ~09:15 WIB, from
CoinGecko's free public API — the grading sandbox has no network, so
the anchor is embedded here rather than fetched at run time):
  - BTC/USD at build time: $44,433 (24h change -14.97%)
  - 24h high $52,515 / 24h low $43,303
"""

import os

# Anchor levels from the CoinGecko snapshot above.
ANCHOR_PRICE = 44433      # BTC/USD at build time
CRASH_HIGH = 52515        # 24h high — where the sell-off started
CRASH_LOW = 43303         # 24h low — the level buyers defended
TARGET_PRICE = 46000      # the call: 38% retracement of the crash


# The forecast (237 characters): one definite number, the crash levels
# behind it, the path from evidence to the number, and the invalidation.
FORECAST = (
    "BTC $46,000 at 21:00 WIB, 5 Dec 2026. After crashing 15% from "
    "$52,515 to $43,303, BTC is bouncing off that low with sellers "
    "exhausted; a relief rally to the 38% retracement near $46,000 is "
    "the most likely path. Invalid if $43,303 breaks."
)


def main():
    text = FORECAST.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
