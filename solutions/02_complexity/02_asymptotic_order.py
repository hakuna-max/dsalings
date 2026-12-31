"""参考解：L02 · 复杂度增长阶谱系与极限比值判别

比值极限判别法：
- lim f(n)/g(n) = 0     => f ∈ o(g)
- 0 < lim f(n)/g(n) < ∞ => f ∈ Theta(g)
- lim f(n)/g(n) = +∞    => f ∈ omega(g)
"""

from typing import Callable


def rank_growth_rates() -> list[str]:
    return ["1", "log n", "n", "n log n", "n^2", "2^n", "n!"]


def compare_asymptotic(
    f: Callable[[int], float],
    g: Callable[[int], float],
    ns: list[int],
) -> str:
    if len(ns) < 2:
        raise ValueError("采样点至少需要 2 个")
    ordered = sorted(ns)
    mid = len(ordered) // 2
    if mid >= len(ordered) - 1:
        mid = 0
    r_mid = f(ordered[mid]) / g(ordered[mid])
    r_last = f(ordered[-1]) / g(ordered[-1])
    if r_mid <= 0 or r_last <= 0:
        raise ValueError("采样区间内函数值应为正数")
    factor = r_last / r_mid
    if factor < 0.7:
        return "o"
    if factor > 1.4:
        return "omega"
    return "Theta"


if __name__ == "__main__":
    import math

    ranks = rank_growth_rates()
    assert ranks[0] == "1" and ranks[-1] == "n!"
    ns = [16, 64, 256, 1024, 4096]
    assert compare_asymptotic(lambda n: n, lambda n: n * n, ns) == "o"
    assert compare_asymptotic(lambda n: 3 * n + 5, lambda n: n, ns) == "Theta"
    assert compare_asymptotic(lambda n: n * math.log2(n), lambda n: n, ns) == "omega"
    print("示例断言通过！")
