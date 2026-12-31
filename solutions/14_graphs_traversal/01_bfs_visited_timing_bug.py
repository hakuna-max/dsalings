"""参考解：L14 · BFS 波纹扩散（入队即标记 visited）

不变量：节点在入队瞬间加入 visited，确保每个可达顶点最多入队与出队各 1 次。
时间复杂度：O(|V| + |E|)；空间复杂度：O(|V|)。
"""

from __future__ import annotations

from collections import deque


def bfs_traverse(adj: dict[int, list[int]], start: int) -> tuple[list[int], int]:
    visited: set[int] = {start}
    q: deque[int] = deque([start])
    enqueue_count = 1
    order: list[int] = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj.get(u, []):
            if v not in visited:
                visited.add(v)
                q.append(v)
                enqueue_count += 1
    return order, enqueue_count


if __name__ == "__main__":
    g = {0: [1, 2], 1: [0, 3], 2: [0, 3], 3: [1, 2]}
    order, enq = bfs_traverse(g, 0)
    assert len(order) == 4 and enq == 4
    print("示例断言通过。")
