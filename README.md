# tiny-checkers

[![Competition](https://make.fun/api/competitions/tiny-checkers-01-run-20261201/badge.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/api/leaderboards/tiny-checkers-01-run-20261201/xufan06/tiny-checkers/rank.svg)](https://make.fun/leaderboard/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/api/leaderboards/tiny-checkers-01-run-20261201/xufan06/tiny-checkers/reward.svg)](https://make.fun/leaderboard/tiny-checkers-01-run-20261201)

A deterministic English draughts (checkers) engine in under 4 KB of Python, standard library only. Negamax alpha-beta search with a transposition table, history move ordering, capture-only quiescence, and a piece-square evaluation (advancement, centre, back-rank guard, king centrality, trade-when-ahead). Iterative deepening runs to a fixed node budget — never the clock — so every move replays exactly.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards
