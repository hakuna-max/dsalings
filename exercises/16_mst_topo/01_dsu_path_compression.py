"""[填空] L16 · 补全并查集路径压缩与按秩合并

讲次：L16 · 教材：9.5.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/f18-union-find-dsu-optimizations

要求：
实现 DisjointSet(n)（0-based 编号 0..n-1）：
- find(x)：返回 x 所在集合代表元，并在路径上执行路径压缩（让沿途节点 _parent 直接指向根）。
- union(x, y) -> bool：按秩合并两个不同集合并减少 components；已同集合返回 False，否则返回 True。
- connected(x, y) -> bool：判断 x 与 y 是否连通。
- 请保留 _parent、_rank、components 属性供校验器审计路径压缩与按秩合并。
"""


class DisjointSet:
    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n 必须非负")
        self._parent = list(range(n))
        self._rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        # TODO: 查找根节点并执行路径压缩（推荐迭代两趟）
        raise NotImplementedError("请补全 find")

    def union(self, x: int, y: int) -> bool:
        # TODO: 按秩合并并维护 self.components
        raise NotImplementedError("请补全 union")

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


if __name__ == "__main__":
    dsu = DisjointSet(5)
    assert dsu.union(0, 1) is True
    assert dsu.union(1, 2) is True
    assert dsu.union(0, 2) is False
    assert dsu.connected(0, 2) is True
    assert dsu.components == 3
    print("示例断言通过！")
