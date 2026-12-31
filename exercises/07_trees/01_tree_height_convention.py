"""[改错] L07 · 修复树高与深度递归的统一口径错误

讲次：L07 · 教材：5.1.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/c02-tree-terminology-and-height-convention

课程统一口径（路径长度计边的数量）：
- 空树高度为 -1；叶节点高度为 0。
- 根节点深度为 0；未找到目标值时 node_depth 返回 -1。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def tree_height(root: TreeNode | None) -> int:
    # TODO: 空树高度应为 -1（而非 0），否则叶节点高度会错算成 1。
    if root is None:
        return 0
    return 1 + max(tree_height(root.left), tree_height(root.right))


def node_depth(root: TreeNode | None, target: int, _depth: int = 1) -> int:
    # TODO: 根节点深度应从 0 起算（而非 1）。
    if root is None:
        return -1
    if root.val == target:
        return _depth
    left = node_depth(root.left, target, _depth + 1)
    if left != -1:
        return left
    return node_depth(root.right, target, _depth + 1)


if __name__ == "__main__":
    assert tree_height(None) == -1
    leaf = TreeNode(1)
    assert tree_height(leaf) == 0
    assert node_depth(leaf, 1) == 0
    print("示例断言通过。")
