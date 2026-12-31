"""Layer 2 check for l15_04_dag_longest_path."""

from __future__ import annotations

import math

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.dag_longest_path

    # Includes unreachable source-less node 0 and negative edge weight
    edges = [(0, 2, 100), (1, 2, 5), (1, 3, 2), (2, 3, -1), (3, 4, 6)]
    got = fn(5, edges, 1)
    exp = [-math.inf, 0.0, 5.0, 4.0, 10.0]
    if got != exp:
        raise CheckFailure(
            f"dag_longest_path 返回 {got}，期望 {exp}",
            "请按拓扑序松弛，并跳过不可达顶点（dist[u] == -math.inf）。",
        )

    # Cycle detection must raise ValueError
    for cyclic in ([(0, 1, 1), (1, 0, 1)], [(0, 0, 2)]):
        try:
            fn(2, cyclic, 0)
            raise CheckFailure(f"有环图 {cyclic} 应抛出 ValueError")
        except ValueError:
            pass
