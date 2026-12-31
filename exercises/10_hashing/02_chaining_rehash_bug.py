"""[改错] L10 · 修复拉链法扩容只加空桶未重哈希 Bug

讲次：L10 · 教材：6.3.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/d04-load-factor-and-dynamic-rehashing

要求：
- ChainingHashTable：实现拉链法哈希表（put / get / delete / __len__ / capacity）。
- 当插入新键后负载因子 _size / capacity > 0.75 时倍增扩容并重哈希全部已有键。
- 禁止调用 dict()；请保留 self._buckets 便于校验器审计桶映射与负载因子。
"""

from __future__ import annotations

from typing import Any

_MISSING = object()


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
        # TODO: 此处仅在末尾追加了空桶，未对旧键按新容量重新哈希！
        extra = new_capacity - self._capacity
        self._buckets.extend([] for _ in range(extra))
        self._capacity = new_capacity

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
