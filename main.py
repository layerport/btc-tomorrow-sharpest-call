#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single sharp BTC price call for tomorrow, 9 December 2026,
to $MAKEFUN_OUTPUT_DIR/entry.txt.

The call is anchored to the real spot price fetched on 8 December 2026
(BTC ~$47,466, Finnhub/Binance, 00:05 UTC): after crashing to ~$40,875
on Saturday on the NSA quantum warning, BTC rebounded ~19% once
Anthropic and OpenAI clarified the encryption findings pose no
immediate threat. The next-24h catalyst is Wednesday's FOMC decision
(9 December): a 25bp hike is fully priced in per CME FedWatch, so the
decision removes the week's last uncertainty and lets dip-buyers
extend the oversold rebound.

Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os
import stat
from pathlib import Path

# One direction, one price path, one catalyst, one exact invalidation.
ENTRY = (
    "Tomorrow BTC breaks above $50,000 as Wednesday's FOMC decision "
    "lands: the expected 25bp hike is fully priced in, so removing the "
    "week's last uncertainty lets dip-buyers extend the oversold "
    "rebound from Saturday's $40,875 low. "
    "The call is dead on any hourly close below $45,000."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # No trailing newline: the gate counts the text as written.
    target.write_text(ENTRY, encoding="utf-8", newline="")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
