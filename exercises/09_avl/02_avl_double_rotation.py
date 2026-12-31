"""[填空] L09 · 补全 AVL 四型失衡分发与 LR/RL 双旋转

讲次：L09 · 教材：5.5.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/c21-avl-double-rotations-lr-rl

要求：
- 已提供 node_height、update_height、balance_factor（BF = hL - hR）、rotate_right、rotate_left。
- 补全 rebalance(node)：更新 node 高度，在 |BF| == 2 时按 LL / LR / RR / RL 四类旋转恢复平衡，
  并返回新的子树根节点。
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
    # TODO: 更新高度并处理 LL / LR / RR / RL 四种失衡情形
    raise NotImplementedError("请补全 rebalance")


if __name__ == "__main__":
    # LR 失衡：30 -> left 10 -> right 20
    z = AVLNode(30, left=AVLNode(10, right=AVLNode(20, height=0), height=1), height=2)
    root = rebalance(z)
    assert root.val == 20 and root.height == 1
    assert root.left is not None and root.left.val == 10
    assert root.right is not None and root.right.val == 30
    print("示例断言通过。")
