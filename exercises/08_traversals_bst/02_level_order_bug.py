"""[改错] L08 · 修复层序遍历未锁定层宽导致串层

讲次：L08 · 教材：5.3.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/c11-tree-bfs-level-order-traversal

要求：
- level_order(root)：返回按层分组的二维列表，例如 [[1], [2, 3], [4, 5]]。
- 空树返回 []。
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
    # TODO: 未在每层开始时锁定 level_size = len(q)，导致所有节点混入同一层。
    level: list[int] = []
    while q:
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
