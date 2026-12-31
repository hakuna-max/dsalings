"""Layer 2 check for l14_01_bfs_visited_timing_bug."""

from __future__ import annotations

from collections import deque

from checks._lib.diagnostics import CheckFailure


def _distances(adj: dict[int, list[int]], start: int) -> dict[int, int]:
    dist = {start: 0}
    q: deque[int] = deque([start])
    while q:
        u = q.popleft()
        for v in adj.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def verify(mod, _target_path) -> None:
    fn = mod.bfs_traverse

    # Complete graph K_12 (worst case for late visited marking!)
    n = 12
    k12 = {i: [j for j in range(n) if j != i] for i in range(n)}
    order, enq = fn(k12, 0)
    if len(order) != n or set(order) != set(range(n)):
        raise CheckFailure(f"K_12 访问序列不完整：{order}")
    if enq != n:
        raise CheckFailure(
            f"K_12 累计入队 {enq} 次，期望严格等于顶点数 {n}",
            "必须在入队瞬间立刻将节点加入 visited，而非出队后再标记。",
        )

    # 5x5 grid graph (check BFS level monotonicity + exact enqueue count)
    grid: dict[int, list[int]] = {}
    for r in range(5):
        for c in range(5):
            u = r * 5 + c
            grid[u] = []
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < 5 and 0 <= nc < 5:
                    grid[u].append(nr * 5 + nc)
    order2, enq2 = fn(grid, 0)
    dist = _distances(grid, 0)
    if len(order2) != 25 or set(order2) != set(range(25)) or enq2 != 25:
        raise CheckFailure(f"5x5 网格图结果异常：len={len(order2)}, enq={enq2}")
    lvl_seq = [dist[u] for u in order2]
    if lvl_seq != sorted(lvl_seq):
        raise CheckFailure("BFS 访问顺序未满足按层距离单调非降")
