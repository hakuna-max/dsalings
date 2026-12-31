"""Layer 2 check for l01_05_tail_to_iter."""

from __future__ import annotations

import math

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fac = mod.factorial_iter
    fp = mod.fast_pow_iter

    # Must handle n = 2000 (> default recursion limit 1000)
    if fac(0) != 1 or fac(1) != 1 or fac(10) != 3628800:
        raise CheckFailure("factorial_iter 小规模用例结果错误")
    got_2000 = fac(2000)
    if got_2000 != math.factorial(2000):
        raise CheckFailure("factorial_iter(2000) 结果不正确")

    try:
        fac(-1)
        raise CheckFailure("factorial_iter(-1) 应抛出 ValueError")
    except ValueError:
        pass

    assert fp(2, 0) == 1
    assert fp(0, 0) == 1
    assert fp(1, 10**12) == 1
    assert fp(-1, 10**12 + 1) == -1
    assert fp(2, 30) == 1 << 30
    assert fp(3, 13) == 3**13

    try:
        fp(2, -3)
        raise CheckFailure("fast_pow_iter(2, -3) 应抛出 ValueError")
    except ValueError:
        pass
