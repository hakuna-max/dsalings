"""参考解：L01 · 递归两要素与 Weiss 四法则

基准情形保证递归终止；每次递归严格减小问题规模（exp - 1 或 n // 10）。
时间复杂度：power_recursive 为 O(exp)，sum_digits 为 O(log10 n)。
"""


def power_recursive(base: int, exp: int) -> int:
    if exp < 0:
        raise ValueError("exp 必须为非负整数")
    if exp == 0:
        return 1
    return base * power_recursive(base, exp - 1)


def sum_digits(n: int) -> int:
    if n < 0:
        raise ValueError("n 必须为非负整数")
    if n < 10:
        return n
    return (n % 10) + sum_digits(n // 10)


if __name__ == "__main__":
    assert power_recursive(2, 0) == 1
    assert power_recursive(3, 4) == 81
    assert sum_digits(0) == 0
    assert sum_digits(12045) == 12
    print("示例断言通过。")
