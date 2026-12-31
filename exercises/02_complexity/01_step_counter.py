"""[计数实验] L02 · 嵌套变步长循环精确步数建模

讲次：L02 · 教材：2.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/a13-five-complexity-rules-and-loops

要求：
1. 补全 4 个精确步数公式函数（返回循环体执行的总次数，n >= 0）：
   - steps_linear(n)：for _ in range(n)
   - steps_triangle(n)：for i in range(n): for j in range(i)
   - steps_doubling(n)：i = 1; while i < n: i *= 2
   - steps_sqrt(n)：i = 0; while i * i < n: i += 1
2. 补全 complexity_classes()，返回字典映射上述 4 个键到其紧确渐近阶字符串：
   可选标签："Theta(n)", "Theta(n^2)", "Theta(log n)", "Theta(sqrt(n))"。
"""


def steps_linear(n: int) -> int:
    # TODO: 返回 for _ in range(n) 的执行次数
    raise NotImplementedError("请补全 steps_linear")


def steps_triangle(n: int) -> int:
    # TODO: 返回 for i in range(n): for j in range(i) 的总执行次数
    raise NotImplementedError("请补全 steps_triangle")


def steps_doubling(n: int) -> int:
    # TODO: 返回 i = 1; while i < n: i *= 2 的执行次数
    raise NotImplementedError("请补全 steps_doubling")


def steps_sqrt(n: int) -> int:
    # TODO: 返回 i = 0; while i * i < n: i += 1 的执行次数
    raise NotImplementedError("请补全 steps_sqrt")


def complexity_classes() -> dict[str, str]:
    # TODO: 填写四类循环对应的紧确渐近记号
    return {
        "linear": "",
        "triangle": "",
        "doubling": "",
        "sqrt": "",
    }


if __name__ == "__main__":
    assert steps_linear(10) == 10
    assert steps_triangle(5) == 10
    assert steps_doubling(16) == 4
    assert steps_sqrt(10) == 4
    print("示例断言通过。提示：运行 dsalings 核对全部边界与渐近类。")
