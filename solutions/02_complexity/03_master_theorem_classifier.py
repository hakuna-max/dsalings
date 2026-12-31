"""参考解：L02 · 主定理（Master Theorem）三情形分类器

T(n) = aT(n/b) + Theta(n^d)，临界指数 c = log_b(a)。
时间复杂度：O(1)；空间复杂度：O(1)。
"""

import math


def classify_master(a: float, b: float, d: float) -> str:
    if a < 1 or b <= 1 or d < 0:
        return "invalid"
    eps = 1e-9
    c = math.log(a, b)
    if d < c - eps:
        return "case1"
    if abs(d - c) <= eps:
        return "case2"
    return "case3"


if __name__ == "__main__":
    assert classify_master(2, 2, 1) == "case2"
    assert classify_master(4, 2, 1) == "case1"
    assert classify_master(2, 2, 2) == "case3"
    assert classify_master(0, 2, 1) == "invalid"
    print("示例断言通过。")
