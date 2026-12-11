"""Exact minimum spanning tree solver.

Reads the single graph file in /input and writes the MST total weight
(or -1 when the graph is disconnected) to /output/<id>.out.

Kruskal's algorithm: parse every integer in one C-speed pass, build
(w, u, v) edge tuples with zip so the sort runs entirely in C, then
scan edges in weight order with a union-find (path halving, union by
size), stopping as soon as n - 1 edges are taken.  Weights and the
total are exact Python integers, so totals past 2^63 are fine.
Standard library only, no network, deterministic.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()

    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    need = n - 1
    for w, u, v in edges:
        ru = find(u)
        rv = find(v)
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
