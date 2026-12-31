"""[改错] L15 · 修复堆优化 Dijkstra 漏写惰性跳过过期堆项

讲次：L15 · 教材：9.4.1
讲义：https://learn.hakuna.work/courses/dsa/nodes/f11-dijkstra-heap-optimization-and-lazy-skip

要求：
- dijkstra(n, adj, src) -> (dist, expand_count)：
  adj[u] 为 (v, w) 列表（w < 0 时抛出 ValueError）；不可达距离为 math.inf。
  expand_count 统计实际出堆并展开邻边的次数，须严格等于可达顶点数。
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
        # TODO: 漏写过期堆项惰性跳过判断（if d > dist[u]: continue）！
        expand_count += 1
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist, expand_count


if __name__ == "__main__":
    # 多条松弛路径会把节点 2 重复压入堆中
    g = [
        [(1, 1), (2, 10), (3, 3)],
        [(2, 5)],
        [],
        [(2, 1)],
    ]
    dist, expands = dijkstra(4, g, 0)
    assert dist == [0.0, 1.0, 4.0, 3.0]
    assert expands == 4, f"实际展开 {expands} 次，应为 4 次（跳过过期堆项）！"
    print("示例断言通过！")
