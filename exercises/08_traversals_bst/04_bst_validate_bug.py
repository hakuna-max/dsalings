"""[改错] L08 · 修复 BST 校验只检查直接父子的误区

讲次：L08 · 教材：5.4.1
讲义：https://learn.hakuna.work/courses/dsa/nodes/c13-bst-invariant-and-inorder-monotonicity

要求：
- is_valid_bst(root)：严格判定二叉树是否满足 BST 有序不变量：
  任意节点左子树所有键 < node.val < 右子树所有键（不允许重复键）。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root: TreeNode | None) -> bool:
    if root is None:
        return True
    # TODO: 仅比较直接父子会放过“右子树中出现 <= 祖父节点”的反例！
    if root.left is not None and root.left.val >= root.val:
        return False
    if root.right is not None and root.right.val <= root.val:
        return False
    return is_valid_bst(root.left) and is_valid_bst(root.right)


if __name__ == "__main__":
    bad = TreeNode(10, TreeNode(5), TreeNode(15, TreeNode(6), TreeNode(20)))
    assert is_valid_bst(bad) is False
    good = TreeNode(10, TreeNode(5), TreeNode(15, TreeNode(12), TreeNode(20)))
    assert is_valid_bst(good) is True
    print("示例断言通过！")
