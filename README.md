# dsalings

中国石油大学经济管理学院《数据结构与算法》（DSA）课程的本地命令行互动练习仓库（借鉴 Rustlings v6 的交互设计）。

`dsalings` 采用**零第三方依赖**的纯 Python 3.10+ 实现，定位为微讲义与完整编程实验之间的短时过渡练习层，专注通过**经典逻辑缺陷修复、骨架填空、复杂度计数实验与模块综合 Quiz**，系统训练循环不变式、边界条件分析与算法复杂度直觉。

- 知识图谱与微讲义：<https://learn.hakuna.work/courses/dsa/>
- 课堂演示幻灯片：<https://slides.hakuna.work/courses/dsa/>

---

## 快速开始

### 方式一：直接运行（零安装，推荐）

要求：Python 3.10 及以上（无需 `pip install` 任何第三方包）。

```bash
git clone https://github.com/hakuna-max/dsalings.git
cd dsalings

# macOS / Linux
python3 -m dsalings

# Windows (PowerShell / CMD)
py -m dsalings
```

### 方式二：使用 `uv`

```bash
uv run dsalings
```

> 建议用 **VS Code / PyCharm** 打开整个 `dsalings/` 目录，在编辑器中修改 `exercises/...` 并保存，终端里的 Watch 界面会自动重新评测当前题目。每道练习文件底部都自带精简示例断言，也可以直接在 IDE 中点击运行或打断点调试。

---

## Watch 交互快捷键

| 按键 | 功能 |
| :---: | :--- |
| `h` | 逐级展开渐进式提示（1/3 → 2/3 → 3/3） |
| `n` | 当前题通过后，前进到下一题 |
| `l` | 打开按讲次分组的进度列表，支持跳转到任意题目 |
| `r` | 重置当前练习文件到初始状态（通过 `git checkout -- <path>`） |
| `s` | 查看当前题参考解 `solutions/...`（未通过时会二次确认） |
| `c` | 立即手动重新评测当前题 |
| `q` | 退出 Watch 模式（进度已自动保存至 `.dsalings-state.json`） |

## CLI 子命令

```bash
python3 -m dsalings                      # 默认进入 Watch 交互模式
python3 -m dsalings --exercise <id>      # 从指定题目进入 Watch 模式
python3 -m dsalings run <id>             # 非交互式运行单题双层校验
python3 -m dsalings verify               # 批量运行全部题目并输出汇总
python3 -m dsalings list                 # 查看全部题目与完成进度
python3 -m dsalings hint [id] [--level 1|2|3]  # 查看指定题目的渐进提示
python3 -m dsalings solution [id]        # 打印指定题目的参考解
python3 -m dsalings reset <id>           # 重置指定练习文件与进度标记
```

---

## 双层校验机制

每次保存练习文件，`dsalings` 会在隔离子进程（默认超时 `2.0s`）中执行双层校验：

1. **第一层（题面内示例断言）**：`exercises/...` 底部的精简 `if __name__ == "__main__":` 断言，便于 IDE 直接调试。
2. **第二层（外置权威校验器 `checks/`）**：
   - AST 静态护栏：防止在自主实现题目中误用被禁用的内置捷径（如 `bisect`、`list.reverse`、`pop(0)` 等）。
   - 确定性 DSA 探针：基于 `TrackedInt` / `TrackedArray` / `CallTracker` 验证操作次数与复杂度预算，而非依赖本机 CPU 速度。
   - 结构不变量审计：例如原地链表操作的节点 `id()` 集合守恒、无意外成环检查等。

---

## 课程五条统一口径

1. 全课编程与考核统一采用 `Python 3`。
2. 数组、循环队列、完全二叉树顺序存储与二叉堆底层数组一律采用 `0-based` 下标。
3. 树路径长度指边的数量；根节点深度为 `0`，叶节点高度为 `0`，空树高度为 `-1`，层号从第 `1` 层起算。
4. AVL 树平衡因子统一定义为 `BF(v) = height(v.left) - height(v.right) ∈ {-1, 0, +1}`。
5. 自定义二叉堆默认指最大堆（父 `>=` 子）；Python 标准库 `heapq` 默认维护最小堆。

---

## 四类微练习题型

- **`[改错]`（bugfix）**：定位并修复经典逻辑缺陷与边界误区（如二分死循环、插入覆盖、断链、漏标边界）。
- **`[填空]`（skeleton）**：按提示与不变量补全核心函数或类骨架。
- **`[计数实验]`（trace）**：通过调用计数、步数建模与搬移统计把渐近复杂度与摊还分析直观化。
- **`[综合 Quiz]`（quiz）**：模块收官微练习，组合多讲知识点并同时满足正确性与复杂度预算。

---

## 课程覆盖全景（6 大模块 · 16 讲 · 72 题）

| 模块 | 覆盖讲次与目录 | 题数 | 核心主题 |
| :---: | :--- | :---: | :--- |
| **A** | `01_recursion`、`02_complexity`、`quiz_a_foundations` | 9 | 二分不变式、递归/记忆化、循环步数、渐近阶、主定理 |
| **B** | `03_arrays`、`04_linked_lists`、`05_stacks`、`06_queues`、`quiz_b_linear` | 18 | 动态数组摊还、链表指针/Floyd、栈/单调栈、循环队列/Deque、LRU |
| **C** | `07_trees`、`08_traversals_bst`、`09_avl`、`quiz_c_trees` | 14 | 树高口径、LCRS/BOM、遍历重建、BST 剪枝/删除、AVL 平衡旋转 |
| **D** | `10_hashing`、`11_heaps`、`quiz_d_hash_heap` | 10 | 滚动哈希、重哈希/墓碑、哈希契约、最大堆、Floyd、Top-K、对顶双堆 |
| **E** | `12_comparison_sort`、`13_linear_sort`、`quiz_e_sorting` | 9 | 逆序对、稳定归并、三路快排、堆排序、计数/基数排序、Timsort |
| **F** | `14_graphs_traversal`、`15_shortest_paths`、`16_mst_topo`、`quiz_f_graphs` | 12 | BFS/三色 DFS、二分图、Dijkstra/Bellman-Ford/Floyd/DAG、DSU、Kruskal、Kahn |

---

## 维护者校验

```bash
# 校验：全部初始题必失败（且无内部错误）+ 全部参考解必通过 + 元数据完整
python3 scripts/validate_repo.py

# 额外与 learn-platform 知识图谱核对 node_id / module / lecture
python3 scripts/validate_repo.py --graph ../web/learn-platform/content/courses/dsa/graph.yaml

# 运行运行器与校验库单元测试
python3 -m unittest discover -s tests -v
```
