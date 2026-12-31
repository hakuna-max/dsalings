"""[综合 Quiz] 模块 B · 自主实现 O(1) LRU 缓存

讲次：L06（模块 B 收官）· 教材：3.5–4.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/b13-doubly-linked-list-and-sentinels

要求：
- 使用 dict + 双哨兵双向链表自主实现 LRUCache(capacity)，所有操作严格 O(1)：
  - get(key)：命中则标记为最近使用并返回 value；未命中返回 -1。
  - put(key, value)：若 key 已存在则更新值并移至最近使用端；
    若不存在则插入最近使用端，超出 capacity 时淘汰最久未使用键（同时从 dict 删除）。
- 禁止导入 collections.OrderedDict / collections.deque，禁止调用 .pop(0)。
- 请保留 _head、_tail、_map 属性便于校验器审计双向链表完整性。
"""

from __future__ import annotations


class _Node:
    def __init__(self, key: int = 0, val: int = 0) -> None:
        self.key = key
        self.val = val
        self.prev: _Node | None = None
        self.next: _Node | None = None


class LRUCache:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity 必须为正整数")
        self.capacity = capacity
        self._map: dict[int, _Node] = {}
        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head

    def _remove(self, node: _Node) -> None:
        # TODO: 从双向链表中摘除 node
        raise NotImplementedError("请补全 _remove")

    def _push_front(self, node: _Node) -> None:
        # TODO: 将 node 插入到 _head 之后（最近使用端）
        raise NotImplementedError("请补全 _push_front")

    def get(self, key: int) -> int:
        # TODO: 命中则移到队首并返回 val，否则返回 -1
        raise NotImplementedError("请补全 get")

    def put(self, key: int, value: int) -> None:
        # TODO: 更新或插入；满容量时淘汰 _tail.prev（最久未使用端）
        raise NotImplementedError("请补全 put")


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)
    assert cache.get(1) == 10
    cache.put(3, 30)  # 淘汰 key=2
    assert cache.get(2) == -1
    assert cache.get(3) == 30
    print("示例断言通过。")
