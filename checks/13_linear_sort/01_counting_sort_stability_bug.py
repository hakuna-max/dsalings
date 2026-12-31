"""Layer 2 check for l13_01_counting_sort_stability_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.counting_sort_records
    assert fn([], 10) == []

    # Invalid key guard
    try:
        fn([(5, "bad")], 3)
        raise CheckFailure("键值超过 max_key 应抛出 ValueError")
    except ValueError:
        pass

    # Stability test on 5000 records with keys in [0, 100]
    recs = [((i * 29 + 3) % 101, f"id_{i:04d}") for i in range(5000)]
    backup = list(recs)
    got = fn(recs, 100)
    if recs != backup:
        raise CheckFailure("counting_sort_records 不得修改传入原列表")
    exp = sorted(backup, key=lambda r: r[0])
    if got != exp:
        raise CheckFailure(
            "稳定计数排序输出顺序或稳定性不匹配",
            "回填输出数组时必须倒序遍历原数组（for rec in reversed(records):）。",
        )
