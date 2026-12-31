"""[改错] L04 · 修复单链表插入断链与自环 Bug

讲次：L04 · 教材：3.4.2–3.4.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/b09-linked-list-insert-and-pointer-order

要求：
- insert_after(node, new_node)：将 new_node 原地插入到 node 之后。
- 若 node 或 new_node 为 None，抛出 ValueError。
- 严格遵循「先连后断」指针改写顺序，严禁新建节点。
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def insert_after(node: ListNode | None, new_node: ListNode | None) -> None:
    if node is None or new_node is None:
        raise ValueError("node 和 new_node 均不能为 None")
    # TODO: 下面两行的顺序颠倒，会导致自环并丢失原后续链表！
    node.next = new_node
    new_node.next = node.next


def _to_list(head: ListNode | None, limit: int = 32) -> list[int]:
    out, seen, curr = [], set(), head
    while curr is not None:
        assert id(curr) not in seen, "检测到链表出现环路！"
        assert len(out) < limit, "链表过长，疑似存在死循环！"
        seen.add(id(curr))
        out.append(curr.val)
        curr = curr.next
    return out


if __name__ == "__main__":
    n1 = ListNode(1, ListNode(3))
    insert_after(n1, ListNode(2))
    assert _to_list(n1) == [1, 2, 3]
    print("示例断言通过！")
