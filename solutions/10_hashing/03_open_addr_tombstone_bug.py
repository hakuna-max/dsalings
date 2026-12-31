"""参考解：L10 · 开放寻址线性探测与墓碑（Tombstone）懒删除

删除槽位写入 _TOMBSTONE 哨兵，保持探测链不断裂；
put 记录首个墓碑但继续扫描至 None 防止重复键；_rehash 清理全部墓碑。
"""

from __future__ import annotations

from typing import Any

_TOMBSTONE = object()


class OpenAddressingTable:
    MAX_LOAD = 0.7

    def __init__(self, initial_capacity: int = 8) -> None:
        self._capacity = max(4, initial_capacity)
        self._keys: list[Any] = [None] * self._capacity
        self._vals: list[Any] = [None] * self._capacity
        self._size = 0
        self._used = 0

    @property
    def capacity(self) -> int:
        return self._capacity

    def __len__(self) -> int:
        return self._size

    def _rehash(self, new_capacity: int) -> None:
        old_keys, old_vals = self._keys, self._vals
        self._capacity = new_capacity
        self._keys = [None] * new_capacity
        self._vals = [None] * new_capacity
        self._size = 0
        self._used = 0
        for k, v in zip(old_keys, old_vals):
            if k is not None and k is not _TOMBSTONE:
                self.put(k, v)

    def put(self, key: Any, value: Any) -> None:
        if (self._used + 1) / self._capacity > self.MAX_LOAD:
            self._rehash(self._capacity * 2)
        start = hash(key) % self._capacity
        first_tombstone = -1
        for step in range(self._capacity):
            idx = (start + step) % self._capacity
            slot = self._keys[idx]
            if slot is None:
                target = first_tombstone if first_tombstone != -1 else idx
                if target == idx:
                    self._used += 1
                self._keys[target] = key
                self._vals[target] = value
                self._size += 1
                return
            if slot is _TOMBSTONE:
                if first_tombstone == -1:
                    first_tombstone = idx
            elif slot == key:
                self._vals[idx] = value
                return

    def get(self, key: Any, default: Any = None) -> Any:
        start = hash(key) % self._capacity
        for step in range(self._capacity):
            idx = (start + step) % self._capacity
            slot = self._keys[idx]
            if slot is None:
                return default
            if slot is not _TOMBSTONE and slot == key:
                return self._vals[idx]
        return default

    def delete(self, key: Any) -> bool:
        start = hash(key) % self._capacity
        for step in range(self._capacity):
            idx = (start + step) % self._capacity
            slot = self._keys[idx]
            if slot is None:
                return False
            if slot is not _TOMBSTONE and slot == key:
                self._keys[idx] = _TOMBSTONE
                self._vals[idx] = None
                self._size -= 1
                return True
        return False


if __name__ == "__main__":
    t = OpenAddressingTable(8)
    t.put(1, "a")
    t.put(9, "b")
    t.put(17, "c")
    assert t.delete(9) is True
    assert t.get(17) == "c"
    print("示例断言通过！")
