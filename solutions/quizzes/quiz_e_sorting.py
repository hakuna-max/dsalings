"""参考解：模块 E 综合 Quiz（稳定归并排序 + 逆序对乱序度审计）

单一归并分治核心同时保证稳定性与 Theta(n log n) 最坏时间界。
时间复杂度：Theta(n log n)；空间复杂度：Theta(n)。
"""


def _merge_sort_count(arr: list) -> tuple[list, int]:
    n = len(arr)
    if n <= 1:
        return list(arr), 0
    mid = n // 2
    left, inv_l = _merge_sort_count(arr[:mid])
    right, inv_r = _merge_sort_count(arr[mid:])
    merged: list = []
    inv = inv_l + inv_r
    i = 0
    j = 0
    len_l = len(left)
    while i < len_l and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            inv += len_l - i
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, inv


def stable_sort_trades(trades: list) -> list:
    out, _ = _merge_sort_count(trades)
    return out


def count_out_of_order_pairs(timestamps: list) -> int:
    _, inv = _merge_sort_count(timestamps)
    return inv


if __name__ == "__main__":
    assert stable_sort_trades([3, 1, 2, 1]) == [1, 1, 2, 3]
    assert count_out_of_order_pairs([5, 2, 6, 1]) == 4
    print("示例断言通过。")
