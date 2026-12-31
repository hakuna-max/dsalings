"""[填空] L02 · 常见复杂度增长阶排序与比值判别

讲次：L02 · 教材：2.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/a11-asymptotic-notations-and-limits

要求：
1. rank_growth_rates()：按渐近增长速度从慢到快排列以下 7 个标签：
   {"n!", "n", "1", "n^2", "log n", "2^n", "n log n"}
2. compare_asymptotic(f, g, ns)：给定递增采样点 ns（正整数列表，长度 >= 2），
   取排序后后半段起点 mid = len(ns) // 2 与终点 -1 计算比值变化 factor = r(ns[-1]) / r(ns[mid])
   （其中 r(n) = f(n) / g(n)）：
   - factor < 0.7：比值明显趋近 0，返回 "o"（f ∈ o(g)）
   - factor > 1.4：比值明显发散到 +∞，返回 "omega"（f ∈ omega(g)）
   - 否则：比值稳定在正有限常数带内，返回 "Theta"（f ∈ Theta(g)）
"""

from typing import Callable


def rank_growth_rates() -> list[str]:
    # TODO: 按渐近增长速度从慢到快返回列表
    return ["n!", "2^n", "n^2", "n log n", "n", "log n", "1"]


def compare_asymptotic(
    f: Callable[[int], float],
    g: Callable[[int], float],
    ns: list[int],
) -> str:
    # TODO: 根据比值 f(n) / g(n) 在采样点上的趋势返回 "o" / "Theta" / "omega"
    raise NotImplementedError("请补全 compare_asymptotic")


if __name__ == "__main__":
    import math

    ranks = rank_growth_rates()
    assert ranks[0] == "1" and ranks[-1] == "n!"
    ns = [16, 64, 256, 1024, 4096]
    assert compare_asymptotic(lambda n: n, lambda n: n * n, ns) == "o"
    assert compare_asymptotic(lambda n: 3 * n + 5, lambda n: n, ns) == "Theta"
    assert compare_asymptotic(lambda n: n * math.log2(n), lambda n: n, ns) == "omega"
    print("示例断言通过！")
