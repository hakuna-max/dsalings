"""参考解：L16 · 并查集（DSU）路径压缩 + 按秩合并

两项优化结合下，m 次操作摊还时间复杂度为 O(m * alpha(n))（反阿克曼函数，近乎常数）。
空间复杂度：O(n)。
"""


class DisjointSet:
    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n 必须非负")
        self._parent = list(range(n))
        self._rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        root = x
        while self._parent[root] != root:
            root = self._parent[root]
        while self._parent[x] != root:
            nxt = self._parent[x]
            self._parent[x] = root
            x = nxt
        return root

    def union(self, x: int, y: int) -> bool:
        rx = self.find(x)
        ry = self.find(y)
        if rx == ry:
            return False
        if self._rank[rx] < self._rank[ry]:
            self._parent[rx] = ry
        elif self._rank[rx] > self._rank[ry]:
            self._parent[ry] = rx
        else:
            self._parent[ry] = rx
            self._rank[rx] += 1
        self.components -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


if __name__ == "__main__":
    dsu = DisjointSet(5)
    assert dsu.union(0, 1) is True
    assert dsu.union(1, 2) is True
    assert dsu.union(0, 2) is False
    assert dsu.connected(0, 2) is True
    assert dsu.components == 3
    print("示例断言通过。")
