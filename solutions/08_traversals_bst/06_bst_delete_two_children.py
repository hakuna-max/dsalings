"""参考解：L08 · BST 删除三种情形（含双子节点后继替换）

双子节点情形：将右子树最小节点（中序后继）的值覆盖到当前节点，
并递归删除右子树中的该后继节点，维持严格 BST 不变量。
时间复杂度：O(h)；空间复杂度：O(h)。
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
        root.right = bst_delete(root.right, succ.val)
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
