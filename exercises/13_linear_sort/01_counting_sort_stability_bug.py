"""[改错] L13 · 修复计数排序正序回填破坏稳定性

讲次：L13 · 教材：8.4.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/e12-counting-sort-and-stability

要求：
- counting_sort_records(records, max_key)：对 (key, label) 记录按整数 key（0 <= key <= max_key）
  执行稳定计数排序，返回新列表（不修改原列表）。
- 禁止调用 sorted() 或 .sort()。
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
    # TODO: 正序遍历原数组写回会翻转等值键的相对顺序，破坏稳定性！
    for rec in records:
        k = rec[0]
        count[k] -= 1
        out[count[k]] = rec
    return out


if __name__ == "__main__":
    recs = [(2, "a"), (1, "x"), (2, "b"), (1, "y"), (2, "c")]
    assert counting_sort_records(recs, 2) == [(1, "x"), (1, "y"), (2, "a"), (2, "b"), (2, "c")]
    print("示例断言通过！")
