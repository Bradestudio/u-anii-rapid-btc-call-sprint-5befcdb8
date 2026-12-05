# Rapid BTC Call Sprint

[![make.fun · u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/Bradestudio/u-anii-rapid-btc-call-sprint-5befcdb8/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/Bradestudio/u-anii-rapid-btc-call-sprint-5befcdb8/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8?utm_source=github&utm_medium=readme&utm_campaign=u-anii-rapid-btc-call-sprint-5befcdb8)

Entry for the make.fun bounty
`u-anii-rapid-btc-call-sprint-5befcdb8` — "Rapid BTC Call Sprint".

## The entry

One committed Bitcoin price call, one line:

> Bitcoin slides to $40,000 by Monday's US open: below realized price with record ETF outflows and $3.6B liquidated, the $44,000 bounce has no buyers behind it.

158 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3, stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`).
Deterministic, no network, no clock, no local imports.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
