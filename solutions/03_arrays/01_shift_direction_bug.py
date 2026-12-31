"""参考解：L03 · 定长数组右移插入

必须从右向左（j = size -> index + 1）依次搬移元素，避免覆盖尚未搬移的数据。
时间复杂度：最坏/平均 O(n)，尾部插入 O(1)；空间复杂度：O(1)。
"""


def insert_at(buf, size: int, index: int, value):
    if index < 0 or index > size or size >= len(buf):
        raise IndexError("插入下标越界或数组已满")
    for j in range(size, index, -1):
        buf[j] = buf[j - 1]
    buf[index] = value
    return size + 1


if __name__ == "__main__":
    arr = [10, 20, 30, 40, None]
    new_size = insert_at(arr, 4, 1, 99)
    assert new_size == 5
    assert arr == [10, 99, 20, 30, 40]
    print("示例断言通过！")
