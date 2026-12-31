"""参考解：L02 · 嵌套变步长循环精确步数建模

RAM 模型逐行计数：
- linear: n ∈ Theta(n)
- triangle: 0 + 1 + ... + (n - 1) = n(n - 1)/2 ∈ Theta(n^2)
- doubling: ceil(log2 n)（n <= 1 时为 0）∈ Theta(log n)
- sqrt: ceil(sqrt(n)) ∈ Theta(sqrt(n))
"""

import math


def steps_linear(n: int) -> int:
    return max(0, n)


def steps_triangle(n: int) -> int:
    if n <= 1:
        return 0
    return n * (n - 1) // 2


def steps_doubling(n: int) -> int:
    if n <= 1:
        return 0
    return (n - 1).bit_length()


def steps_sqrt(n: int) -> int:
    if n <= 0:
        return 0
    return math.isqrt(n - 1) + 1


def complexity_classes() -> dict[str, str]:
    return {
        "linear": "Theta(n)",
        "triangle": "Theta(n^2)",
        "doubling": "Theta(log n)",
        "sqrt": "Theta(sqrt(n))",
    }


if __name__ == "__main__":
    assert steps_linear(10) == 10
    assert steps_triangle(5) == 10
    assert steps_doubling(16) == 4
    assert steps_sqrt(10) == 4
    print("示例断言通过。")
