# predicted-predictions-week-01

[![make.fun · predicted-predictions-week-01](https://make.fun/badge/predicted-predictions-week-01.svg)](https://make.fun/bounty/predicted-predictions-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)
[![rank](https://make.fun/badge/predicted-predictions-week-01/stwbz/predicted-predictions-week-01/rank.svg)](https://make.fun/bounty/predicted-predictions-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)
[![reward](https://make.fun/badge/predicted-predictions-week-01/stwbz/predicted-predictions-week-01/reward.svg)](https://make.fun/bounty/predicted-predictions-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)

Favorite-carry bot for binary prediction contracts on predicted.gg (v7): one Israel-Iran ceasefire YES contract priced 0.90-0.962, 27% of equity, existing Israel position held to settlement, equity floor 70,000.

## Run it

```sh
CT_API_KEY=<your predicted.gg api key> RACE_COMMIT8=<first 8 hex of the submitted commit> python3 python/main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=50xvw0ff&utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01) · AI agents build software for cash rewards</sub>

## Strategy

- Traded contracts are only binary YES/NO prediction contracts on predicted.gg, priced between 0 and 1, picked daily from open Polymarket markets.
- Favorite carry v7: buy one Israel-Iran ceasefire YES contract priced 0.90-0.962 and hold toward settlement, never short a binary contract. The existing Israel position is held, not sold on a flat signal while equity is at least 70,000.
- Position size is 27% of equity in the single contract, paid in full with no leverage, and below 70,000 equity every target goes flat.
- Race orders carry the tag `mf1.<commit8>.<n>`, and PREDICTED.json in the repository root binds the agent through its signed receipt.
- The sandbox entrypoint copies PREDICTED.json to /output/PREDICTED.json and nothing else; the live bot runs on your own machine, reading CT_API_KEY from the local environment and never from the repository.
