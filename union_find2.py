#!/usr/bin/env python3
"""Union-Find (Disjoint Set) — path compression + union by rank."""
import sys
class UnionFind:
    def __init__(self, n): self.parent = list(range(n)); self.rank = [0]*n; self.count = n
    def find(self, x):
        while self.parent[x] != x: self.parent[x] = self.parent[self.parent[x]]; x = self.parent[x]
        return x
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry: return False
        if self.rank[rx] < self.rank[ry]: rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]: self.rank[rx] += 1
        self.count -= 1; return True
    def connected(self, x, y): return self.find(x) == self.find(y)
    def components(self):
        groups = {}
        for i in range(len(self.parent)): groups.setdefault(self.find(i), []).append(i)
        return list(groups.values())
def cli():
    n = int(sys.argv[1]) if len(sys.argv)>1 else 10
    uf = UnionFind(n)
    import random; random.seed(42)
    edges = [(random.randint(0,n-1), random.randint(0,n-1)) for _ in range(n)]
    for u,v in edges: uf.union(u,v)
    print(f"  Nodes: {n}, Components: {uf.count}")
    for comp in uf.components(): print(f"    {comp}")
if __name__ == "__main__": cli()
