"""[改错] L05 · 修复多类型括号匹配三类边界漏判

讲次：L05 · 教材：4.2.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/b20-bracket-matching-with-stack

要求：
- is_valid_brackets(s)：判断字符串中的 ()、[]、{} 是否合法成对嵌套（忽略非括号字符）。
- 需完整覆盖空栈遇右括号、左右类型错配、遍历结束仍有未闭合左括号三类异常。
"""


def is_valid_brackets(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    opens = {"(", "[", "{"}
    stack: list[str] = []
    for ch in s:
        if ch in opens:
            stack.append(ch)
        elif ch in pairs:
            # TODO: 缺少空栈判断，直接 pop 会引发 IndexError。
            if stack.pop() != pairs[ch]:
                return False
    # TODO: 遍历结束后直接返回 True，漏判了未闭合的左括号。
    return True


if __name__ == "__main__":
    assert is_valid_brackets("({[]})") is True
    assert is_valid_brackets("a + (b * [c - d])") is True
    assert is_valid_brackets("([)]") is False
    assert is_valid_brackets("())") is False
    assert is_valid_brackets("(()") is False
    print("示例断言通过。")
