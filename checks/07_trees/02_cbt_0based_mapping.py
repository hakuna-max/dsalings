"""Layer 2 check for l07_02_cbt_0based_mapping."""

from __future__ import annotations

import math

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    assert mod.parent_index(0) is None
    for i in range(1, 50):
        exp = (i - 1) // 2
        if mod.parent_index(i) != exp:
            raise CheckFailure(f"parent_index({i}) 错误，期望 {exp}")
    try:
        mod.parent_index(-1)
        raise CheckFailure("parent_index(-1) 应抛出 ValueError")
    except ValueError:
        pass

    for n in (0, 1, 2, 3, 4, 5, 6, 7, 8, 15, 16, 17):
        exp_last = -1 if n <= 1 else n // 2 - 1
        if mod.last_non_leaf_index(n) != exp_last:
            raise CheckFailure(f"last_non_leaf_index({n}) 错误，期望 {exp_last}")
        exp_h = -1 if n == 0 else int(math.floor(math.log2(n)))
        if mod.cbt_height(n) != exp_h:
            raise CheckFailure(f"cbt_height({n}) 错误，期望 {exp_h}")
        for i in range(n):
            exp_l = 2 * i + 1 if 2 * i + 1 < n else None
            exp_r = 2 * i + 2 if 2 * i + 2 < n else None
            assert mod.left_child_index(i, n) == exp_l
            assert mod.right_child_index(i, n) == exp_r
