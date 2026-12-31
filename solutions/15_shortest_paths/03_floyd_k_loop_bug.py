"""参考解：L15 · Floyd-Warshall 全源最短路

阶段 DP 不变量：第 k 轮外层循环完成后，dist[i][j] 保存仅允许经过 {0..k} 的最短距离。
时间复杂度：Theta(|V|^3)；空间复杂度：Theta(|V|^2)。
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

    for k in range(n):
        for i in range(n):
            dik = dist[i][k]
            if dik == math.inf:
                continue
            for j in range(n):
                cand = dik + dist[k][j]
                if cand < dist[i][j]:
                    dist[i][j] = cand

    for i in range(n):
        if dist[i][i] < 0:
            return None
    return dist


if __name__ == "__main__":
    edges = [(0, 3, 1), (3, 2, 1), (2, 1, 1), (0, 1, 100)]
    d = floyd_warshall(4, edges)
    assert d is not None and d[0][1] == 3.0
    print("示例断言通过！")
