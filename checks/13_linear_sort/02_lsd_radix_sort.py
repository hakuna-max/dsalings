"""Layer 2 check for l13_02_lsd_radix_sort."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.radix_sort_lsd
    assert fn([]) == []
    assert fn([0]) == [0]
    assert fn([0, 0, 0]) == [0, 0, 0]

    try:
        fn([3, -1, 5])
        raise CheckFailure("包含负数时应抛出 ValueError")
    except ValueError:
        pass

    sample = [170, 45, 75, 90, 0, 802, 24, 2, 66, 100000, 99999, 10]
    backup = list(sample)
    got = fn(sample)
    if sample != backup:
        raise CheckFailure("radix_sort_lsd 不得修改传入原列表")
    if got != sorted(backup):
        raise CheckFailure(f"排序结果错误：{got}，期望 {sorted(backup)}")

    big = [(i * 7919 + 1234) % 100000 for i in range(3000)]
    if fn(big) != sorted(big):
        raise CheckFailure("3000 元素 LSD 基数排序结果错误")
