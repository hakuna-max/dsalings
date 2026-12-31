"""参考解：L01 · 记忆化斐波那契消除重叠子问题

每个子问题 F(k) 仅真正计算一次，调用次数从指数级 1973（n=15）降至 2n - 1。
时间复杂度：O(n)；空间复杂度：O(n)（缓存 + 调用栈）。
"""


def fib_memo(n: int, memo: dict[int, int] | None = None) -> int:
    if n < 0:
        raise ValueError("n 必须为非负整数")
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        memo[n] = n
        return n
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


if __name__ == "__main__":
    assert fib_memo(0) == 0
    assert fib_memo(1) == 1
    assert fib_memo(10) == 55
    print("示例断言通过！")
