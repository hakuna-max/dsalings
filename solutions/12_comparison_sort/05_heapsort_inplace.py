"""参考解：L12 · 原地堆排序（建最大堆 + 换尾缩容下沉）

每轮把堆顶最大值换到末尾下标 end 后，必须将堆有效上界缩小为 end（区间 [0, end)）。
时间复杂度：最坏/平均/最好均为 O(n log n)；额外空间复杂度：O(1)（非稳定）。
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
        _sift_down(arr, 0, end)


if __name__ == "__main__":
    data = [12, 3, 19, 7, 1, 15, 3]
    heapsort(data)
    assert data == [1, 3, 3, 7, 12, 15, 19]
    print("示例断言通过。")
