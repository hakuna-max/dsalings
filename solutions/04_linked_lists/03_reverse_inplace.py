"""参考解：L04 · 单链表三指针原地反转

循环不变式：每轮迭代前，prev 指向已反转前缀的头节点，curr 指向未反转后缀的头节点。
时间复杂度：O(n)；额外空间复杂度：O(1)。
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
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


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
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
    assert _to_list(reverse_list(head)) == [4, 3, 2, 1]
    assert reverse_list(None) is None
    print("示例断言通过！")
