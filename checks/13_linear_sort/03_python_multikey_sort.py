"""Layer 2 check for l13_03_python_multikey_sort."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    rows = [
        {"region": "North", "revenue": 200, "sku": "S2", "id": 1},
        {"region": "East", "revenue": 200, "sku": "S1", "id": 2},
        {"region": "North", "revenue": 200, "sku": "S1", "id": 3},
        {"region": "East", "revenue": 500, "sku": "S9", "id": 4},
        {"region": "North", "revenue": 100, "sku": "S0", "id": 5},
        {"region": "East", "revenue": 200, "sku": "S1", "id": 6},  # tie with id=2
    ]
    backup = [dict(r) for r in rows]

    got_sales = mod.sort_sales_report(rows)
    if rows != backup:
        raise CheckFailure("sort_sales_report 不得原地修改传入的原列表 rows")
    if [r["id"] for r in got_sales] != [4, 2, 6, 3, 1, 5]:
        raise CheckFailure(
            f"sort_sales_report 排序顺序错误：{[r['id'] for r in got_sales]}",
            "期望按 (region 升序, revenue 降序, sku 升序) 且等值保持原序：[4, 2, 6, 3, 1, 5]。",
        )

    # Descending string key + ascending numeric key + stability check
    got_specs = mod.sort_by_specs(rows, [("region", True), ("revenue", False), ("sku", True)])
    if rows != backup:
        raise CheckFailure("sort_by_specs 不得原地修改传入的原列表 rows")
    if [r["id"] for r in got_specs] != [5, 1, 3, 2, 6, 4]:
        raise CheckFailure(
            f"sort_by_specs 排序顺序错误：{[r['id'] for r in got_specs]}",
            "请逆序遍历 specs，逐趟执行 result.sort(key=..., reverse=descending)。",
        )

    # Empty specs preserves original order
    got_empty = mod.sort_by_specs(rows, [])
    assert [r["id"] for r in got_empty] == [1, 2, 3, 4, 5, 6]
    assert got_empty is not rows
