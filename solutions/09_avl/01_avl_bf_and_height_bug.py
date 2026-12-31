"""参考解：L09 · AVL 平衡因子与单旋转（LL 右旋 / RR 左旋）

课程口径：BF(v) = h(L) - h(R)；空树高度 -1，叶高度 0。
单旋转先更新降级原根 z，再更新新根 y。
时间复杂度：O(1)；空间复杂度：O(1)。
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
    return node_height(node.left) - node_height(node.right)


def rotate_right(z: AVLNode) -> AVLNode:
    y = z.left
    assert y is not None
    t2 = y.right
    y.right = z
    z.left = t2
    update_height(z)
    update_height(y)
    return y


def rotate_left(z: AVLNode) -> AVLNode:
    y = z.right
    assert y is not None
    t2 = y.left
    y.left = z
    z.right = t2
    update_height(z)
    update_height(y)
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
