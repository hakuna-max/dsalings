"""[填空] L12 · 补全归并过程累加跨区间逆序对

讲次：L12 · 教材：8.3.1 & 8.5.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/e06-mergesort-inversion-count-and-list-sort

要求：
- count_inversions(arr)：返回满足 i < j 且 arr[i] > arr[j] 的逆序对总数。
- 不得修改传入的原列表 arr。
- 时间复杂度必须为 Theta(n log n)（校验器会验证比较次数预算）；禁止调用 sorted() / .sort()。
"""


def count_inversions(arr: list) -> int:
    # TODO: 基于稳定归并排序，在右半元素严格小于左半当前元素时累加 len(left) - i
    raise NotImplementedError("请补全 count_inversions")


if __name__ == "__main__":
    assert count_inversions([]) == 0
    assert count_inversions([1, 2, 3, 4]) == 0
    assert count_inversions([4, 3, 2, 1]) == 6
    assert count_inversions([2, 4, 1, 3, 5]) == 3
    print("示例断言通过。")
