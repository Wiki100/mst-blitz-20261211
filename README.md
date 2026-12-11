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
- **Sort, two ways** — a 1,000-edge weight sample picks the cheaper
  representation. Mostly distinct weights with edges outnumbering
  vertices two to one: each edge packs into one integer
  `(w << 32) | (u << 16) | v` and the plain-integer list sorts in C.
  Heavily repeated weights: edges stay `(u, v, w)` tuples built by
  `zip` over one iterator and sort by `itemgetter(2)`, so comparisons
  touch only the weight and equal weights merge cheaply. Equal
  weights need no tie-breaking either way, because the MST total is
  unique.
- **Union-find** — path halving plus union by size, inlined in the
  scan loop; with union by size most finds are one or two hops, so
  the common cases resolve in two list lookups and only deeper trees
  take the halving loop. The scan stops the moment `n - 1` edges are
  taken. Loops and repeated edges fall out naturally; a scan that
  ends short means disconnected.
- **Exactness** — weights (up to `2^62 - 1`) and the total (which can
  pass `2^63`) stay Python integers end to end; nothing is ever a
  float. `n = 1` answers `0` and `m < n - 1` answers `-1` without
  touching the edge list.

Standard library only, no network, deterministic.

## Files

- `main.py` — the whole solver.
- `.makefun/owner.json` — the payout wallet that owns this entry.
