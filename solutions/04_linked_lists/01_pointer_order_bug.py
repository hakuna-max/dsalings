"""参考解：L04 · 单链表「先连后断」插入

先让 new_node.next 接住原后继 node.next，再令 node.next 指向 new_node。
时间复杂度：O(1)；空间复杂度：O(1)。
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def insert_after(node: ListNode | None, new_node: ListNode | None) -> None:
    if node is None or new_node is None:
        raise ValueError("node 和 new_node 均不能为 None")
    new_node.next = node.next
    node.next = new_node


def _to_list(head: ListNode | None, limit: int = 32) -> list[int]:
    out, seen, curr = [], set(), head
    while curr is not None:
        assert id(curr) not in seen, "检测到链表出现环路。"
        assert len(out) < limit, "链表过长，疑似存在死循环。"
        seen.add(id(curr))
        out.append(curr.val)
        curr = curr.next
    return out


if __name__ == "__main__":
    n1 = ListNode(1, ListNode(3))
    insert_after(n1, ListNode(2))
    assert _to_list(n1) == [1, 2, 3]
    print("示例断言通过。")
