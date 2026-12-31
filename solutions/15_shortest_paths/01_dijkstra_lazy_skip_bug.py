"""参考解：L15 · 堆优化 Dijkstra 与 heapq 惰性跳过

当旧的 (d, u) 记录出堆且 d > dist[u] 时立即 continue 跳过，
确保每个可达顶点严格仅展开一次。
时间复杂度：O((|V| + |E|) log |V|)；空间复杂度：O(|V| + |E|)。
"""

from __future__ import annotations

import heapq
import math


def dijkstra(
    n: int,
    adj: list[list[tuple[int, int]]],
    src: int,
) -> tuple[list[float], int]:
    for u in range(n):
        for _, w in adj[u]:
            if w < 0:
                raise ValueError("Dijkstra 不支持负权边")
    dist = [math.inf] * n
    dist[src] = 0.0
    heap: list[tuple[float, int]] = [(0.0, src)]
    expand_count = 0
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        expand_count += 1
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist, expand_count


if __name__ == "__main__":
    g = [
        [(1, 1), (2, 10), (3, 3)],
        [(2, 5)],
        [],
        [(2, 1)],
    ]
    dist, expands = dijkstra(4, g, 0)
    assert dist == [0.0, 1.0, 4.0, 3.0]
    assert expands == 4
    print("示例断言通过！")
