"""参考解：L05 · 逆波兰表达式（RPN）求值

LIFO 栈：二元运算符先弹右操作数 rhs，再弹左操作数 lhs。
整数除法向零截断使用 int(lhs / rhs)。
时间复杂度：O(n)；空间复杂度：O(n)。
"""


def eval_rpn(tokens: list[str]) -> int:
    if not tokens:
        raise ValueError("tokens 不能为空")
    stack: list[int] = []
    for tok in tokens:
        if tok in {"+", "-", "*", "/"}:
            if len(stack) < 2:
                raise ValueError("操作数不足")
            rhs = stack.pop()
            lhs = stack.pop()
            if tok == "+":
                stack.append(lhs + rhs)
            elif tok == "-":
                stack.append(lhs - rhs)
            elif tok == "*":
                stack.append(lhs * rhs)
            else:
                stack.append(int(lhs / rhs))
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
    print("示例断言通过！")
