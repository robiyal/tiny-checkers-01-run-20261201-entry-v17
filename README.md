# tiny-checkers — Texel-tuned structural checkers engine in 4 KB of Python

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/robiyal/tiny-checkers-01-run-20261201-entry-v17/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/robiyal/tiny-checkers-01-run-20261201-entry-v17/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

English draughts (OpenSpiel rules) in a single `main.py` (4,075 bytes,
Python 3.13 stdlib only) for the make.fun bounty
`tiny-checkers-01-run-20261201`.

Engine: 32-bit bitboards, Texel-informed structural evaluation
(back-rank bridge +8 per piece / +20 full bridge, diagonal phalanx
support +4 / double support +5, blocked man -7 / blocked king -8,
open promotion threat +10, flat mid-ranks +3, king 135 + inner-zone +3,
endgame scaling //64), negamax alpha-beta with persistent
transposition table (clean writes only while node count stays within
budget), root move ordering, history heuristic (1024 entries, decayed
>>1 per move), killer moves, capture-only quiescence, LMR-lite on late
quiet moves, and iterative deepening to a fixed 18,000-node budget per
move (never a clock). Fully deterministic, so the trial replay plays
the same moves.

Local verification (VM, measured for this entry, B=18000):

- Determinism (fresh-process, 12 positions): 0 mismatches.
- Head-to-head vs base-v14 (40 positions / 80 games, B=3000, seed 99):
  +70 (W27 D42 L11).
- Depth-8 screen (12 games vs depth-8): 9.5/12 (W7 D5 L0) — per-game
  identical to the B=18000 reference file (game 8 win 110 plies,
  game 11 win 93 plies; the 104/107-ply figures in the earlier report
  were measured at B=24000).
- Full practice trial gauntlet 0: Elo 1336 (W3 D17 L4), 0 time losses,
  think 311.6 s (headroom 48.4 s of the 360 s clock), wall 374 s.

Plays through the env at `MAKEFUN_ENV_URL`: `POST /game`, `POST /move`.
No model calls, no other network, no files read.

## License

MIT — see `LICENSE`.
