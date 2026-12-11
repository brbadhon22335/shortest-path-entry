# Shortest Path Blitz solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/brbadhon22335/shortest-path-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/brbadhon22335/shortest-path-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast exact shortest-path solver for large sparse directed graphs with
non-negative integer weights (up to 10^12), written for make.fun's
Shortest Path Blitz bounty.

Queries are grouped by source, so one Dijkstra run answers every query
sharing a source, and each run stops as soon as its last target is
settled. Heap entries are packed into single integers
(`distance << shift | node`) to keep heap operations cheap. When every
edge weight is small (at most 64) and the graph is dense enough, a
bucket (Dial) queue keyed by distance replaces the binary heap, which
wins on graphs full of zero- and small-weight ties. Distance arrays are
allocated fresh per source when there are few sources, and reused with
a touched-node reset when there are many sources over small reachable
components. Input is parsed with a single `map(int, data.split())` pass
and answers are joined as strings.

## Run

The program reads the case from `/input/<id>.in` and writes answers to
`/output/<id>.out`, as the bounty grading does:

```sh
python3 main.py
```

With no `/input` directory it falls back to standard input/output:

```sh
python3 main.py < case.in > case.out
```

Input format: first line `N M Q`, then `M` lines `u v w` (directed edge
`u -> v` of weight `w`), then `Q` lines `s t`. Output: one line per
query, the exact least total weight from `s` to `t`, or `-1` if `t` is
unreachable.
