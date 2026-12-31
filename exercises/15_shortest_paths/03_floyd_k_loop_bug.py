"""[改错] L15 · 修复 Floyd-Warshall 中转点 k 放内层 Bug

讲次：L15 · 教材：9.4.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/f15-floyd-warshall-all-pairs-dp

要求：
- floyd_warshall(n, edges) -> list[list[float]] | None：
  edges 为有向边 (u, v, w)（可能存在平行边或负权边）。
  返回 n×n 全源最短距离矩阵；若存在负权环（对角线 < 0），返回 None。
"""

from __future__ import annotations

import math


def floyd_warshall(
    n: int,
    edges: list[tuple[int, int, int]],
) -> list[list[float]] | None:
    dist = [[math.inf] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0.0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = float(w)

    # TODO: 中转顶点 k 必须作为最外层阶段循环，否则多跳路径无法完整松弛！
    for i in range(n):
        for j in range(n):
            for k in range(n):
                cand = dist[i][k] + dist[k][j]
                if cand < dist[i][j]:
                    dist[i][j] = cand

    for i in range(n):
        if dist[i][i] < 0:
            return None
    return dist


if __name__ == "__main__":
    # 0 -> 3 -> 2 -> 1 需依次通过高编号中转点 3 和低编号中转点 2 才能收敛
    edges = [(0, 3, 1), (3, 2, 1), (2, 1, 1), (0, 1, 100)]
    d = floyd_warshall(4, edges)
    assert d is not None and d[0][1] == 3.0
    print("示例断言通过！")
