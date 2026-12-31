"""[改错] L04 · 修复哨兵节点按值全删漏删 Bug

讲次：L04 · 教材：3.4.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/b10-dummy-node-and-remove-all

要求：
- remove_all(head, target)：原地删除所有 val == target 的节点，返回新头节点。
- 使用临时哨兵节点消除头节点特判，不得新建数据节点。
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
        # TODO: 删除节点后无条件推进 curr，会导致连续命中目标值时漏删！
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
    print("示例断言通过！")
