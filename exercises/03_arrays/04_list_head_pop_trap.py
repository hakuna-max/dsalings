"""[改错] L03 · 消除 CPython list.pop(0) 的二次退化

讲次：L03 · 教材：3.3.5
讲义：https://learn.hakuna.work/courses/dsa/nodes/b07-cpython-list-internals

要求：
- drain_and_filter(items, predicate)：
  1. 按原有顺序筛选出所有满足 predicate(x) 为真的元素，作为新列表返回；
  2. 清空传入的原列表 items（调用 items.clear()）。
- 禁止使用 items.pop(0) 或 del items[0]（会引发 Theta(n^2) 搬移退化）。
"""

from typing import Callable


def drain_and_filter(items: list, predicate: Callable) -> list:
    result = []
    # TODO: 循环内 pop(0) 每次都会搬移后续全部元素，导致 O(n^2) 退化，请改为 O(n)。
    while items:
        x = items.pop(0)
        if predicate(x):
            result.append(x)
    return result


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5, 6]
    evens = drain_and_filter(data, lambda x: x % 2 == 0)
    assert evens == [2, 4, 6]
    assert data == []
    print("示例断言通过。")
