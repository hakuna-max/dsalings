"""[计数实验] L03 · 对比定长扩容与倍增扩容总拷贝数

讲次：L03 · 教材：3.3.5
讲义：https://learn.hakuna.work/courses/dsa/nodes/b05-amortized-aggregate-and-accounting

要求：
实现 simulate_appends(n, strategy)，模拟向初始容量为 4 的空动态数组连续尾插 n 个元素：
- 当插入前 size == cap 时触发扩容：
  - strategy == "linear"：cap += 10
  - strategy == "double"：cap *= 2
  - 其他 strategy 抛出 ValueError
- 每次扩容将已有 size 个元素拷贝到新数组（total_copies += size，resize_count += 1）。
- 返回字典：{"total_copies": int, "resize_count": int, "final_capacity": int}。
"""


def simulate_appends(n: int, strategy: str) -> dict[str, int]:
    if n < 0:
        raise ValueError("n 必须为非负整数")
    # TODO: 模拟扩容过程并累计拷贝数与扩容次数
    raise NotImplementedError("请补全 simulate_appends")


if __name__ == "__main__":
    lin = simulate_appends(100, "linear")
    dbl = simulate_appends(100, "double")
    print(f"n=100 定长扩容拷贝数: {lin['total_copies']}, 倍增扩容拷贝数: {dbl['total_copies']}")
    assert dbl["total_copies"] < 2 * 100
    assert lin["total_copies"] > dbl["total_copies"] * 2
    print("示例断言通过！")
