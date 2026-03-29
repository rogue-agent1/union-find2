#!/usr/bin/env python3
"""Union-Find (disjoint set) with rank and path compression."""
import sys

class UnionFind:
    def __init__(self):
        self.parent = {}
        self.rank = {}
        self.sizes = {}
        self.components = 0
    def make_set(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0
            self.sizes[x] = 1
            self.components += 1
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry: return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.sizes[rx] += self.sizes[ry]
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        self.components -= 1
        return True
    def connected(self, x, y):
        return self.find(x) == self.find(y)
    def size(self, x):
        return self.sizes[self.find(x)]

def test():
    uf = UnionFind()
    for i in range(6):
        uf.make_set(i)
    assert uf.components == 6
    uf.union(0, 1); uf.union(2, 3); uf.union(0, 2)
    assert uf.connected(0, 3)
    assert not uf.connected(0, 4)
    assert uf.size(0) == 4
    assert uf.components == 3
    print("  union_find2: ALL TESTS PASSED")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test": test()
    else: print("Union-Find disjoint set")
