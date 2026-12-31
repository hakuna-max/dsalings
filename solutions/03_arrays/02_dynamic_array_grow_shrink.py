"""参考解：L03 · 动态数组倍增扩容与 1/4 迟滞缩容

势能函数 Phi = |2n - C| 可证明扩缩容混合序列下每次 append/pop 摊还时间为 O(1)。
"""


class DynamicArray:
    MIN_CAPACITY = 4

    def __init__(self) -> None:
        self._capacity = self.MIN_CAPACITY
        self._size = 0
        self._data: list = [None] * self._capacity

    @property
    def capacity(self) -> int:
        return self._capacity

    def __len__(self) -> int:
        return self._size

    def __getitem__(self, index: int):
        if index < 0 or index >= self._size:
            raise IndexError(f"index {index} out of range")
        return self._data[index]

    def _resize(self, new_capacity: int) -> None:
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity

    def append(self, value) -> None:
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = value
        self._size += 1

    def pop(self):
        if self._size == 0:
            raise IndexError("pop from empty DynamicArray")
        self._size -= 1
        val = self._data[self._size]
        self._data[self._size] = None
        if self._capacity > self.MIN_CAPACITY and self._size <= self._capacity // 4:
            self._resize(self._capacity // 2)
        return val


if __name__ == "__main__":
    da = DynamicArray()
    assert da.capacity == 4
    for i in range(5):
        da.append(i)
    assert len(da) == 5 and da.capacity == 8
    assert da.pop() == 4
    assert da.capacity == 8
    print("示例断言通过！")
