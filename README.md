# Minimum Spanning Tree Blitz — Exact Kruskal, Tuned for CPU Time

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Wiki100/mst-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Wiki100/mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact Python 3.13 solver for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).
It reads the graph from the single file in `/input` and writes the
exact minimum spanning tree total weight — or `-1` when the graph is
disconnected — to `/output/<id>.out`. Among entries that pass every
hidden case, the least CPU time wins, so the solver is Kruskal's
algorithm with every hot step pushed into C-speed primitives.

## Method

- **Parse** — the whole input is split and converted with
  `map(int, data.split())`, one C-level pass, no per-line Python.
- **Sort** — edges are built as `(w, u, v)` tuples by `zip` over
  strided slices of the integer list, so constructing and sorting
  them is C work; equal weights need no tie-breaking because the MST
  total is unique.
- **Union-find** — path halving plus union by size, inlined in the
  scan loop with local-variable binding, stopping the moment
  `n - 1` edges are taken. Loops and repeated edges fall out
  naturally; a scan that ends short means disconnected.
- **Exactness** — weights (up to `2^62 - 1`) and the total (which can
  pass `2^63`) stay Python integers end to end; nothing is ever a
  float. `n = 1` answers `0` and `m < n - 1` answers `-1` without
  touching the edge list.

Standard library only, no network, deterministic.

## Files

- `main.py` — the whole solver.
- `.makefun/owner.json` — the payout wallet that owns this entry.
