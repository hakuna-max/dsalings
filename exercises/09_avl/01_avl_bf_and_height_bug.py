"""[改错] L09 · 修复 AVL 平衡因子符号与单旋高度更新顺序

讲次：L09 · 教材：5.5.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/c20-avl-single-rotations-ll-rr

课程统一口径：
- 空树高度为 -1；叶节点高度为 0。
- 平衡因子 BF(v) = height(v.left) - height(v.right) ∈ {-1, 0, +1}。
- 单旋转后必须先更新降级后的原根节点高度，再更新新根节点高度。
"""

from __future__ import annotations


class AVLNode:
    def __init__(
        self,
        val: int,
        left: AVLNode | None = None,
        right: AVLNode | None = None,
        height: int = 0,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right
        self.height = height


def node_height(node: AVLNode | None) -> int:
    return -1 if node is None else node.height


def update_height(node: AVLNode) -> None:
    node.height = 1 + max(node_height(node.left), node_height(node.right))


def balance_factor(node: AVLNode | None) -> int:
    if node is None:
        return 0
    # TODO: 课程口径为 height(left) - height(right)，此处符号写反。
    return node_height(node.right) - node_height(node.left)


def rotate_right(z: AVLNode) -> AVLNode:
    y = z.left
    assert y is not None
    t2 = y.right
    y.right = z
    z.left = t2
    # TODO: 必须先更新低层的 z，再更新高层的 y。
    update_height(y)
    update_height(z)
    return y


def rotate_left(z: AVLNode) -> AVLNode:
    y = z.right
    assert y is not None
    t2 = y.left
    y.left = z
    z.right = t2
    # TODO: 必须先更新低层的 z，再更新高层的 y。
    update_height(y)
    update_height(z)
    return y


if __name__ == "__main__":
    n1 = AVLNode(1, height=0)
    n2 = AVLNode(2, left=n1, height=1)
    n3 = AVLNode(3, left=n2, height=2)
    assert balance_factor(n3) == 2
    root = rotate_right(n3)
    assert root.val == 2 and root.height == 1
    assert root.left is not None and root.left.height == 0
    assert root.right is not None and root.right.height == 0
    print("示例断言通过。")
