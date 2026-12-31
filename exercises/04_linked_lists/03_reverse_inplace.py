"""[改错] L04 · 修复单链表三指针原地反转

讲次：L04 · 教材：3.4.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/b11-linked-list-inplace-reverse

要求：
- reverse_list(head)：在 O(n) 时间、O(1) 额外空间内原地反转单链表，返回新头节点。
- 严禁创建新的 ListNode 对象（校验器会检查输出链表节点 id 集合与原链表完全一致）。
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def reverse_list(head: ListNode | None) -> ListNode | None:
    prev: ListNode | None = None
    curr = head
    while curr is not None:
        # TODO: 改写 curr.next 前未保存后继节点，且指针推进存在错误。
        curr.next = prev
        nxt = curr.next
        prev = curr
        curr = nxt
    return prev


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
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
    assert _to_list(reverse_list(head)) == [4, 3, 2, 1]
    assert reverse_list(None) is None
    print("示例断言通过。")
