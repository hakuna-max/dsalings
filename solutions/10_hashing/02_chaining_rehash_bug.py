"""参考解：L10 · 拉链法哈希表与动态重哈希

扩容后必须重新分配桶数组并将所有已有键值对按新容量重新计算桶索引。
均摊时间复杂度：put / get / delete 均为 O(1)；空间复杂度：O(n)。
"""

from __future__ import annotations

from typing import Any


class ChainingHashTable:
    MAX_LOAD = 0.75

    def __init__(self, initial_capacity: int = 8) -> None:
        self._capacity = max(4, initial_capacity)
        self._buckets: list[list[list[Any]]] = [[] for _ in range(self._capacity)]
        self._size = 0

    @property
    def capacity(self) -> int:
        return self._capacity

    def __len__(self) -> int:
        return self._size

    def _index(self, key: Any) -> int:
        return hash(key) % self._capacity

    def _rehash(self, new_capacity: int) -> None:
        old_buckets = self._buckets
        self._capacity = new_capacity
        self._buckets = [[] for _ in range(new_capacity)]
        for bucket in old_buckets:
            for pair in bucket:
                self._buckets[self._index(pair[0])].append(pair)

    def put(self, key: Any, value: Any) -> None:
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self._size += 1
        if self._size / self._capacity > self.MAX_LOAD:
            self._rehash(self._capacity * 2)

    def get(self, key: Any, default: Any = None) -> Any:
        bucket = self._buckets[self._index(key)]
        for k, v in bucket:
            if k == key:
                return v
        return default

    def delete(self, key: Any) -> bool:
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                return True
        return False


if __name__ == "__main__":
    ht = ChainingHashTable(8)
    for i in range(20):
        ht.put(f"k{i}", i)
    for i in range(20):
        assert ht.get(f"k{i}") == i, f"扩容后丢失键 k{i}！"
    print("示例断言通过！")
