"""Exact minimum spanning tree solver, tuned for least CPU time.

Reads the single graph file in /input and writes the MST total weight
(or -1 when the graph is disconnected) to /output/<id>.out.

Kruskal's algorithm with every hot step pushed into C-speed
primitives:

- Parse: one ``map(int, data.split())`` pass converts the whole file;
  no per-line Python.
- Sort, two ways, chosen by a 1,000-edge weight sample: when weights
  are mostly distinct and edges outnumber vertices two to one, each
  edge is packed into one integer ``(w << 32) | (u << 16) | v``
  (endpoints are below 50,000, so 16 bits each) and the list of
  plain integers sorts in C.  When weights repeat a lot, edges stay
  ``(u, v, w)`` tuples built by ``zip`` over one iterator and sort by
  ``itemgetter(2)``, so comparisons touch only the weight and equal
  weights merge cheaply.  Either way the MST total is unique, so no
  tie-breaking is needed.
- Union-find scan: path halving plus union by size, inlined in the
  scan loop.  With union by size most finds are one or two hops, so
  the common cases (vertex already a root, or child of a root) are
  resolved with two list lookups and only deeper trees take the
  halving loop.  The scan stops the moment n - 1 edges are taken;
  ending short means disconnected.  Loops and repeated edges fall
  out naturally.

Weights (up to 2^62 - 1) and the total (which can pass 2^63) stay
exact Python integers end to end; nothing is ever a float.  n = 1
answers 0 and m < n - 1 answers -1 without touching the edge list.
Standard library only, no network, deterministic.
"""

import os
from operator import itemgetter


def solve(data):
    nums = list(map(int, data.split()))
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1

    sample = nums[4:3004:3]
    if m > 2 * n and len(set(sample)) > 0.9 * len(sample):
        it = iter(nums)
        next(it)
        next(it)
        edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
        del nums, it
        edges.sort()
        for e in edges:
            u = (e >> 16) & 65535
            v = e & 65535
            ru = parent[u]
            if ru != u and parent[ru] != ru:
                x = u
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                ru = x
            rv = parent[v]
            if rv != v and parent[rv] != rv:
                x = v
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                rv = x
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += e >> 32
                need -= 1
                if need == 0:
                    return total
        return -1

    it = iter(nums)
    next(it)
    next(it)
    edges = list(zip(it, it, it))
    del nums, it
    edges.sort(key=itemgetter(2))
    for u, v, w in edges:
        ru = parent[u]
        if ru != u and parent[ru] != ru:
            x = u
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            ru = x
        rv = parent[v]
        if rv != v and parent[rv] != rv:
            x = v
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            rv = x
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            need -= 1
            if need == 0:
                return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ans = solve(data)
    out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(out, "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
