"""参考解：L08 · 二叉树 BFS 按层分组遍历

关键技巧：每层开始时锁定 level_size = len(q)，确保内层循环只弹出当前层节点。
时间复杂度：O(n)；空间复杂度：O(w) <= O(n)（w 为最大层宽）。
"""

from __future__ import annotations

from collections import deque


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def level_order(root: TreeNode | None) -> list[list[int]]:
    if root is None:
        return []
    q: deque[TreeNode] = deque([root])
    result: list[list[int]] = []
    while q:
        level_size = len(q)
        level: list[int] = []
        for _ in range(level_size):
            node = q.popleft()
            level.append(node.val)
            if node.left is not None:
                q.append(node.left)
            if node.right is not None:
                q.append(node.right)
        result.append(level)
    return result


if __name__ == "__main__":
    root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3, None, TreeNode(5)))
    assert level_order(root) == [[1], [2, 3], [4, 5]]
    print("示例断言通过。")
