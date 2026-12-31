"""Layer 2 check for l15_01_dijkstra_lazy_skip_bug."""

from __future__ import annotations

import math

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.dijkstra

    # Negative edge must raise ValueError
    try:
        fn(2, [[(1, -1)], []], 0)
        raise CheckFailure("负权边必须抛出 ValueError")
    except ValueError:
        pass

    # Multi-shortcut graph producing many stale heap entries for target node (n - 1)
    n = 10
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    target = n - 1
    for i in range(1, target):
        adj[0].append((i, i))
        adj[i].append((target, 100 - 10 * i))  # progressively better total distance!
    adj[0].append((target, 500))

    dist, expands = fn(n, adj, 0)
    if dist[target] != 28.0:  # via node 8: 8 + (100 - 80) = 28
        raise CheckFailure(f"最短距离错误：dist[{target}]={dist[target]}，期望 28.0")
    if expands != n:
        raise CheckFailure(
            f"展开次数 {expands} 超过可达顶点数 {n}",
            "请在 heappop 后立即加入惰性跳过：if d > dist[u]: continue。",
        )

    # Unreachable node stays math.inf and is not expanded
    adj2 = [[(1, 5)], [], [(1, 1)]]
    d2, e2 = fn(3, adj2, 0)
    assert d2 == [0.0, 5.0, math.inf] and e2 == 2
