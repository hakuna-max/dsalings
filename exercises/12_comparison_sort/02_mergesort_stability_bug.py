"""[改错] L12 · 修复归并排序 < 写错导致破坏稳定性

讲次：L12 · 教材：8.3.1
讲义：https://learn.hakuna.work/courses/dsa/nodes/e05-mergesort-divide-and-merge

要求：
- merge_sort(arr)：返回稳定升序排列的新列表（不修改原数组）。
- 时间复杂度 Theta(n log n)，禁止调用 sorted() 或 .sort()。
"""


def _merge(left: list, right: list) -> list:
    out: list = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        # TODO: 此处使用 < 会让右半等值元素先出列，破坏稳定性。
        if left[i] < right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def merge_sort(arr: list) -> list:
    if len(arr) <= 1:
        return list(arr)
    mid = len(arr) // 2
    return _merge(merge_sort(arr[:mid]), merge_sort(arr[mid:]))


if __name__ == "__main__":
    class Item:
        def __init__(self, key: int, tag: str) -> None:
            self.key = key
            self.tag = tag

        def __lt__(self, other: "Item") -> bool:
            return self.key < other.key

        def __le__(self, other: "Item") -> bool:
            return self.key <= other.key

    items = [Item(2, "a"), Item(1, "x"), Item(2, "b"), Item(2, "c")]
    res = merge_sort(items)
    assert [(x.key, x.tag) for x in res] == [(1, "x"), (2, "a"), (2, "b"), (2, "c")]
    print("示例断言通过。")
