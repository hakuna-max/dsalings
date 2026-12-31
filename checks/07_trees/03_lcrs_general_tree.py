"""Layer 2 check for l07_03_lcrs_general_tree."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    cls = mod.LCRSNode
    sz = mod.lcrs_size
    ht = mod.lcrs_height

    assert sz(None) == 0 and ht(None) == -1
    single = cls(1)
    assert sz(single) == 1 and ht(single) == 0

    # Flat tree: root with 5 siblings -> size 6, height 1 (NOT 5!)
    sibs = [cls(i) for i in range(2, 7)]
    for i in range(len(sibs) - 1):
        sibs[i].next_sibling = sibs[i + 1]
    root = cls(1, first_child=sibs[0])
    if ht(root) != 1:
        raise CheckFailure(
            f"根带 5 个同层孩子时 lcrs_height 返回 {ht(root)}，期望 1",
            "沿 next_sibling 横向遍历兄弟节点时深度不能 +1。",
        )
    if sz(root) != 6:
        raise CheckFailure(f"lcrs_size(root) 返回 {sz(root)}，期望 6")

    # Calling on a sibling must NOT include its right siblings
    if sz(sibs[0]) != 1:
        raise CheckFailure(
            f"对无孩子的节点 sibs[0] 调用 lcrs_size 返回 {sz(sibs[0])}，期望 1",
            "以某个节点为根的子树不包含它自己的 next_sibling。",
        )

    # Deeper branch under middle child
    deep = cls(99, first_child=cls(100))
    sibs[2].first_child = deep
    assert sz(root) == 8
    assert ht(root) == 3
    assert sz(sibs[2]) == 3
    assert ht(sibs[2]) == 2
