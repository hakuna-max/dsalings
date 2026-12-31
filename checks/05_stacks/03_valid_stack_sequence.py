"""Layer 2 check for l05_03_valid_stack_sequence."""

from __future__ import annotations

import itertools

from checks._lib.diagnostics import CheckFailure


def _catalan_valid_n3() -> dict[tuple[int, ...], bool]:
    # For pushed=[1,2,3], only [3,1,2] is invalid (forbidden 3-1-2 pattern)
    return {p: (p != (3, 1, 2)) for p in itertools.permutations([1, 2, 3])}


def verify(mod, _target_path) -> None:
    fn = mod.validate_stack_sequences
    assert fn([], []) is True
    assert fn([1], [1]) is True
    assert fn([1], [2]) is False
    assert fn([1, 2], [1]) is False

    for perm, exp in _catalan_valid_n3().items():
        got = fn([1, 2, 3], list(perm))
        if got is not exp:
            raise CheckFailure(
                f"pushed=[1,2,3], popped={list(perm)} 返回 {got!r}，期望 {exp!r}",
                "提示：n=3 的 6 个排列中有 C_3 = 5 个合法，唯一非法的是 [3, 1, 2]。",
            )

    # n=4: count valid permutations must equal Catalan number C_4 = 14
    valid_count = sum(
        1 for perm in itertools.permutations([1, 2, 3, 4]) if fn([1, 2, 3, 4], list(perm))
    )
    if valid_count != 14:
        raise CheckFailure(f"n=4 时判定合法的出栈排列数为 {valid_count}，期望卡特兰数 C_4 = 14")

    # Large scale O(n) check
    n = 2000
    pushed = list(range(n))
    assert fn(pushed, list(reversed(pushed))) is True
    # Build explicit 3-1-2 violation at the start: [n-1, 0, 1, ..., n-2]
    bad_seq = [n - 1] + list(range(n - 1))
    assert fn(pushed, bad_seq) is False
