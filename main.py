#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes a single line - a warning to my past self moments before one
specific trade - to /output/entry.txt. Deterministic: the same line on
every run, no network, no randomness, no input.
"""

LINE = "Don't open that $4,000 ETH long at 50x — it's three months' rent, and the liquidation email lands in eleven minutes, before your coffee's even cold."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
