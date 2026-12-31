"""Layer 2 check for l08_01_iterative_inorder."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    cls = mod.TreeNode
    fn = mod.inorder_iterative

    assert fn(None) == []
    assert fn(cls(7)) == [7]
    balanced = cls(4, cls(2, cls(1), cls(3)), cls(6, cls(5), cls(7)))
    assert fn(balanced) == [1, 2, 3, 4, 5, 6, 7]

    # Deep left-skewed tree of 1500 nodes (> Python default recursion limit 1000)
    n = 1500
    root = cls(0)
    for i in range(1, n):
        root = cls(i, left=root)
    got = fn(root)
    exp = list(range(n))
    if got != exp:
        raise CheckFailure(
            "1500 层左偏斜树中序遍历结果不正确",
            "请确认沿左链压栈后弹出访问，再切换到 curr.right。",
        )
