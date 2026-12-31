"""参考解：L04 · 双指针原地合并两条有序链表

时间复杂度：O(m + n)；额外空间复杂度：O(1)（仅 1 个临时哨兵节点）。
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def merge_two_lists(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    dummy = ListNode(0)
    tail = dummy
    while l1 is not None and l2 is not None:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 if l1 is not None else l2
    return dummy.next


def _to_list(head: ListNode | None) -> list[int]:
    out, curr = [], head
    while curr is not None:
        out.append(curr.val)
        curr = curr.next
    return out


if __name__ == "__main__":
    a = ListNode(1, ListNode(3, ListNode(5)))
    b = ListNode(2, ListNode(3, ListNode(6)))
    assert _to_list(merge_two_lists(a, b)) == [1, 2, 3, 3, 5, 6]
    print("示例断言通过！")
