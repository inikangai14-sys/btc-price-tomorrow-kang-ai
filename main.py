#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes the entry text to /output/entry.txt: one exact Bitcoin price in USD
for the Binance BTC/USDT daily close at 00:00 UTC on 7 December 2026
(the day after the entry deadline), plus one sentence of reasoning.

The call was made on 5 December 2026, anchored to the live market:
BTC had crashed ~17% to about $42,450 on Binance after flushing to $42,000,
liquidating $962M of BTC longs (about $3.8B of forced selling across
crypto derivatives).
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $43,800 (Binance BTC/USDT daily close, 00:00 UTC "
    "7 Dec 2026). The flush to $42,000 liquidated $962M of BTC longs and "
    "cleared the weak hands, so price mean-reverts toward the $44,000 "
    "shelf where the first rebound stalled."
)


def main() -> None:
    # Self-check the competition gate before writing: the sealed scorer
    # only accepts UTF-8 text of 1 to 280 characters, not only whitespace.
    text = ENTRY_TEXT.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count("$") >= 1, "entry must name one exact price"
    output_path = os.path.join("/output", "entry.txt")
    os.makedirs("/output", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {output_path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
