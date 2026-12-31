"""[改错] L11 · 修复最大堆下沉仅比左孩子忽视右孩子 Bug

讲次：L11 · 教材：7.3.1–7.3.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/d13-heap-push-sift-up-and-pop-sift-down

课程统一口径：
- 自定义二叉堆默认指最大堆（父 >= 子），底层数组采用 0-based 下标。
- 禁止导入 heapq。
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
            # TODO: 此处仅检查了左孩子，当右孩子更大时会破坏最大堆堆序！
            if left < n and self._data[left] > self._data[i]:
                self._data[i], self._data[left] = self._data[left], self._data[i]
                i = left
            else:
                break


if __name__ == "__main__":
    h = MaxHeap()
    for v in (10, 4, 8, 1, 2, 7, 9):
        h.push(v)
    assert [h.pop() for _ in range(len(h))] == [10, 9, 8, 7, 4, 2, 1]
    print("示例断言通过！")
