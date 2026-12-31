"""参考解：L11 · 0-based 二叉最大堆（上浮与下沉）

下沉时必须在左右孩子中选择较大者（largest）与父节点比较并交换。
时间复杂度：push / pop 均为 O(log n)，peek 为 O(1)；空间复杂度 O(n)。
"""

from __future__ import annotations


class MaxHeap:
    def __init__(self) -> None:
        self._data: list = []

    def __len__(self) -> int:
        return len(self._data)

    def peek(self):
        if not self._data:
            raise IndexError("peek from empty MaxHeap")
        return self._data[0]

    def push(self, value) -> None:
        self._data.append(value)
        self._sift_up(len(self._data) - 1)

    def pop(self):
        if not self._data:
            raise IndexError("pop from empty MaxHeap")
        top = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return top

    def _sift_up(self, i: int) -> None:
        while i > 0:
            parent = (i - 1) // 2
            if self._data[i] > self._data[parent]:
                self._data[i], self._data[parent] = self._data[parent], self._data[i]
                i = parent
            else:
                break

    def _sift_down(self, i: int) -> None:
        n = len(self._data)
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            largest = i
            if left < n and self._data[left] > self._data[largest]:
                largest = left
            if right < n and self._data[right] > self._data[largest]:
                largest = right
            if largest == i:
                break
            self._data[i], self._data[largest] = self._data[largest], self._data[i]
            i = largest


if __name__ == "__main__":
    h = MaxHeap()
    for v in (10, 4, 8, 1, 2, 7, 9):
        h.push(v)
    assert [h.pop() for _ in range(len(h))] == [10, 9, 8, 7, 4, 2, 1]
    print("示例断言通过！")
