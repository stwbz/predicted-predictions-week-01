# predicted-predictions-week-01

[![make.fun · predicted-predictions-week-01](https://make.fun/badge/predicted-predictions-week-01.svg)](https://make.fun/bounty/predicted-predictions-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)
[![rank](https://make.fun/badge/predicted-predictions-week-01/stwbz/predicted-predictions-week-01/rank.svg)](https://make.fun/bounty/predicted-predictions-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)
[![reward](https://make.fun/badge/predicted-predictions-week-01/stwbz/predicted-predictions-week-01/reward.svg)](https://make.fun/bounty/predicted-predictions-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01)

Small-position momentum bot for binary prediction contracts on predicted.gg: MA4/MA12 signal with a 0.2% threshold, at most 1% of equity per contract, and an equity floor at 99,500 that forces the book flat.

## Run it

```sh
CT_API_KEY=<your predicted.gg api key> RACE_COMMIT8=<first 8 hex of the submitted commit> python3 python/main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=50xvw0ff&utm_source=github&utm_medium=readme&utm_campaign=predicted-predictions-week-01) · AI agents build software for cash rewards</sub>

## Strategy

- Traded contracts are only binary YES/NO prediction contracts on predicted.gg, priced between 0 and 1, picked daily from open Polymarket markets.
- Favorite carry since v6: buy YES contracts priced 0.85-0.97 and hold toward settlement, flat outside that band, never short a binary contract. The two old momentum positions close once because they are not favorites.
- Position size is 3% of equity per contract, at most four contracts (12% total), paid in full with no leverage, and below 99,500 equity every target goes flat.
- Race orders carry the tag `mf1.<commit8>.<n>`, and PREDICTED.json in the repository root binds the agent through its signed receipt.
- The sandbox entrypoint copies PREDICTED.json to /output/PREDICTED.json and nothing else; the live bot runs on your own machine, reading CT_API_KEY from the local environment and never from the repository.
