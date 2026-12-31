"""[填空] L04 · 补全 Floyd 快慢指针定位入环起点

讲次：L04 · 教材：3.5.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/b15-floyd-cycle-detection

要求：
- detect_cycle_entry(head)：若链表有环，返回入环的第一个 ListNode 对象（按 is 身份判等）；
  若无环，返回 None。
- 必须使用 Floyd 快慢指针（O(1) 额外空间），严禁使用 set / dict 记录访问节点。
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def detect_cycle_entry(head: ListNode | None) -> ListNode | None:
    # TODO: 第一阶段判相遇；第二阶段重置 ptr = head 同步各走 1 步定位入环点
    raise NotImplementedError("请补全 detect_cycle_entry")


if __name__ == "__main__":
    n1, n2, n3, n4 = ListNode(1), ListNode(2), ListNode(3), ListNode(4)
    n1.next, n2.next, n3.next, n4.next = n2, n3, n4, n2
    assert detect_cycle_entry(n1) is n2
    n4.next = None
    assert detect_cycle_entry(n1) is None
    print("示例断言通过！")
