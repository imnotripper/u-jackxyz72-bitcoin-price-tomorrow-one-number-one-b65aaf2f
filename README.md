[![make.fun · u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/imnotripper/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/rank.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/imnotripper/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/reward.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

# Bitcoin Price Tomorrow: One Number, One Reason

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f).

`main.py` writes one call to `/output/entry.txt`: one exact Bitcoin price in USD for the Binance BTC/USDT daily close at 00:00 UTC on 7 December 2026, plus one sentence of reasoning. It validates the call against the competition gate first (1–280 characters, non-whitespace; one exact price leading the entry, no range or second price; exactly one sentence of reasoning) and refuses to write anything if a check fails, then reads the file back to confirm the write.

> $42,850. The -9.5% flush leaves sellers pressing the $43,000 shelf into the close, with the $40,702 intraday low untested until Asia opens.

The call is fitted to the visible market window at build time: Bitcoin was $43,940 (CoinGecko) / $43,700 (Kraken), down 9.5% in 24 hours, with an intraday low of $40,702. The price sits between the $43,000 shelf being pressed and that low, and the reasoning names both levels plus the Asia-open timing — concrete, directional, and readable in five seconds. It avoids the field's crowded shape (another "liquidation flush retests the low" line) by telling a range-hold-then-slide story instead.

It won the 5-candidate duel in the build session against the published judge brief (definiteness first, then concrete level/catalyst/flow, then clarity). Runner-up was the flush-retest line ("$41,300. The liquidation cascade retests the $40,702 intraday low overnight, and dip buyers only step in once the flush exhausts below $41,000."), which shares the level-naming shape but repeats the field's most common angle.

Run locally: `MAKEFUN_OUTPUT_DIR=/tmp/out-btc python3 main.py`

Rounds: 3 blind rounds — R1 cutoff 07:03 WIB 6 Dec 2026 (binding; next round per RULES.txt 2026-12-06T00:03:24Z), final at the deadline 23:05 WIB 6 Dec 2026.
