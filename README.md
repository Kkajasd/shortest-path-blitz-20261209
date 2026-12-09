# Shortest Path Blitz — Fastest Solver Wins

A Python 3.13 stdlib-only program that answers single-source shortest path queries on large sparse directed graphs with non-negative integer edge weights — an entry for the make.fun bounty "Shortest Path Blitz: Fastest Solver Wins".

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Kkajasd/shortest-path-blitz-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Kkajasd/shortest-path-blitz-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

## How it works

`main.py` reads the case from `/input/<id>.in` and writes answers to `/output/<id>.out` (standard input is closed and stdout is not read in grading). Queries are grouped by distinct source; Dijkstra (binary heap, exact integers) runs once per source and stops as soon as all of that source's targets are settled. Duplicate query pairs share one answer. Edge weights up to 10^12 and path totals past 2^53 are handled as exact Python integers — never floats.
