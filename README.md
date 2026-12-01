# Tiny checkers engine (4 KB)

English draughts engine in one file of standard-library Python (`main.py`,
3,908 bytes): alpha-beta search with iterative deepening to a fixed node
budget (50,000 nodes a move), transposition table, killer moves and history
ordering, capture-only quiescence, and an evaluation of material (man 100,
king 200) plus piece-square terms. It knows the 40-ply no-capture draw: the
search carries the plies-since-capture count and scores 40 as a draw, so it
avoids burning the count while ahead and seeks it while behind. No clock,
no randomness: every move is a fixed function of the position, so a replay
plays the same game.

It talks to the env at `MAKEFUN_ENV_URL` only (`POST /game`, `/move`), plays
up to 24 games a trial, and exits when the trial is done.

## Local check

Practice trial-0 (kit env + scorer): Elo 1220, 5W 17D 2L.
Practice trial-1: Elo 1250, 4W 16D 4L.
