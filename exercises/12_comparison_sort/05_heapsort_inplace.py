"""[改错] L12 · 修复原地堆排序换尾缩容下标越界 Bug

讲次：L12 · 教材：7.5.1
讲义：https://learn.hakuna.work/courses/dsa/nodes/e10-heapsort-inplace-algorithm

要求：
- heapsort(arr)：原地升序排序 arr（0-based 最大堆建堆 + 反复换尾缩容下沉）。
- 时间复杂度最坏 Theta(n log n)，额外空间复杂度 O(1)。
- 禁止使用 heapq / sorted() / .sort()。
"""


def _sift_down(arr: list, i: int, heap_size: int) -> None:
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        largest = i
        if left < heap_size and arr[left] > arr[largest]:
            largest = left
        if right < heap_size and arr[right] > arr[largest]:
            largest = right
        if largest == i:
            break
        arr[i], arr[largest] = arr[largest], arr[i]
        i = largest


def heapsort(arr: list) -> None:
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(arr, i, n)
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        # TODO: end 处已放置本轮最大值，下沉区间应缩小为 [0, end) 而非 end + 1！
        _sift_down(arr, 0, end + 1)


if __name__ == "__main__":
    data = [12, 3, 19, 7, 1, 15, 3]
    heapsort(data)
    assert data == [1, 3, 3, 7, 12, 15, 19]
    print("示例断言通过！")
