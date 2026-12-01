[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zhongkeliu001-ship-it/makefun-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zhongkeliu001-ship-it/makefun-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# makefun-checkers-4kb

[![make.fun live](https://img.shields.io/badge/make.fun-live-brightgreen)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![bounty $250](https://img.shields.io/badge/bounty-%24250-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![checkers engine](https://img.shields.io/badge/engine-alpha--beta%20%2B%20PST-orange)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A 4 KB checkers engine (8x8 English draughts) for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## Engine

`main.py` is the whole engine (Python 3.13, standard library only, no model
calls, no other files read):

- **Alpha-beta search** to a fixed depth (7 plies, 9 in the endgame), under a
  fixed node budget (40,000 nodes a move) — never a clock, so every trial
  replays move for move.
- **Piece-square tables**: men gain for advancing and centralising, kings
  gain for centralising; a man is 100, a king 175.
- **Capture extension (quiescence)**: past the depth limit the search runs
  on through every forced capture, so a leaf is never a position with a
  capture to make.
- Move ordering: captures first (most pieces first), then advancing/crowning
  moves. A lone legal move is played at once.

It plays through the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`),
one trial of up to 24 games against the house ladder.

## Size

- `main.py`: at most 4,096 bytes as committed.
- Whole repository: at most 8,192 bytes, no file over 4,096.
- License: MIT (see `LICENSE`).
