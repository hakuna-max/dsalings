"""参考解：L07 · 左孩子右兄弟（LCRS）多叉树节点数与高度

关键区分：沿 first_child 向下深度 +1，沿 next_sibling 横向深度不变。
时间复杂度：O(n)；空间复杂度：O(n)。
"""

from __future__ import annotations


class LCRSNode:
    def __init__(
        self,
        val: int,
        first_child: LCRSNode | None = None,
        next_sibling: LCRSNode | None = None,
    ) -> None:
        self.val = val
        self.first_child = first_child
        self.next_sibling = next_sibling


def lcrs_size(root: LCRSNode | None) -> int:
    if root is None:
        return 0
    total = 1
    child = root.first_child
    while child is not None:
        total += lcrs_size(child)
        child = child.next_sibling
    return total


def lcrs_height(root: LCRSNode | None) -> int:
    if root is None:
        return -1
    max_child_h = -1
    child = root.first_child
    while child is not None:
        ch = lcrs_height(child)
        if ch > max_child_h:
            max_child_h = ch
        child = child.next_sibling
    return 1 + max_child_h


if __name__ == "__main__":
    n5 = LCRSNode(5)
    n4 = LCRSNode(4)
    n3 = LCRSNode(3, first_child=n5, next_sibling=n4)
    n2 = LCRSNode(2, next_sibling=n3)
    n1 = LCRSNode(1, first_child=n2)
    assert lcrs_size(n1) == 5
    assert lcrs_height(n1) == 2
    assert lcrs_height(None) == -1
    print("示例断言通过！")
