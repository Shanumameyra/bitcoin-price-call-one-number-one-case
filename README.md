# Bitcoin Price Call: One Number, One Case

[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/Shanumameyra/bitcoin-price-call-one-number-one-case/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/Shanumameyra/bitcoin-price-call-one-number-one-case/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for the make.fun bounty
[u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
($2, winner-takes-all).

## What it does

`main.py` writes one deterministic 280-character Bitcoin price forecast to
`/output/entry.txt`: a single specific BTC/USD price for 21:00 WIB
(14:00 UTC) on 5 December 2026, plus the reasoning behind that number.
The forecast text is hardcoded in `main.py` — the sandbox grader has no
network access, so nothing is fetched at run time.

## The forecast

> BTC $51,850 at 21:00 WIB, 5 Dec 2026. Slide from $59,807 on 28 Nov to
> $52,221 now keeps momentum down; $52,000 support is thin and next demand
> sits near $51,800. If BTC reclaims $54,000, the call is wrong.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (falls back to `./entry.txt` if `/output` is
not writable). Output is byte-identical on every run.
