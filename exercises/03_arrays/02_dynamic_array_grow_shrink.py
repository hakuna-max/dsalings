"""[填空] L03 · 补全动态数组倍增扩容与 1/4 迟滞缩容

讲次：L03 · 教材：3.3.5
讲义：https://learn.hakuna.work/courses/dsa/nodes/b04-dynamic-array-doubling-and-shrinking

要求：
补全 DynamicArray（初始容量为 4，最小容量为 4）：
- append(value)：当 size == capacity 时将容量倍增（capacity * 2），写入尾部。
- pop()：空数组抛 IndexError；取出尾部元素后，若 size <= capacity // 4 且 capacity > 4，
  将容量减半（capacity // 2），避免在 1/2 阈值附近频繁扩缩容抖动。
- 提供 capacity、__len__、__getitem__（支持 0 <= i < size，越界抛 IndexError）。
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
        # TODO: 分配新数组并逐个拷贝前 self._size 个元素
        raise NotImplementedError("请补全 _resize")

    def append(self, value) -> None:
        # TODO: 满容量时倍增扩容，然后追加
        raise NotImplementedError("请补全 append")

    def pop(self):
        # TODO: 判空、弹出尾部元素、满足 1/4 条件时迟滞缩容
        raise NotImplementedError("请补全 pop")


if __name__ == "__main__":
    da = DynamicArray()
    assert da.capacity == 4
    for i in range(5):
        da.append(i)
    assert len(da) == 5 and da.capacity == 8
    assert da.pop() == 4
    assert da.capacity == 8  # 仍有 4 个元素，不应缩容（防抖动）
    print("示例断言通过！")
