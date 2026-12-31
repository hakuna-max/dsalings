"""参考解：L12 · 荷兰国旗三路快速排序

三指针循环不变式：
  arr[lo..lt-1] < pivot，arr[lt..i-1] == pivot，arr[i..gt] 待检，arr[gt+1..hi] > pivot。
当全为等值或仅有常数种重复键时，一次划分即可收缩大量重复元素，达 O(n)。
"""


def quicksort_3way(arr: list) -> None:
    def _qs(lo: int, hi: int) -> None:
        if lo >= hi:
            return
        pivot = arr[(lo + hi) // 2]
        lt = lo
        i = lo
        gt = hi
        while i <= gt:
            if arr[i] < pivot:
                arr[lt], arr[i] = arr[i], arr[lt]
                lt += 1
                i += 1
            elif arr[i] > pivot:
                arr[i], arr[gt] = arr[gt], arr[i]
                gt -= 1
            else:
                i += 1
        _qs(lo, lt - 1)
        _qs(gt + 1, hi)

    _qs(0, len(arr) - 1)


if __name__ == "__main__":
    data = [2, 0, 2, 1, 1, 0, 2, 1, 0]
    quicksort_3way(data)
    assert data == [0, 0, 0, 1, 1, 1, 2, 2, 2]
    print("示例断言通过。")
