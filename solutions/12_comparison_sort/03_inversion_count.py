"""参考解：L12 · 归并分治 Theta(n log n) 逆序对计数

合并已升序的 left 和 right 时，若 right[j] < left[i]，
则 left[i..end] 全部元素均与 right[j] 构成逆序对，一次累加 len(left) - i。
时间复杂度：Theta(n log n)；空间复杂度：Theta(n)。
"""


def _sort_count(arr: list) -> tuple[list, int]:
    n = len(arr)
    if n <= 1:
        return list(arr), 0
    mid = n // 2
    left, inv_l = _sort_count(arr[:mid])
    right, inv_r = _sort_count(arr[mid:])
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


def count_inversions(arr: list) -> int:
    _, total = _sort_count(arr)
    return total


if __name__ == "__main__":
    assert count_inversions([]) == 0
    assert count_inversions([1, 2, 3, 4]) == 0
    assert count_inversions([4, 3, 2, 1]) == 6
    assert count_inversions([2, 4, 1, 3, 5]) == 3
    print("示例断言通过！")
