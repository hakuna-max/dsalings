"""[计数实验] L11 · 实现 Floyd 自底向上 O(n) 建堆并验证比较预算

讲次：L11 · 教材：7.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/d15-floyd-bottom-up-heapify

要求：
- floyd_heapify_max(arr)：在原数组 arr 上原地建立 0-based 二叉最大堆。
- 必须从最后一个非叶节点 n // 2 - 1 倒序下沉（Sift-Down），
  确保升序数组（n = 1024）的总比较次数 <= 2 * n（拒绝 O(n log n) 逐个上浮建堆）。
- 禁止使用 heapq / sorted() / .sort()。
"""


def floyd_heapify_max(arr: list) -> None:
    # TODO: 改用 Floyd 自底向上 Sift-Down 建堆（而非下方逐个 Sift-Up）
    for i in range(1, len(arr)):
        cur = i
        while cur > 0:
            parent = (cur - 1) // 2
            if arr[cur] > arr[parent]:
                arr[cur], arr[parent] = arr[parent], arr[cur]
                cur = parent
            else:
                break


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5, 6, 7]
    floyd_heapify_max(data)
    assert all(data[i] >= data[2 * i + 1] for i in range(len(data) // 2))
    print("示例断言通过。提示：运行 dsalings 检验 <= 2n 比较次数预算。")
