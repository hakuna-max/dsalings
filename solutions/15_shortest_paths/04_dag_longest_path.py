"""参考解：L15 · DAG 拓扑序线性时间单源最长路径（CPM 基础）

时间复杂度：Theta(|V| + |E|)；空间复杂度：Theta(|V| + |E|)。
"""

from __future__ import annotations

import math
from collections import deque


def dag_longest_path(
    n: int,
    edges: list[tuple[int, int, int]],
    src: int,
) -> list[float]:
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v, w in edges:
        adj[u].append((v, w))
        indeg[v] += 1

    q: deque[int] = deque(i for i in range(n) if indeg[i] == 0)
    topo: list[int] = []
    while q:
        u = q.popleft()
        topo.append(u)
        for v, _ in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    if len(topo) != n:
        raise ValueError("输入图包含有向环，不是 DAG")

    dist = [-math.inf] * n
    dist[src] = 0.0
    for u in topo:
        if dist[u] == -math.inf:
            continue
        for v, w in adj[u]:
            cand = dist[u] + w
            if cand > dist[v]:
                dist[v] = cand
    return dist


if __name__ == "__main__":
    edges = [(0, 1, 3), (0, 2, 2), (1, 3, 4), (2, 1, 5), (2, 3, 1)]
    assert dag_longest_path(4, edges, 0) == [0.0, 7.0, 2.0, 11.0]
    print("示例断言通过！")
