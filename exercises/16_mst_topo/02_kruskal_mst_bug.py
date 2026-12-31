"""[改错] L16 · 修复 Kruskal 未判同连通分量导致成环 Bug

讲次：L16 · 教材：9.5.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/f19-kruskal-mst-algorithm

要求：
- kruskal_mst(n, edges) -> tuple[int, list[tuple[int, int, int]]] | None：
  edges 为无向带权边 (u, v, w)。
  返回 (total_weight, mst_edges)；若 n == 0 返回 (0, [])；若图不连通返回 None。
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
    sorted_edges = sorted(edges, key=lambda e: e[2])
    chosen: list[tuple[int, int, int]] = []
    total = 0
    for u, v, w in sorted_edges:
        # TODO: 直接按权贪心取前 n - 1 条边会成环并使原图不连通！请用 _DSU 判环避环。
        chosen.append((u, v, w))
        total += w
        if len(chosen) == n - 1:
            break
    if len(chosen) != n - 1:
        return None
    return (total, chosen)


if __name__ == "__main__":
    # 0-1-2 构成权值极小的三角形，必须跳过 (1, 2, 3) 而选择跨割边 (2, 3, 10)
    edges = [(0, 1, 1), (0, 2, 2), (1, 2, 3), (2, 3, 10)]
    res = kruskal_mst(4, edges)
    assert res is not None and res[0] == 13 and len(res[1]) == 3
    print("示例断言通过！")
