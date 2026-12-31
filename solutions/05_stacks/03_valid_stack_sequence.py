"""参考解：L05 · 合法出栈序列判定

不变量：每当栈顶匹配 popped[j] 时立即弹出是唯一最优贪心策略（因元素互不相同）。
时间复杂度：O(n)；空间复杂度：O(n)。
"""


def validate_stack_sequences(pushed: list[int], popped: list[int]) -> bool:
    if len(pushed) != len(popped):
        return False
    stack: list[int] = []
    j = 0
    for x in pushed:
        stack.append(x)
        while stack and j < len(popped) and stack[-1] == popped[j]:
            stack.pop()
            j += 1
    return j == len(popped)


if __name__ == "__main__":
    assert validate_stack_sequences([1, 2, 3, 4, 5], [4, 5, 3, 2, 1]) is True
    assert validate_stack_sequences([1, 2, 3], [3, 1, 2]) is False
    assert validate_stack_sequences([], []) is True
    print("示例断言通过。")
