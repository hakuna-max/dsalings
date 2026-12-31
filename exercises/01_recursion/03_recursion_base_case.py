"""[改错] L01 · 修复递归基准情形与收敛方向

讲次：L01 · 教材：1.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/a05-recursion-rules-and-induction

要求：
- power_recursive(base, exp)：计算整数幂 base^exp（exp >= 0）；exp < 0 时抛出 ValueError。
- sum_digits(n)：返回非负整数 n 的各位数字之和；n < 0 时抛出 ValueError。
- 两者均须使用合法递归（基准情形 + 严格向基准情形收敛）。
"""


def power_recursive(base: int, exp: int) -> int:
    # TODO: 缺少负指数校验与 exp == 0 的基准情形
    return base * power_recursive(base, exp - 1)


def sum_digits(n: int) -> int:
    # TODO: 缺少负输入校验，且递归参数未严格缩小
    if n == 0:
        return 0
    return (n % 10) + sum_digits(n)


if __name__ == "__main__":
    assert power_recursive(2, 0) == 1
    assert power_recursive(3, 4) == 81
    assert sum_digits(0) == 0
    assert sum_digits(12045) == 12
    print("示例断言通过。")
