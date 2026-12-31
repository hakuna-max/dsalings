"""[改错] L03 · 修复数组插入元素移位覆盖 Bug

讲次：L03 · 教材：3.3.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/b03-array-insert-delete-shifting

要求：
- buf 是定长 0-based 数组（已预留空槽），当前有效元素数量为 size（size < len(buf)）。
- 在合法位置 0 <= index <= size 插入 value，原 buf[index..size-1] 依次右移一格。
- 返回插入后的新有效长度 size + 1。
- 请只通过下标读写 buf[i]（勿调用 list.insert / 切片拼接）。
"""


def insert_at(buf, size: int, index: int, value):
    if index < 0 or index > size or size >= len(buf):
        raise IndexError("插入下标越界或数组已满")
    # TODO: 下面的搬移方向存在经典覆盖 Bug，请修复。
    for j in range(index, size):
        buf[j + 1] = buf[j]
    buf[index] = value
    return size + 1


if __name__ == "__main__":
    arr = [10, 20, 30, 40, None]
    new_size = insert_at(arr, 4, 1, 99)
    assert new_size == 5
    assert arr == [10, 99, 20, 30, 40]
    print("示例断言通过！")
