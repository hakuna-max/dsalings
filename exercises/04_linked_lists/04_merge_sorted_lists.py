"""[填空] L04 · 补全双指针原地合并两条有序链表

讲次：L04 · 教材：3.4.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/b12-merge-two-sorted-lists

要求：
- merge_two_lists(l1, l2)：将两条升序单链表原地合并为一条升序单链表，返回新头节点。
- 必须复用原有数据节点（只允许创建一个临时哨兵节点 dummy），时间 O(m + n)、额外空间 O(1)。
- 禁止调用 sorted() 或 .sort()。
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def merge_two_lists(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    # TODO: 使用临时哨兵 dummy 与尾指针 tail 原地拼接两条有序链表
    raise NotImplementedError("请补全 merge_two_lists")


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
    print("示例断言通过。")
