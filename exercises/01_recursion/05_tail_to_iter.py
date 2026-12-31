"""[填空] L01 · 递归改写为常数空间迭代

讲次：L01 · 教材：1.4.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/a08-tail-recursion-and-iteration

要求：
- CPython 不做尾调用优化，请用迭代（O(1) 辅助空间）实现以下两个函数：
  1. factorial_iter(n)：返回 n!（n < 0 抛 ValueError；需支持 n=2000 不栈溢出）。
  2. fast_pow_iter(base, exp)：用迭代快速幂返回 base^exp（exp < 0 抛 ValueError；O(log exp)）。
"""


def factorial_iter(n: int) -> int:
    # TODO: 改写为循环迭代
    raise NotImplementedError("请补全 factorial_iter")


def fast_pow_iter(base: int, exp: int) -> int:
    # TODO: 使用二进制快速幂迭代实现
    raise NotImplementedError("请补全 fast_pow_iter")


if __name__ == "__main__":
    assert factorial_iter(0) == 1
    assert factorial_iter(5) == 120
    assert fast_pow_iter(2, 0) == 1
    assert fast_pow_iter(3, 5) == 243
    print("示例断言通过。")
