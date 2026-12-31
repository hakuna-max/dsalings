"""Layer 2 check for l03_01_shift_direction_bug."""

from __future__ import annotations

from checks._lib.counters import TrackedArray
from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.insert_at

    # Middle insert on TrackedArray (enforces pure indexing & fixed capacity)
    ta = TrackedArray([10, 20, 30, 40, None, None])
    new_size = fn(ta, 4, 1, 99)
    if new_size != 5 or ta.snapshot()[:5] != [10, 99, 20, 30, 40]:
        raise CheckFailure(
            f"中部插入后数组前 5 项为 {ta.snapshot()[:5]}，期望 [10, 99, 20, 30, 40]",
            "从左向右移位会覆盖未搬移元素，请改为从右向左搬移。",
        )

    # Head insert
    ta2 = TrackedArray([1, 2, 3, None])
    assert fn(ta2, 3, 0, 0) == 4
    assert ta2.snapshot() == [0, 1, 2, 3]

    # Tail insert should perform exactly 1 write (no shifting)
    ta3 = TrackedArray([1, 2, 3, None])
    ta3.reset_stats()
    assert fn(ta3, 3, 3, 4) == 4
    assert ta3.snapshot() == [1, 2, 3, 4]
    if ta3.writes != 1:
        raise CheckFailure(f"尾部插入应当只写入 1 次，实际写入 {ta3.writes} 次")

    # Empty insert
    ta4 = TrackedArray([None, None])
    assert fn(ta4, 0, 0, 7) == 1
    assert ta4.snapshot()[0] == 7

    # Bounds check
    for bad_idx in (-1, 2):
        try:
            fn(TrackedArray([1, None]), 1, bad_idx, 9)
            raise CheckFailure(f"非法下标 {bad_idx} 应当抛出 IndexError")
        except IndexError:
            pass
