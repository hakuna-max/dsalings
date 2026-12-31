"""[改错] L08 · 修复 BST 双子节点删除漏删后继节点 Bug

讲次：L08 · 教材：5.4.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/c16-bst-deletion-three-cases

要求：
- bst_delete(root, key)：在严格 BST 中删除键值为 key 的节点（若不存在则原样返回），
  保持返回后的树满足严格 BST 全局不变量（无重复键）。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def bst_delete(root: TreeNode | None, key: int) -> TreeNode | None:
    if root is None:
        return None
    if key < root.val:
        root.left = bst_delete(root.left, key)
    elif key > root.val:
        root.right = bst_delete(root.right, key)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        succ = root.right
        while succ.left is not None:
            succ = succ.left
        root.val = succ.val
        # TODO: 复制中序后继的值后，忘记从右子树中删除该后继节点！
    return root


def _inorder(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    return _inorder(root.left) + [root.val] + _inorder(root.right)


if __name__ == "__main__":
    root = TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)), TreeNode(7, TreeNode(6), TreeNode(8)))
    root = bst_delete(root, 5)
    assert _inorder(root) == [2, 3, 4, 6, 7, 8]
    print("示例断言通过！")
