"""参考解：L05 · 多类型括号匹配

不变量：stack 始终按从外到内顺序保存所有尚未闭合的左括号。
时间复杂度：O(n)；空间复杂度：O(n)。
"""


def is_valid_brackets(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    opens = {"(", "[", "{"}
    stack: list[str] = []
    for ch in s:
        if ch in opens:
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


if __name__ == "__main__":
    assert is_valid_brackets("({[]})") is True
    assert is_valid_brackets("a + (b * [c - d])") is True
    assert is_valid_brackets("([)]") is False
    assert is_valid_brackets("())") is False
    assert is_valid_brackets("(()") is False
    print("示例断言通过。")
