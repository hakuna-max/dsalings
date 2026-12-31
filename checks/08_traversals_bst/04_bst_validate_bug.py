"""Layer 2 check for l08_04_bst_validate_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    cls = mod.TreeNode
    fn = mod.is_valid_bst

    assert fn(None) is True
    assert fn(cls(5)) is True
    assert fn(cls(10, cls(5), cls(15, cls(12), cls(20)))) is True

    # Classic grandparent violations
    bad_right = cls(10, cls(5), cls(15, cls(6), cls(20)))
    if fn(bad_right) is not False:
        raise CheckFailure("右子树含节点 6 < 根 10，必须判定为 False")

    bad_left = cls(10, cls(5, cls(1), cls(12)), cls(15))
    if fn(bad_left) is not False:
        raise CheckFailure("左子树含节点 12 > 根 10，必须判定为 False")

    # Duplicate values violate strict BST invariant
    assert fn(cls(10, cls(10), None)) is False
    assert fn(cls(10, None, cls(10))) is False
    assert fn(cls(10, cls(5), cls(15, cls(10), cls(20)))) is False
