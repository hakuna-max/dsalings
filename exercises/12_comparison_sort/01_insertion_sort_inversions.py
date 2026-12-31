"""[计数实验] L12 · 追踪插入排序移动次数与逆序对相等性

讲次：L12 · 教材：8.2.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/e04-insertion-sort-and-nearly-sorted

要求：
- insertion_sort_with_shifts(arr)：原地稳定升序排序 arr（使用严格 > 比较），
  并返回元素向右搬移的总次数 shifts（应严格等于原数组逆序对数 I）。
- 禁止调用 sorted() 或 .sort()。
"""


def insertion_sort_with_shifts(arr: list) -> int:
    # TODO: 实现稳定插入排序并累计元素向右搬移的精确次数 shifts
    raise NotImplementedError("请补全 insertion_sort_with_shifts")


if __name__ == "__main__":
    data = [2, 4, 1, 3]  # 逆序对: (2,1), (4,1), (4,3) -> 共 3 个
    shifts = insertion_sort_with_shifts(data)
    assert data == [1, 2, 3, 4]
    assert shifts == 3
    print("示例断言通过。提示：运行 dsalings 检验稳定性与近有序线性表现。")
