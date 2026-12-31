"""参考解：L08 · BST 区间查询与子树剪枝

利用局部变量 v = node.val 避免重复访问；v <= low 时剪掉左子树，v >= high 时剪掉右子树。
时间复杂度：O(h + k)（k 为输出元素数）；空间复杂度：O(h + k)。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def range_query(root: TreeNode | None, low: int, high: int) -> list[int]:
    out: list[int] = []
    if low > high:
        return out

    def _dfs(node: TreeNode | None) -> None:
        if node is None:
            return
        v = node.val
        if v > low:
            _dfs(node.left)
        if low <= v <= high:
            out.append(v)
        if v < high:
            _dfs(node.right)

    _dfs(root)
    return out


if __name__ == "__main__":
    root = TreeNode(10, TreeNode(5, TreeNode(2), TreeNode(7)), TreeNode(15, TreeNode(12), TreeNode(20)))
    assert range_query(root, 6, 15) == [7, 10, 12, 15]
    assert range_query(root, 100, 200) == []
    print("示例断言通过！")
