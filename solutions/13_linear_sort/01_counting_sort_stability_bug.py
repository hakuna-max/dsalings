"""参考解：L13 · 稳定计数排序（倒序写回）

前缀和 count[k] 表示键 <= k 的累计数量。
从后向前（reversed(records)）写回，确保靠后的等值记录先占据靠右槽位，严格保持稳定性。
时间复杂度：Theta(n + k)；空间复杂度：Theta(n + k)。
"""


def counting_sort_records(
    records: list[tuple[int, str]],
    max_key: int,
) -> list[tuple[int, str]]:
    if not records:
        return []
    count = [0] * (max_key + 1)
    for k, _ in records:
        if k < 0 or k > max_key:
            raise ValueError(f"键 {k} 超出值域 [0, {max_key}]")
        count[k] += 1
    for k in range(1, max_key + 1):
        count[k] += count[k - 1]
    out: list[tuple[int, str]] = [records[0]] * len(records)
    for rec in reversed(records):
        k = rec[0]
        count[k] -= 1
        out[count[k]] = rec
    return out


if __name__ == "__main__":
    recs = [(2, "a"), (1, "x"), (2, "b"), (1, "y"), (2, "c")]
    assert counting_sort_records(recs, 2) == [(1, "x"), (1, "y"), (2, "a"), (2, "b"), (2, "c")]
    print("示例断言通过。")
