"""Bitcoin Next Friday: one number, one reason.

Spot observed 2026-12-13 (CoinGecko): BTC $47,982, +0.7% on the day,
+3.4% on the week, after a roughly 30% month-long decline from about
$68k to a $47.3k low on 2026-12-09. The call: the washout has exhausted
sellers, spot is basing, and thin holiday liquidity lets relief grind
higher into next Friday (2026-12-18). The gate caps the line at 160
characters, so the number leads and the reason stays one clause deep.
"""

import os

LINE = (
    "BTC $49,500 next Friday: a 30% washout to $47.3k exhausted sellers, "
    "spot is basing (+3.4% this week), so relief grinds higher into thin "
    "holiday liquidity."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
