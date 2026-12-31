"""参考解：L11 · Floyd 自底向上 O(n) 原地建最大堆

级数求和证明：sum_{h=0}^{floor(log2 n)} ceil(n / 2^{h+1}) * 2h <= 2n。
时间复杂度：严格 O(n)；额外空间复杂度：O(1)。
"""


def _sift_down(arr: list, i: int, n: int) -> None:
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        largest = i
        if left < n and arr[left] > arr[largest]:
            largest = left
        if right < n and arr[right] > arr[largest]:
            largest = right
        if largest == i:
            break
        arr[i], arr[largest] = arr[largest], arr[i]
        i = largest


def floyd_heapify_max(arr: list) -> None:
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(arr, i, n)


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5, 6, 7]
    floyd_heapify_max(data)
    assert all(data[i] >= data[2 * i + 1] for i in range(len(data) // 2))
    print("示例断言通过！")
