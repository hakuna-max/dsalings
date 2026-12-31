"""[填空] L02 · 实现主定理三情形分类器

讲次：L02 · 教材：2.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/a16-master-theorem-and-boundaries

要求：
对形如 T(n) = a * T(n / b) + Theta(n^d) 的分治递推式实现 classify_master(a, b, d)：
- 若不满足适用前提（a >= 1, b > 1, d >= 0），返回 "invalid"。
- 设临界指数 c = log_b(a)（浮点比较容差 eps = 1e-9）：
  - d < c - eps：返回 "case1"（叶节点主导，Theta(n^c)）
  - |d - c| <= eps：返回 "case2"（每层均衡，Theta(n^d log n)）
  - d > c + eps：返回 "case3"（根节点主导，Theta(n^d)）
"""


def classify_master(a: float, b: float, d: float) -> str:
    # TODO: 校验参数合法性并对比 d 与 log_b(a)
    raise NotImplementedError("请补全 classify_master")


if __name__ == "__main__":
    assert classify_master(2, 2, 1) == "case2"  # 归并排序
    assert classify_master(4, 2, 1) == "case1"  # 叶节点主导
    assert classify_master(2, 2, 2) == "case3"  # 根节点主导
    assert classify_master(0, 2, 1) == "invalid"
    print("示例断言通过！")
