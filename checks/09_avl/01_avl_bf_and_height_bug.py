"""Layer 2 check for l09_01_avl_bf_and_height_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_avl_invariant


def verify(mod, _target_path) -> None:
    cls = mod.AVLNode
    bf = mod.balance_factor
    rr = mod.rotate_right
    rl = mod.rotate_left

    assert bf(None) == 0
    leaf = cls(10, height=0)
    assert bf(leaf) == 0

    # LL shape with non-empty inner subtrees
    t1 = cls(5, height=0)
    t2 = cls(15, height=0)
    t3 = cls(25, height=0)
    y = cls(10, left=t1, right=t2, height=1)
    z = cls(20, left=y, right=t3, height=2)
    # Attach extra leaf to t1 so BF(z) = +2
    t1.left = cls(2, height=0)
    t1.height = 1
    y.height = 2
    z.height = 3
    if bf(z) != 2:
        raise CheckFailure(
            f"balance_factor(z) 返回 {bf(z)}，期望 +2",
            "课程口径：BF(v) = height(left) - height(right)。",
        )
    new_root = rr(z)
    h, cnt, ino = assert_avl_invariant(new_root, "rotate_right")
    if h != 2 or cnt != 6 or ino != [2, 5, 10, 15, 20, 25]:
        raise CheckFailure(f"右旋后树状态异常：h={h}, cnt={cnt}, ino={ino}")

    # RR shape symmetric test
    a = cls(10, height=0)
    b = cls(25, height=0)
    c = cls(40, right=cls(50, height=0), height=1)
    y2 = cls(30, left=b, right=c, height=2)
    z2 = cls(20, left=a, right=y2, height=3)
    if bf(z2) != -2:
        raise CheckFailure(f"balance_factor(z2) 返回 {bf(z2)}，期望 -2")
    new_root2 = rl(z2)
    h2, cnt2, ino2 = assert_avl_invariant(new_root2, "rotate_left")
    if h2 != 2 or cnt2 != 6 or ino2 != [10, 20, 25, 30, 40, 50]:
        raise CheckFailure(f"左旋后树状态异常：h={h2}, cnt={cnt2}, ino={ino2}")
