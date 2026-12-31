"""[改错] L05 · 修复逆波兰求值减法/除法操作数颠倒

讲次：L05 · 教材：4.2.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/b21-infix-to-postfix-and-rpn-eval

要求：
- eval_rpn(tokens)：对逆波兰（后缀）算术表达式求值，支持 "+", "-", "*", "/"。
- 除法要求向零截断为整数（如 -7 / 2 -> -3，而非 Python // 的 -4）。
- 遇到非法空表达式或最终栈元素数不为 1 时抛出 ValueError。
"""


def eval_rpn(tokens: list[str]) -> int:
    if not tokens:
        raise ValueError("tokens 不能为空")
    stack: list[int] = []
    for tok in tokens:
        if tok in {"+", "-", "*", "/"}:
            # TODO: 下面先弹出的其实是右操作数，减法与除法顺序颠倒，且 // 会向下取整。
            lhs = stack.pop()
            rhs = stack.pop()
            if tok == "+":
                stack.append(lhs + rhs)
            elif tok == "-":
                stack.append(lhs - rhs)
            elif tok == "*":
                stack.append(lhs * rhs)
            else:
                stack.append(lhs // rhs)
        else:
            stack.append(int(tok))
    if len(stack) != 1:
        raise ValueError("非法逆波兰表达式")
    return stack[0]


if __name__ == "__main__":
    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert eval_rpn(["10", "3", "-"]) == 7
    assert eval_rpn(["13", "5", "/"]) == 2
    assert eval_rpn(["-7", "2", "/"]) == -3
    print("示例断言通过。")
