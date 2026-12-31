"""[填空] L15 · 补全 Bellman-Ford 负权环检测与外汇套利

讲次：L15 · 教材：9.4.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/f13-negative-cycle-and-fx-arbitrage

要求：
1. bellman_ford(n, edges, src) -> list[float] | None：
   edges 元素为 (u, v, w)（允许负权）。对全图边松弛 n - 1 轮后做第 n 轮检测：
   若存在从 src 可达的负权环，返回 None；否则返回最短距离列表（不可达为 math.inf）。
   （注意：不可达的负权环不应触发返回 None。浮点松弛请使用容差 eps = 1e-12。）
2. has_fx_arbitrage(currencies, rates) -> bool：
   rates 元素为 (base, quote, rate)，表示 1 单位 base 可换 rate 单位 quote。
   利用 -math.log(rate) 转化为是否存在负权环（乘积 > 1 即存在套利机会）。
"""

from __future__ import annotations

import math


def bellman_ford(
    n: int,
    edges: list[tuple[int, int, float]],
    src: int,
) -> list[float] | None:
    # TODO: 执行 n - 1 轮松弛 + 第 n 轮可达负权环检测
    raise NotImplementedError("请补全 bellman_ford")


def has_fx_arbitrage(
    currencies: list[str],
    rates: list[tuple[str, str, float]],
) -> bool:
    # TODO: 用 w = -math.log(rate) 建图，添加超级源点调用 bellman_ford 判负环
    raise NotImplementedError("请补全 has_fx_arbitrage")


if __name__ == "__main__":
    assert bellman_ford(3, [(0, 1, 4), (1, 2, -2), (0, 2, 5)], 0) == [0.0, 4.0, 2.0]
    assert bellman_ford(2, [(0, 1, -1), (1, 0, -1)], 0) is None
    assert has_fx_arbitrage(["USD", "EUR", "GBP"], [("USD", "EUR", 0.9), ("EUR", "GBP", 0.9), ("GBP", "USD", 1.3)]) is True
    print("示例断言通过。")
