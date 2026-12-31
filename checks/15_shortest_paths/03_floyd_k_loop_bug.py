"""Layer 2 check for l15_03_floyd_k_loop_bug."""

from __future__ import annotations

import math

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.floyd_warshall

    # Multi-hop reversed intermediate indices (breaks i-j-k loop order!)
    edges = [(0, 4, 1), (4, 3, 1), (3, 2, 1), (2, 1, 1), (0, 1, 99), (0, 4, 10)]  # includes parallel edge
    d = fn(5, edges)
    if d is None or d[0][1] != 4.0 or d[0][4] != 1.0 or d[1][0] != math.inf:
        raise CheckFailure(
            f"多跳路径矩阵异常：{d}",
            "请确认将中转点 k 作为最外层循环：for k -> for i -> for j，并保留平行边最小权。",
        )

    # Negative edges without cycle
    d2 = fn(3, [(0, 1, 4), (1, 2, -2), (0, 2, 5)])
    assert d2 is not None and d2[0][2] == 2.0

    # Negative cycle returns None
    assert fn(3, [(0, 1, 1), (1, 2, -3), (2, 0, 1)]) is None
    assert fn(2, [(0, 0, -1)]) is None
