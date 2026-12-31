"""[计数实验] L01 · 追踪树形递归指数级冗余调用并记忆化

讲次：L01 · 教材：1.4.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/a07-tree-recursion-and-redundancy

要求：
- 实现 fib_memo(n, memo=None)，返回第 n 项斐波那契数（F(0)=0, F(1)=1）。
- 请保留函数名 fib_memo 及可选参数 memo=None，并确保 n=15 时总调用次数 <= 31。
  （提示：朴素树形递归在 n=15 时会产生 1973 次调用。）
"""


def fib_memo(n: int, memo: dict[int, int] | None = None) -> int:
    if n < 0:
        raise ValueError("n 必须为非负整数")
    # TODO: 下面仍是朴素树形递归，请加入字典记忆化以消除重叠子问题
    if n <= 1:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)


if __name__ == "__main__":
    assert fib_memo(0) == 0
    assert fib_memo(1) == 1
    assert fib_memo(10) == 55
    print("示例断言通过。提示：运行 dsalings 检查调用次数预算。")
