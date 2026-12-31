"""Layer 2 check for l08_02_level_order_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    cls = mod.TreeNode
    fn = mod.level_order

    assert fn(None) == []
    assert fn(cls(42)) == [[42]]

    tree = cls(
        1,
        cls(2, cls(4), cls(5, cls(7))),
        cls(3, None, cls(6, None, cls(8))),
    )
    exp = [[1], [2, 3], [4, 5, 6], [7, 8]]
    got = fn(tree)
    if got != exp:
        raise CheckFailure(
            f"level_order 返回 {got}，期望 {exp}",
            "请在每层循环前先记录 level_size = len(q)，只弹出本层节点。",
        )
