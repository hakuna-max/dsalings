"""[改错] L14 · 修复 BFS 出队才标 visited 导致重复入队

讲次：L14 · 教材：9.3.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/f04-bfs-wavefront-and-implementation

要求：
- bfs_traverse(adj, start) -> (order, enqueue_count)：
  返回从 start 出发的 BFS 访问顺序列表，以及队列累计入队总次数 enqueue_count。
- 必须做到每个可达顶点至多入队一次（enqueue_count == len(order)），
  确保时间与空间严格 O(|V| + |E|)。
"""

from __future__ import annotations

from collections import deque


def bfs_traverse(adj: dict[int, list[int]], start: int) -> tuple[list[int], int]:
    visited: set[int] = set()
    q: deque[int] = deque([start])
    enqueue_count = 1
    order: list[int] = []
    while q:
        u = q.popleft()
        # TODO: 出队时才标记 visited，会导致公共邻居被多个前驱重复入队。
        if u in visited:
            continue
        visited.add(u)
        order.append(u)
        for v in adj.get(u, []):
            if v not in visited:
                q.append(v)
                enqueue_count += 1
    return order, enqueue_count


if __name__ == "__main__":
    # 菱形无向图：节点 3 是 1 和 2 的公共邻居
    g = {0: [1, 2], 1: [0, 3], 2: [0, 3], 3: [1, 2]}
    order, enq = bfs_traverse(g, 0)
    assert len(order) == 4 and enq == 4, f"入队次数应为 4，实际为 {enq}。"
    print("示例断言通过。")
