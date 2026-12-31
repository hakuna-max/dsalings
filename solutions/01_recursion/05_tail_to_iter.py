"""参考解：L01 · 迭代阶乘与迭代快速幂

使用显式循环替代递归栈帧，避免 CPython 递归深度上限限制。
时间复杂度：factorial_iter 为 O(n)，fast_pow_iter 为 O(log exp)；辅助空间均为 O(1)。
"""


def factorial_iter(n: int) -> int:
    if n < 0:
        raise ValueError("n 必须为非负整数")
    acc = 1
    for i in range(2, n + 1):
        acc *= i
    return acc


def fast_pow_iter(base: int, exp: int) -> int:
    if exp < 0:
        raise ValueError("exp 必须为非负整数")
    ans = 1
    cur = base
    e = exp
    while e > 0:
        if e & 1:
            ans *= cur
        e >>= 1
        if e > 0:
            cur *= cur
    return ans


if __name__ == "__main__":
    assert factorial_iter(0) == 1
    assert factorial_iter(5) == 120
    assert fast_pow_iter(2, 0) == 1
    assert fast_pow_iter(3, 5) == 243
    print("示例断言通过！")
