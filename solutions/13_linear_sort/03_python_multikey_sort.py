"""参考解：L13 · Timsort 稳定性与多列混合升降序报表

利用 Python list.sort()（Timsort）的稳定性，按“最次要键 → 最主要键”逆序多趟排序，
无需对字符串字段取负即可优雅支持任意混合升降序。
时间复杂度：O(k * n log n)（k 为排序列数）；空间复杂度：O(n)。
"""


def sort_sales_report(rows: list[dict]) -> list[dict]:
    result = list(rows)
    result.sort(key=lambda r: (r["region"], -r["revenue"], r["sku"]))
    return result


def sort_by_specs(rows: list[dict], specs: list[tuple[str, bool]]) -> list[dict]:
    result = list(rows)
    for field, descending in reversed(specs):
        result.sort(key=lambda r: r[field], reverse=descending)
    return result


if __name__ == "__main__":
    data = [
        {"region": "East", "revenue": 120, "sku": "B"},
        {"region": "East", "revenue": 120, "sku": "A"},
        {"region": "East", "revenue": 300, "sku": "C"},
        {"region": "Asia", "revenue": 50, "sku": "Z"},
    ]
    out = sort_sales_report(data)
    assert [r["sku"] for r in out] == ["Z", "C", "A", "B"]
    out2 = sort_by_specs(data, [("region", True), ("sku", False)])
    assert [r["sku"] for r in out2] == ["A", "B", "C", "Z"]
    print("示例断言通过。")
