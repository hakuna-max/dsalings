"""Linked-list and structural invariant verification helpers."""

from __future__ import annotations

from typing import Any, Callable, Iterable

from .diagnostics import CheckFailure


def build_list(
    node_cls: Callable[..., Any],
    values: Iterable[Any],
    cycle_pos: int = -1,
) -> tuple[Any | None, list[Any]]:
    """Build a singly linked list from `values`.

    If `cycle_pos >= 0`, links the tail's `.next` to `nodes[cycle_pos]`.
    Returns `(head, nodes)`.
    """
    nodes = [node_cls(v) for v in values]
    if not nodes:
        if cycle_pos >= 0:
            raise ValueError("空链表无法创建环")
        return None, []
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if cycle_pos >= 0:
        nodes[-1].next = nodes[cycle_pos]
    return nodes[0], nodes


def to_python_list(head: Any | None, max_len: int = 10000) -> list[Any]:
    """Convert linked list to Python list while guarding against unexpected cycles."""
    values: list[Any] = []
    seen: set[int] = set()
    curr = head
    while curr is not None:
        nid = id(curr)
        if nid in seen:
            raise CheckFailure(
                message="检测到链表中存在意外环路（自环或尾指针未断链）",
                detail="请检查指针更新顺序，确保尾节点或新节点没有回指到已访问节点。",
            )
        if len(values) >= max_len:
            raise CheckFailure(
                message=f"链表遍历长度超过安全上限 {max_len}",
                detail="可能存在死循环或错误指针回指。",
            )
        seen.add(nid)
        values.append(curr.val)
        curr = curr.next
    return values


def collect_node_ids(head: Any | None, max_len: int = 10000) -> list[int]:
    """Return ordered list of `id(node)` while guarding against cycles."""
    ids: list[int] = []
    seen: set[int] = set()
    curr = head
    while curr is not None:
        nid = id(curr)
        if nid in seen:
            raise CheckFailure(
                message="检测到链表中存在意外环路",
                detail="请检查节点指针连接顺序，防止出现循环引用。",
            )
        if len(ids) >= max_len:
            raise CheckFailure(
                message=f"链表遍历长度超过安全上限 {max_len}",
                detail="可能存在死循环或错误指针回指。",
            )
        seen.add(nid)
        ids.append(nid)
        curr = curr.next
    return ids


def assert_same_node_ids(
    expected_ids: Iterable[int],
    head: Any | None,
    max_len: int = 10000,
    context: str = "",
) -> None:
    """Assert the output list reuses the exact same node objects (no new allocation)."""
    expected_set = set(expected_ids)
    actual_ids = collect_node_ids(head, max_len=max_len)
    actual_set = set(actual_ids)
    if actual_set != expected_set or len(actual_ids) != len(expected_set):
        missing = len(expected_set - actual_set)
        extra = len(actual_set - expected_set)
        prefix = f"[{context}] " if context else ""
        raise CheckFailure(
            message=f"{prefix}原地节点复用校验失败（丢失原节点 {missing} 个，新建/多余节点 {extra} 个）",
            detail="本题要求在原链表节点上直接修改 next 指针，不得创建新的 ListNode 对象或丢失节点。",
        )


class CountingTreeNode:
    """Tree node that counts reads to `.val` for deterministic pruning checks."""

    def __init__(
        self,
        val: Any,
        left: Any = None,
        right: Any = None,
        height: int = 0,
        counter: dict[str, int] | None = None,
    ) -> None:
        self._val = val
        self.left = left
        self.right = right
        self.height = height
        self._counter = counter if counter is not None else {"visits": 0}

    @property
    def val(self) -> Any:
        self._counter["visits"] = self._counter.get("visits", 0) + 1
        return self._val

    @val.setter
    def val(self, value: Any) -> None:
        self._val = value

    @property
    def raw_val(self) -> Any:
        return self._val


def tree_preorder(root: Any | None, max_nodes: int = 10000) -> list[Any]:
    """Cycle-safe preorder traversal returning node values."""
    if root is None:
        return []
    out: list[Any] = []
    seen: set[int] = set()
    stack: list[Any] = [root]
    while stack:
        node = stack.pop()
        nid = id(node)
        if nid in seen:
            raise CheckFailure(
                message="检测到二叉树中存在环路引用",
                detail="请检查旋转或指针重挂逻辑，避免子节点回指祖先节点。",
            )
        if len(out) >= max_nodes:
            raise CheckFailure(f"二叉树节点数超过安全上限 {max_nodes}，疑似存在环路")
        seen.add(nid)
        out.append(node.val)
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return out


def tree_inorder(root: Any | None, max_nodes: int = 10000) -> list[Any]:
    """Cycle-safe inorder traversal returning node values."""
    out: list[Any] = []
    seen: set[int] = set()
    stack: list[Any] = []
    curr = root
    while curr is not None or stack:
        while curr is not None:
            nid = id(curr)
            if nid in seen:
                raise CheckFailure(
                    message="检测到二叉树中存在环路引用",
                    detail="请检查旋转或指针重挂逻辑，避免子节点回指祖先节点。",
                )
            if len(seen) >= max_nodes:
                raise CheckFailure(f"二叉树节点数超过安全上限 {max_nodes}，疑似存在环路")
            seen.add(nid)
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        out.append(curr.val)
        curr = curr.right
    return out


def assert_bst_invariant(
    root: Any | None,
    context: str = "",
    max_nodes: int = 10000,
) -> list[Any]:
    """Verify strict BST global ordering (no duplicates, no cycles); return inorder values."""
    prefix = f"[{context}] " if context else ""
    seen: set[int] = set()
    inorder_vals: list[Any] = []
    # Explicit stack stores (node, low, high, entered) to avoid recursion limits
    stack: list[tuple[Any, Any, Any, bool]] = []
    if root is not None:
        stack.append((root, None, None, False))
    while stack:
        node, low, high, entered = stack.pop()
        if entered:
            inorder_vals.append(node.raw_val if isinstance(node, CountingTreeNode) else node.val)
            continue
        nid = id(node)
        if nid in seen:
            raise CheckFailure(
                message=f"{prefix}检测到 BST 存在环路引用",
                detail="请检查指针修改顺序，避免形成循环引用。",
            )
        if len(seen) >= max_nodes:
            raise CheckFailure(f"{prefix}BST 节点数超过安全上限 {max_nodes}")
        seen.add(nid)
        v = node.raw_val if isinstance(node, CountingTreeNode) else node.val
        if low is not None and not (v > low):
            raise CheckFailure(
                message=f"{prefix}BST 有序不变量被破坏：节点 {v} 不满足严格大于下界 {low}",
                detail="请记住 BST 要求整棵右子树所有节点都严格大于祖先键。",
            )
        if high is not None and not (v < high):
            raise CheckFailure(
                message=f"{prefix}BST 有序不变量被破坏：节点 {v} 不满足严格小于上界 {high}",
                detail="请记住 BST 要求整棵左子树所有节点都严格小于祖先键。",
            )
        if node.right is not None:
            stack.append((node.right, v, high, False))
        stack.append((node, low, high, True))
        if node.left is not None:
            stack.append((node.left, low, v, False))
    return inorder_vals


def assert_avl_invariant(
    root: Any | None,
    context: str = "",
    max_nodes: int = 10000,
) -> tuple[int, int, list[Any]]:
    """Verify AVL ordering, cycle freedom, cached `.height`, and `BF = hL - hR in {-1,0,1}`.

    Returns `(height, count, inorder_vals)` using course convention: empty height = -1, leaf = 0.
    """
    prefix = f"[{context}] " if context else ""
    if root is None:
        return (-1, 0, [])

    inorder_vals = assert_bst_invariant(root, context=context, max_nodes=max_nodes)
    seen: set[int] = set()
    postorder: list[Any] = []
    stack: list[tuple[Any, bool]] = [(root, False)]
    while stack:
        node, expanded = stack.pop()
        if expanded:
            postorder.append(node)
            continue
        nid = id(node)
        if nid in seen:
            raise CheckFailure(f"{prefix}检测到 AVL 树存在环路引用")
        if len(seen) >= max_nodes:
            raise CheckFailure(f"{prefix}AVL 树节点数超过安全上限 {max_nodes}")
        seen.add(nid)
        stack.append((node, True))
        if node.right is not None:
            stack.append((node.right, False))
        if node.left is not None:
            stack.append((node.left, False))

    heights: dict[int, int] = {}
    for node in postorder:
        hl = heights[id(node.left)] if node.left is not None else -1
        hr = heights[id(node.right)] if node.right is not None else -1
        expected_h = 1 + (hl if hl >= hr else hr)
        val = node.raw_val if isinstance(node, CountingTreeNode) else node.val
        cached_h = getattr(node, "height", None)
        if cached_h != expected_h:
            raise CheckFailure(
                message=f"{prefix}AVL 节点 {val} 的缓存高度 height={cached_h} 错误，实际应为 {expected_h}",
                detail="课程口径：空树高度 -1、叶节点高度 0；旋转时必须先更新低层原根节点高度，再更新新根节点高度。",
            )
        bf = hl - hr
        if bf < -1 or bf > 1:
            raise CheckFailure(
                message=f"{prefix}AVL 节点 {val} 失衡：BF(v)=h(L)-h(R)={bf}",
                detail="合法 AVL 平衡因子必须满足 BF ∈ {-1, 0, +1}。",
            )
        heights[id(node)] = expected_h

    return (heights[id(root)], len(postorder), inorder_vals)


def assert_max_heap(data: list[Any], context: str = "") -> None:
    """Verify 0-based binary max-heap order: `data[parent] >= data[child]`."""
    prefix = f"[{context}] " if context else ""
    n = len(data)
    for i in range(n // 2):
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and data[i] < data[left]:
            raise CheckFailure(
                message=f"{prefix}最大堆堆序被破坏：父节点 [{i}]={data[i]} < 左孩子 [{left}]={data[left]}",
                detail="课程口径：自定义二叉堆默认指最大堆（父 >= 子），下标采用 0-based。",
            )
        if right < n and data[i] < data[right]:
            raise CheckFailure(
                message=f"{prefix}最大堆堆序被破坏：父节点 [{i}]={data[i]} < 右孩子 [{right}]={data[right]}",
                detail="下沉时必须在左右孩子中选择较大者与父节点比较并交换。",
            )


def assert_min_heap(data: list[Any], context: str = "") -> None:
    """Verify 0-based binary min-heap order: `data[parent] <= data[child]`."""
    prefix = f"[{context}] " if context else ""
    n = len(data)
    for i in range(n // 2):
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and data[i] > data[left]:
            raise CheckFailure(
                message=f"{prefix}最小堆堆序被破坏：父节点 [{i}]={data[i]} > 左孩子 [{left}]={data[left]}",
            )
        if right < n and data[i] > data[right]:
            raise CheckFailure(
                message=f"{prefix}最小堆堆序被破坏：父节点 [{i}]={data[i]} > 右孩子 [{right}]={data[right]}",
            )


def assert_stable_sorted(
    original: list[Any],
    result: list[Any],
    key: Callable[[Any], Any] | None = None,
    context: str = "",
) -> None:
    """Verify `result` is stably sorted non-decreasingly relative to `original`.

    Supports `TrackedRecord` directly (comparing raw `.key` and `.tag` without
    touching comparison counters) as well as general objects via `id()`.
    """
    prefix = f"[{context}] " if context else ""
    if len(result) != len(original):
        raise CheckFailure(
            message=f"{prefix}排序结果长度不匹配：返回 {len(result)}，期望 {len(original)}",
        )
    if not original:
        return

    from .counters import TrackedRecord

    if key is None and all(isinstance(x, TrackedRecord) for x in original):
        expected = sorted(original, key=lambda r: (r.key, r.tag))
        for idx, (got_r, exp_r) in enumerate(zip(result, expected)):
            if not isinstance(got_r, TrackedRecord):
                raise CheckFailure(f"{prefix}排序结果第 {idx} 项不是原始元素对象")
            if got_r.key != exp_r.key:
                raise CheckFailure(
                    message=f"{prefix}排序顺序错误：下标 {idx} 键为 {got_r.key}，期望 {exp_r.key}",
                )
            if got_r.tag != exp_r.tag:
                raise CheckFailure(
                    message=f"{prefix}排序稳定性被破坏：下标 {idx}（键 {got_r.key}）原始位置为 {got_r.tag}，期望 {exp_r.tag}",
                    detail="合并/写回时必须保持等值元素的相对先后顺序（例如归并判断用 <=，计数排序倒序回填）。",
                )
        return

    key_fn = key if key is not None else (lambda x: x)
    orig_pos = {id(obj): idx for idx, obj in enumerate(original)}
    if len(orig_pos) != len(original):
        raise CheckFailure(f"{prefix}assert_stable_sorted 需要互不相同的原始对象引用")
    seen_ids: set[int] = set()
    for idx, obj in enumerate(result):
        oid = id(obj)
        if oid not in orig_pos or oid in seen_ids:
            raise CheckFailure(f"{prefix}排序结果第 {idx} 项不是原始输入元素的无重排列")
        seen_ids.add(oid)
        if idx > 0:
            prev_obj = result[idx - 1]
            pk, ck = key_fn(prev_obj), key_fn(obj)
            if ck < pk:
                raise CheckFailure(f"{prefix}排序结果未满足非降序：下标 {idx - 1} ({pk}) > 下标 {idx} ({ck})")
            if ck == pk and orig_pos[id(prev_obj)] > orig_pos[oid]:
                raise CheckFailure(
                    message=f"{prefix}排序稳定性被破坏：等值键 {ck} 的相对顺序发生翻转",
                    detail="请确保等值元素维持原有先后次序。",
                )


def assert_valid_topological_order(
    n: int,
    edges: list[tuple[int, int]],
    order: list[int],
    context: str = "",
) -> None:
    """Verify `order` is a permutation of `0..n-1` respecting all directed edges."""
    prefix = f"[{context}] " if context else ""
    if len(order) != n or set(order) != set(range(n)):
        raise CheckFailure(
            message=f"{prefix}拓扑序列不是 0..{n - 1} 的完整排列：len={len(order)}",
            detail="请确认无环 DAG 输出包含全部 n 个顶点且无重复。",
        )
    pos = {node: idx for idx, node in enumerate(order)}
    for u, v in edges:
        if pos[u] >= pos[v]:
            raise CheckFailure(
                message=f"{prefix}拓扑序违反有向边约束：{u}（位置 {pos[u]}）未排在 {v}（位置 {pos[v]}）之前",
                detail="每条有向依赖边 u -> v 必须满足拓扑序中 u 先于 v 出现。",
            )
