"""[填空] L12 · 补全荷兰国旗三路快排优化高重复键

讲次：L12 · 教材：8.3.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/e09-quicksort-3way-dutch-flag

要求：
- quicksort_3way(arr)：原地升序排序 arr，采用荷兰国旗 < / == / > 三区划分。
- 选取中点元素作为枢轴（pivot = arr[(lo + hi) // 2]），
  确保在大量重复键（如 1000 个仅含 {0, 1, 2} 的元素）上比较次数为 O(n)（<= 8n）。
- 禁止调用 sorted() 或 .sort()。
"""


def quicksort_3way(arr: list) -> None:
    # TODO: 实现三路划分（lt / i / gt）并仅递归 < pivot 与 > pivot 两个区间
    raise NotImplementedError("请补全 quicksort_3way")


if __name__ == "__main__":
    data = [2, 0, 2, 1, 1, 0, 2, 1, 0]
    quicksort_3way(data)
    assert data == [0, 0, 0, 1, 1, 1, 2, 2, 2]
    print("示例断言通过。")
