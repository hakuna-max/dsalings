"""参考解：L15 · Bellman-Ford 负权环检测与外汇套利建模

时间复杂度：O(|V| |E|)；空间复杂度：O(|V| + |E|)。
"""

from __future__ import annotations

import math


def bellman_ford(
    n: int,
    edges: list[tuple[int, int, float]],
    src: int,
) -> list[float] | None:
    eps = 1e-12
    dist = [math.inf] * n
    dist[src] = 0.0
    for _ in range(max(0, n - 1)):
        updated = False
        for u, v, w in edges:
            if dist[u] < math.inf and dist[u] + w < dist[v] - eps:
                dist[v] = dist[u] + w
                updated = True
        if not updated:
            return dist
    for u, v, w in edges:
        if dist[u] < math.inf and dist[u] + w < dist[v] - eps:
            return None
    return dist


def has_fx_arbitrage(
    currencies: list[str],
    rates: list[tuple[str, str, float]],
) -> bool:
    if not currencies or not rates:
        return False
    idx = {c: i for i, c in enumerate(currencies)}
    super_src = len(currencies)
    edges: list[tuple[int, int, float]] = [(super_src, i, 0.0) for i in range(len(currencies))]
    for base, quote, rate in rates:
        if rate <= 0:
            raise ValueError("汇率必须为正数")
        edges.append((idx[base], idx[quote], -math.log(rate)))
    return bellman_ford(len(currencies) + 1, edges, super_src) is None


if __name__ == "__main__":
    assert bellman_ford(3, [(0, 1, 4), (1, 2, -2), (0, 2, 5)], 0) == [0.0, 4.0, 2.0]
    assert bellman_ford(2, [(0, 1, -1), (1, 0, -1)], 0) is None
    assert has_fx_arbitrage(["USD", "EUR", "GBP"], [("USD", "EUR", 0.9), ("EUR", "GBP", 0.9), ("GBP", "USD", 1.3)]) is True
    print("示例断言通过。")
