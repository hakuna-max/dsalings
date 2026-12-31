"""参考解：模块 F 综合 Quiz（骨干网 MST + 字典序最小 ETL 拓扑调度）

- min_backbone_cost：Kruskal + 路径压缩/按秩合并并查集，O(|E| log |E|)。
- schedule_etl_pipeline：最小堆版 Kahn 拓扑排序，O((|V| + |E|) log |V|)。
"""

from __future__ import annotations

import heapq


def min_backbone_cost(
    n: int,
    links: list[tuple[int, int, int]],
) -> int | None:
    if n <= 1:
        return 0
    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x: int, y: int) -> bool:
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        if rank[rx] < rank[ry]:
            parent[rx] = ry
        elif rank[rx] > rank[ry]:
            parent[ry] = rx
        else:
            parent[ry] = rx
            rank[rx] += 1
        return True

    total = 0
    edges_used = 0
    for u, v, cost in sorted(links, key=lambda e: e[2]):
        if union(u, v):
            total += cost
            edges_used += 1
            if edges_used == n - 1:
                return total
    return None


def schedule_etl_pipeline(
    tasks: list[str],
    deps: list[tuple[str, str]],
) -> list[str] | None:
    adj: dict[str, list[str]] = {t: [] for t in tasks}
    indeg: dict[str, int] = {t: 0 for t in tasks}
    for pre, post in deps:
        adj[pre].append(post)
        indeg[post] += 1

    heap: list[str] = [t for t in tasks if indeg[t] == 0]
    heapq.heapify(heap)
    order: list[str] = []
    while heap:
        u = heapq.heappop(heap)
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                heapq.heappush(heap, v)

    return order if len(order) == len(tasks) else None


if __name__ == "__main__":
    assert min_backbone_cost(4, [(0, 1, 1), (0, 2, 4), (1, 2, 2), (2, 3, 3)]) == 6
    assert schedule_etl_pipeline(["C", "A", "B"], [("C", "B")]) == ["A", "C", "B"]
    print("示例断言通过。")
