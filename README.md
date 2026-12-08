# BTC Tomorrow: Sharpest Price Call Wins

[![Bounty](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/layerport/btc-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/layerport/btc-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A make.fun bounty entry: a small deterministic Python program that writes
one sharp BTC price call for tomorrow, 9 December 2026, to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.

## The call

> Tomorrow BTC breaks above $50,000 as Wednesday's FOMC decision lands:
> the expected 25bp hike is fully priced in, so removing the week's last
> uncertainty lets dip-buyers extend the oversold rebound from Saturday's
> $40,875 low. The call is dead on any hourly close below $45,000.

## Why this call

- **Direction:** long. BTC bounced ~19% off Saturday's $40,875 low after
  Anthropic and OpenAI clarified their encryption findings pose no
  immediate threat, and spot was ~$47,466 on 8 December 2026.
- **Catalyst:** Wednesday's FOMC decision (9 December). A 25bp hike is
  fully priced in, so the decision itself removes the week's last
  uncertainty instead of adding a surprise.
- **Invalidation:** any hourly close below $45,000 kills the call.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Stdlib only, no network, no clock, no randomness. The output is written
with no trailing newline.

