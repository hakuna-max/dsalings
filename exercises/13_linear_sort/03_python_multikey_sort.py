"""[填空] L13 · 利用 Timsort 稳定性完成多列混合升降序报表

讲次：L13 · 教材：8.5.2 & 8.5.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/e16-python-sort-key-and-multikey

要求（均不得修改传入的原列表 rows）：
1. sort_sales_report(rows)：对销售字典列表按以下优先级排序：
   region 升序 -> revenue 降序 -> sku 升序。
2. sort_by_specs(rows, specs)：通用多列混合升降序排序，specs 为
   [(field_name, descending), ...]（按优先级从高到低排列），
   须支持字符串等不可取负字段的降序排序（利用 Timsort 稳定性）。
"""


def sort_sales_report(rows: list[dict]) -> list[dict]:
    # TODO: 返回按 (region 升序, revenue 降序, sku 升序) 排序的新列表
    raise NotImplementedError("请补全 sort_sales_report")


def sort_by_specs(rows: list[dict], specs: list[tuple[str, bool]]) -> list[dict]:
    # TODO: 逆序遍历 specs，利用 Python Timsort 的稳定性多趟排序
    raise NotImplementedError("请补全 sort_by_specs")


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
    print("示例断言通过！")
