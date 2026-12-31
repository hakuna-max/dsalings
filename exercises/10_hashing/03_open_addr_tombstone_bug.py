"""[改错] L10 · 修复开放寻址删除直接置 None 截断探测链

讲次：L10 · 教材：6.4.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/d08-open-addressing-lazy-deletion

要求：
- OpenAddressingTable：线性探测开放寻址哈希表（put / get / delete / __len__ / capacity）。
- 使用独立墓碑哨兵 _TOMBSTONE 实现懒删除，保证：
  1. 删除链中前驱键不会截断后续碰撞键的查找；
  2. put 插入新键时可复用首个墓碑槽位，但不可在探测链后方已存在同键时产生重复键；
  3. 扩容重哈希时清理全部墓碑。
- 禁止调用 dict()。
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
        self._used = 0  # 含有效键 + 墓碑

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
                # TODO: 直接置 None 会截断后续碰撞键的探测链！请改用墓碑标记。
                self._keys[idx] = None
                self._vals[idx] = None
                self._size -= 1
                self._used -= 1
                return True
        return False


if __name__ == "__main__":
    t = OpenAddressingTable(8)
    # 1, 9, 17 模 8 全为 1，构成连续碰撞探测链
    t.put(1, "a")
    t.put(9, "b")
    t.put(17, "c")
    assert t.delete(9) is True
    assert t.get(17) == "c"
    print("示例断言通过！")
