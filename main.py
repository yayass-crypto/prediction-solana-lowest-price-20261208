"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a short level-based reason.

Call (researched 2026-12-08 ~21:41 WIB, CoinGecko): SOL $59.77, -1.35% 24h,
24h low $58.98 / high $61.37, 7-day low $53.95 / high $73.65. The slide from
the week's $73.65 high is still running, so the low breaks below the 7-day
low of $53.95 — and below the Dec 5 wick near $54.20 — to $53.60.

Deterministic: no network, no clock, no randomness. Stdlib only.
"""

import os

ENTRY_LINE = "$53.60 — SOL breaks its 7-day low of $53.95 as the slide from $73.65 keeps running."


def main() -> None:
    # Self-gate, mirroring the house gate: UTF-8 text, 1-180 chars, one line.
    assert 1 <= len(ENTRY_LINE) <= 180, "entry line outside 1-180 chars"
    assert "\n" not in ENTRY_LINE, "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
