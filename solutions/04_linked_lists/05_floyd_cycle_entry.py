"""参考解：L04 · Floyd 快慢指针判环与入环点定位

数论同余证明：设起点到入环点距离为 a，入环点到相遇点为 b，环长为 c，
则 2(a + b) ≡ a + b (mod c) => a ≡ c - b (mod c)。
相遇后从 head 与相遇点同步以步长 1 前进，必在入环点首次重合。
时间复杂度：O(n)；额外空间复杂度：O(1)。
"""

from __future__ import annotations


class ListNode:
    def __init__(self, val: int, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def detect_cycle_entry(head: ListNode | None) -> ListNode | None:
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            ptr = head
            while ptr is not slow:
                ptr = ptr.next
                slow = slow.next
            return ptr
    return None


if __name__ == "__main__":
    n1, n2, n3, n4 = ListNode(1), ListNode(2), ListNode(3), ListNode(4)
    n1.next, n2.next, n3.next, n4.next = n2, n3, n4, n2
    assert detect_cycle_entry(n1) is n2
    n4.next = None
    assert detect_cycle_entry(n1) is None
    print("示例断言通过。")
