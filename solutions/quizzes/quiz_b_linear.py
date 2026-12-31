"""参考解：模块 B 综合 Quiz（dict + 双哨兵双向链表 O(1) LRU）

哈希表负责 O(1) 按键定位，双哨兵双向链表负责 O(1) 节点摘除、移头与淘汰尾部。
get / put 时间复杂度均为严格 O(1)；空间复杂度为 O(capacity)。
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
        prev_n = node.prev
        next_n = node.next
        assert prev_n is not None and next_n is not None
        prev_n.next = next_n
        next_n.prev = prev_n

    def _push_front(self, node: _Node) -> None:
        first = self._head.next
        assert first is not None
        node.prev = self._head
        node.next = first
        self._head.next = node
        first.prev = node

    def get(self, key: int) -> int:
        node = self._map.get(key)
        if node is None:
            return -1
        self._remove(node)
        self._push_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        node = self._map.get(key)
        if node is not None:
            node.val = value
            self._remove(node)
            self._push_front(node)
            return
        if len(self._map) == self.capacity:
            lru = self._tail.prev
            assert lru is not None and lru is not self._head
            self._remove(lru)
            del self._map[lru.key]
        new_node = _Node(key, value)
        self._map[key] = new_node
        self._push_front(new_node)


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)
    assert cache.get(1) == 10
    cache.put(3, 30)
    assert cache.get(2) == -1
    assert cache.get(3) == 30
    print("示例断言通过。")
