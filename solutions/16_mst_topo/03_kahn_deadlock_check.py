"""参考解：L16 · Kahn BFS 入度表拓扑排序与死锁检测

每条依赖边 u -> v 逐条计入 indeg[v]（天然兼容重边）。
若最终输出顶点数 < n，等价于图中存在有向环路死锁。
时间复杂度：Theta(|V| + |E|)；空间复杂度：Theta(|V| + |E|)。
"""

from __future__ import annotations

from collections import deque


def kahn_toposort(n: int, edges: list[tuple[int, int]]) -> list[int] | None:
    adj: list[list[int]] = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1

    q: deque[int] = deque(i for i in range(n) if indeg[i] == 0)
    order: list[int] = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    return order if len(order) == n else None


if __name__ == "__main__":
    assert kahn_toposort(4, [(0, 1), (0, 2), (1, 3), (2, 3)]) in (
        [0, 1, 2, 3],
        [0, 2, 1, 3],
    )
    assert kahn_toposort(3, [(0, 1), (1, 2), (2, 0)]) is None
    print("示例断言通过。")
