"""参考解：L04 · 临时哨兵节点按值全删

命中删除时 curr.next 已被替换为新后继，游标 curr 必须原地留步；
仅当未删除时才执行 curr = curr.next。
时间复杂度：O(n)；额外空间复杂度：O(1)。
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def remove_all(head: ListNode | None, target: int) -> ListNode | None:
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next is not None:
        if curr.next.val == target:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return dummy.next


def _to_list(head: ListNode | None) -> list[int]:
    out, curr = [], head
    while curr is not None:
        out.append(curr.val)
        curr = curr.next
    return out


if __name__ == "__main__":
    head = ListNode(7, ListNode(7, ListNode(1, ListNode(7, ListNode(7, ListNode(2))))))
    assert _to_list(remove_all(head, 7)) == [1, 2]
    print("示例断言通过。")
