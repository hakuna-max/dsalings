"""[填空] L05 · 补全合法出栈序列判定模拟器

讲次：L05 · 教材：4.2.1
讲义：https://learn.hakuna.work/courses/dsa/nodes/b19-catalan-stack-permutations

要求：
- validate_stack_sequences(pushed, popped)：两列表元素互不相同，
  判断 popped 是否可能是按 pushed 顺序入栈时产生的合法出栈序列。
- 时间复杂度 O(n)，空间复杂度 O(n)。
  （思考：n=3 时 6 种排列中有 5 种合法，唯一非法的是禁止 3-1-2 模式的 [3, 1, 2]。）
"""


def validate_stack_sequences(pushed: list[int], popped: list[int]) -> bool:
    # TODO: 使用辅助栈贪心模拟压栈与连续弹栈
    raise NotImplementedError("请补全 validate_stack_sequences")


if __name__ == "__main__":
    assert validate_stack_sequences([1, 2, 3, 4, 5], [4, 5, 3, 2, 1]) is True
    assert validate_stack_sequences([1, 2, 3], [3, 1, 2]) is False
    assert validate_stack_sequences([], []) is True
    print("示例断言通过！")
