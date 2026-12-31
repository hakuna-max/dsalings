"""参考解：L08 · 严格 BST 全局上下界校验

递归向下传递全局开区间 (low, high)，确保每棵子树都落在祖先约束的值域内。
时间复杂度：O(n)；空间复杂度：O(h)。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root: TreeNode | None) -> bool:
    def _check(node: TreeNode | None, low: int | None, high: int | None) -> bool:
        if node is None:
            return True
        if low is not None and node.val <= low:
            return False
        if high is not None and node.val >= high:
            return False
        return _check(node.left, low, node.val) and _check(node.right, node.val, high)

    return _check(root, None, None)


if __name__ == "__main__":
    bad = TreeNode(10, TreeNode(5), TreeNode(15, TreeNode(6), TreeNode(20)))
    assert is_valid_bst(bad) is False
    good = TreeNode(10, TreeNode(5), TreeNode(15, TreeNode(12), TreeNode(20)))
    assert is_valid_bst(good) is True
    print("示例断言通过！")
