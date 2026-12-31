"""参考解：L08 · 显式栈非递归中序遍历

时间复杂度：O(n)；空间复杂度：O(h)（使用堆上显式栈，避开系统递归栈上限）。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def inorder_iterative(root: TreeNode | None) -> list[int]:
    out: list[int] = []
    stack: list[TreeNode] = []
    curr = root
    while curr is not None or stack:
        while curr is not None:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        out.append(curr.val)
        curr = curr.right
    return out


if __name__ == "__main__":
    root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(5))
    assert inorder_iterative(root) == [1, 2, 3, 4, 5]
    assert inorder_iterative(None) == []
    print("示例断言通过！")
