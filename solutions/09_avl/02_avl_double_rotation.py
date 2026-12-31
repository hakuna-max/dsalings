"""参考解：L09 · AVL 四型失衡分发（LL / LR / RR / RL）

- LL（bf > 1 且 left bf >= 0）：rotate_right(node)
- LR（bf > 1 且 left bf < 0）：先 rotate_left(node.left)，再 rotate_right(node)
- RR（bf < -1 且 right bf <= 0）：rotate_left(node)
- RL（bf < -1 且 right bf > 0）：先 rotate_right(node.right)，再 rotate_left(node)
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


def rebalance(node: AVLNode) -> AVLNode:
    update_height(node)
    bf = balance_factor(node)
    if bf > 1:
        assert node.left is not None
        if balance_factor(node.left) < 0:
            node.left = rotate_left(node.left)
        return rotate_right(node)
    if bf < -1:
        assert node.right is not None
        if balance_factor(node.right) > 0:
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return node


if __name__ == "__main__":
    z = AVLNode(30, left=AVLNode(10, right=AVLNode(20, height=0), height=1), height=2)
    root = rebalance(z)
    assert root.val == 20 and root.height == 1
    assert root.left is not None and root.left.val == 10
    assert root.right is not None and root.right.val == 30
    print("示例断言通过！")
