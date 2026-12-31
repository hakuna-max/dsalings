"""参考解：L12 · 插入排序与逆序对搬移计数

循环不变式：第 i 轮开始前 arr[0..i-1] 已稳定升序。
每次内层搬移恰好消除 1 个逆序对，故总搬移数 shifts == I。
时间复杂度：Theta(n + I)（近有序数组呈线性表现）；空间复杂度：O(1)。
"""


def insertion_sort_with_shifts(arr: list) -> int:
    shifts = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            shifts += 1
            j -= 1
        arr[j + 1] = key
    return shifts


if __name__ == "__main__":
    data = [2, 4, 1, 3]
    shifts = insertion_sort_with_shifts(data)
    assert data == [1, 2, 3, 4]
    assert shifts == 3
    print("示例断言通过！")
