"""参考解：L16 · Kruskal 最小生成树（按边权升序 + 并查集避环）

切割定理保证每次选取跨不同连通分量的最轻边都是安全边。
时间复杂度：O(|E| log |E|)；空间复杂度：O(|V| + |E|)。
"""

from __future__ import annotations


class _DSU:
    def __init__(self, n: int) -> None:
        self._p = list(range(n))
        self._r = [0] * n

    def find(self, x: int) -> int:
        while self._p[x] != x:
            self._p[x] = self._p[self._p[x]]
            x = self._p[x]
        return x

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self._r[rx] < self._r[ry]:
            self._p[rx] = ry
        elif self._r[rx] > self._r[ry]:
            self._p[ry] = rx
        else:
            self._p[ry] = rx
            self._r[rx] += 1
        return True


def kruskal_mst(
    n: int,
    edges: list[tuple[int, int, int]],
) -> tuple[int, list[tuple[int, int, int]]] | None:
    if n == 0:
        return (0, [])
    dsu = _DSU(n)
    sorted_edges = sorted(edges, key=lambda e: e[2])
    chosen: list[tuple[int, int, int]] = []
    total = 0
    for u, v, w in sorted_edges:
        if dsu.union(u, v):
            chosen.append((u, v, w))
            total += w
            if len(chosen) == n - 1:
                break
    if len(chosen) != n - 1:
        return None
    return (total, chosen)


if __name__ == "__main__":
    edges = [(0, 1, 1), (0, 2, 2), (1, 2, 3), (2, 3, 10)]
    res = kruskal_mst(4, edges)
    assert res is not None and res[0] == 13 and len(res[1]) == 3
    print("示例断言通过！")
