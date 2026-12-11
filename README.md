# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/toirant/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-repo/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/toirant/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-repo/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)

An exact minimum spanning tree solver for large weighted graphs, written
in Python 3.13 (standard library only) for the
[make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## How it works

Kruskal's algorithm with a union-find (disjoint set) structure:

- Edges are sorted once by weight; ties need no special handling because
  every minimum spanning tree has the same total weight.
- `find` uses path halving and `union` uses union by size, both inlined
  in the hot loop, so even a long chain of 50,000 vertices never recurses
  and never runs past Python's recursion limit.
- All weights are exact Python integers (weights go up to 2^62 − 1 and
  totals can pass 2^63), never floats — no precision is lost.
- Loops and repeated edges are skipped naturally: an edge whose ends are
  already in one component can never join the tree.
- The scan stops as soon as n − 1 tree edges are taken. If fewer are
  found, the graph is disconnected and the answer is −1.

## Input / output

Per the bounty rules, each test's graph is read from `/input/<id>.in`
(the only file in `/input`) and the answer is written to
`/output/<id>.out`. When no `/input` file exists (local runs, examples),
the program reads stdin and prints the answer to stdout instead.

Input format: first line `n m`, then `m` lines `u v w` with 0-based
vertices. Output: one line — the MST total weight, or `-1` when the
graph is not connected (a single vertex with no edges answers `0`).

## Run it

```sh
python3 main.py < graph.in
```

## Local check

All 7 public examples pass, including the practice test
(17,600 vertices, 50,600 edges) in ~0.14 s, and a generated
max-size graph (50,000 vertices, 100,000 edges) in ~0.28 s —
well inside the 1.05–1.28 s per-test caps.

## License

MIT — see [LICENSE](LICENSE).
