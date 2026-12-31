"""参考解：L03 · 消除 CPython list.pop(0) 二次退化

单趟顺序遍历 + 末尾 items.clear() 均为 O(n) 操作（清空仅释放引用数组）。
时间复杂度：O(n)；空间复杂度：O(n)（返回结果）。
"""

from typing import Callable


def drain_and_filter(items: list, predicate: Callable) -> list:
    result = [x for x in items if predicate(x)]
    items.clear()
    return result


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5, 6]
    evens = drain_and_filter(data, lambda x: x % 2 == 0)
    assert evens == [2, 4, 6]
    assert data == []
    print("示例断言通过。")
