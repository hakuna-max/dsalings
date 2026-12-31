"""参考解：L03 · 定长扩容 vs 倍增扩容聚合分析模拟

几何级数：4 + 8 + 16 + ... + < n  < 2n，故倍增扩容摊还拷贝成本为 O(1)。
定长增量 (+10)：拷贝总数为等差级数之和，呈 Theta(n^2)。
"""


def simulate_appends(n: int, strategy: str) -> dict[str, int]:
    if n < 0:
        raise ValueError("n 必须为非负整数")
    if strategy not in ("linear", "double"):
        raise ValueError(f"未知扩容策略：{strategy!r}")
    cap = 4
    size = 0
    total_copies = 0
    resize_count = 0
    for _ in range(n):
        if size == cap:
            total_copies += size
            resize_count += 1
            if strategy == "linear":
                cap += 10
            else:
                cap *= 2
        size += 1
    return {
        "total_copies": total_copies,
        "resize_count": resize_count,
        "final_capacity": cap,
    }


if __name__ == "__main__":
    lin = simulate_appends(100, "linear")
    dbl = simulate_appends(100, "double")
    print(f"n=100 定长扩容拷贝数: {lin['total_copies']}, 倍增扩容拷贝数: {dbl['total_copies']}")
    assert dbl["total_copies"] < 2 * 100
    assert lin["total_copies"] > dbl["total_copies"] * 2
    print("示例断言通过。")
