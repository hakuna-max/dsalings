"""参考解：L07 · 树高与节点深度（路径计边统一口径）

空树高度 -1，叶节点高度 0，根节点深度 0。
时间复杂度：O(n)；空间复杂度：O(h)。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def tree_height(root: TreeNode | None) -> int:
    if root is None:
        return -1
    return 1 + max(tree_height(root.left), tree_height(root.right))


def node_depth(root: TreeNode | None, target: int, _depth: int = 0) -> int:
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
    print("示例断言通过！")
