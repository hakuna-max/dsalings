"""Layer 2 check for l07_01_tree_height_convention."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    cls = mod.TreeNode
    h = mod.tree_height
    d = mod.node_depth

    if h(None) != -1:
        raise CheckFailure("空树高度必须为 -1")
    root = cls(1, cls(2, cls(4), cls(5, cls(6))), cls(3))
    if h(root) != 3:
        raise CheckFailure(f"tree_height 返回 {h(root)}，期望 3（计边数）")
    if h(root.right) != 0:
        raise CheckFailure("叶节点高度必须为 0")

    expected_depths = {1: 0, 2: 1, 3: 1, 4: 2, 5: 2, 6: 3, 99: -1}
    for val, exp in expected_depths.items():
        got = d(root, val)
        if got != exp:
            raise CheckFailure(
                f"node_depth(root, {val}) 返回 {got}，期望 {exp}",
                "课程口径：根节点深度为 0，未找到返回 -1。",
            )
