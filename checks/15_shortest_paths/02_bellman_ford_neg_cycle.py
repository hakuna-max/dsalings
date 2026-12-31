"""Layer 2 check for l15_02_bellman_ford_neg_cycle."""

from __future__ import annotations

import math

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    bf = mod.bellman_ford
    fx = mod.has_fx_arbitrage

    # Standard negative edges without negative cycle (cycle 1->3->2->1 has weight +1)
    res = bf(4, [(0, 1, 5), (0, 2, 4), (1, 3, 3), (2, 1, -6), (3, 2, 4)], 0)
    if res != [0.0, -2.0, 4.0, 1.0]:
        raise CheckFailure(f"Bellman-Ford 最短路错误：{res}，期望 [0.0, -2.0, 4.0, 1.0]")

    # Unreachable negative cycle must NOT trigger None!
    res_unreach = bf(4, [(0, 1, 2), (2, 3, -1), (3, 2, -1)], 0)
    if res_unreach != [0.0, 2.0, math.inf, math.inf]:
        raise CheckFailure(
            f"不可达负权环不应导致返回 None：实际返回 {res_unreach}",
            "松弛前请务必检查 dist[u] < math.inf。",
        )

    # Reachable negative cycle
    if bf(4, [(0, 1, 1), (1, 2, -2), (2, 3, -1), (3, 1, 1)], 0) is not None:
        raise CheckFailure("存在可达负权环时应返回 None")

    # FX arbitrage: exact break-even (no arbitrage despite floating-point roundoff!)
    assert fx(["USD", "EUR", "JPY"], [("USD", "EUR", 0.8), ("EUR", "JPY", 150.0), ("JPY", "USD", 1.0 / 120.0)]) is False
    # FX arbitrage: profitable cycle in disconnected component
    assert fx(
        ["CNY", "USD", "EUR", "GBP"],
        [("CNY", "USD", 0.14), ("USD", "EUR", 0.9), ("EUR", "GBP", 0.9), ("GBP", "USD", 1.25)],
    ) is True
    assert fx([], []) is False
