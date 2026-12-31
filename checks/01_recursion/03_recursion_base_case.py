"""Layer 2 check for l01_03_recursion_base_case."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    pow_fn = mod.power_recursive
    sum_fn = mod.sum_digits

    assert pow_fn(0, 0) == 1
    assert pow_fn(5, 0) == 1
    assert pow_fn(-2, 3) == -8
    assert pow_fn(-2, 4) == 16
    assert pow_fn(2, 10) == 1024

    try:
        pow_fn(2, -1)
        raise CheckFailure("power_recursive(2, -1) 应抛出 ValueError")
    except ValueError:
        pass

    assert sum_fn(0) == 0
    assert sum_fn(7) == 7
    assert sum_fn(99999) == 45
    assert sum_fn(1000001) == 2

    try:
        sum_fn(-12)
        raise CheckFailure("sum_digits(-12) 应抛出 ValueError")
    except ValueError:
        pass
