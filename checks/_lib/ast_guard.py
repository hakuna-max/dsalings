"""AST static guard preventing forbidden shortcuts in student solutions."""

from __future__ import annotations

import ast

from .diagnostics import CheckFailure

_RULE_DESCRIPTIONS = {
    "bisect": "本题旨在自主实现二分查找与循环不变式，请勿导入或使用 bisect 模块。",
    "collections.deque": "本题旨在自主实现线性结构或避免依赖内置双端队列，请勿使用 collections.deque。",
    "collections.OrderedDict": "本题旨在自主实现哈希表 + 双向链表实现 O(1) LRU，请勿使用 collections.OrderedDict。",
    "heapq": "本题旨在自主实现堆结构或核心操作，请勿导入或使用 heapq 模块。",
    "sorted": "本题旨在自主实现相关算法，请勿调用内置函数 sorted()。",
    "reversed": "本题旨在原地操作或自主实现反转，请勿调用内置函数 reversed()。",
    "set": "本题要求 O(1) 额外空间（如双指针法），请勿使用 set()。",
    "dict": "本题要求 O(1) 额外空间（如双指针法），请勿使用 dict()。",
    "list.sort": "本题旨在自主实现排序逻辑，请勿调用 .sort() 方法。",
    "list.reverse": "本题旨在自主实现原地指针反转，请勿调用 .reverse() 方法。",
    "list.pop0": "检测到 .pop(0)：CPython list 头部删除为 O(n) 移位操作，请改用线性策略。",
    "del_index0": "检测到 del obj[0]：CPython list 头部删除为 O(n) 移位操作，请改用线性策略。",
}


def _is_main_guard(node: ast.stmt) -> bool:
    if not isinstance(node, ast.If):
        return False
    test = node.test
    if not isinstance(test, ast.Compare) or len(test.ops) != 1 or len(test.comparators) != 1:
        return False
    if not isinstance(test.ops[0], ast.Eq):
        return False
    left, right = test.left, test.comparators[0]
    pairs = ((left, right), (right, left))
    for a, b in pairs:
        if (
            isinstance(a, ast.Name)
            and a.id == "__name__"
            and isinstance(b, ast.Constant)
            and b.value == "__main__"
        ):
            return True
    return False


def _is_zero_int(node: ast.AST) -> bool:
    return isinstance(node, ast.Constant) and type(node.value) is int and node.value == 0


class _ForbiddenVisitor(ast.NodeVisitor):
    def __init__(self, forbidden: set[str]) -> None:
        self.forbidden = forbidden
        self.module_rules = {
            r for r in forbidden if r not in ("sorted", "reversed", "set", "dict", "list.sort", "list.reverse", "list.pop0", "del_index0")
        }

    def _fail(self, rule: str, lineno: int) -> None:
        desc = _RULE_DESCRIPTIONS.get(rule, f"检测到本题禁用的写法：{rule}")
        raise CheckFailure(
            message=f"第 {lineno} 行触发静态规范限制（禁用 `{rule}`）",
            detail=desc,
        )

    def visit_Import(self, node: ast.Import) -> None:
        for alias in node.names:
            name = alias.name
            for rule in self.module_rules:
                if name == rule or name.startswith(rule + "."):
                    self._fail(rule, node.lineno)
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        module = node.module or ""
        for rule in self.module_rules:
            if module == rule or module.startswith(rule + "."):
                self._fail(rule, node.lineno)
            for alias in node.names:
                full = f"{module}.{alias.name}" if module else alias.name
                if full == rule:
                    self._fail(rule, node.lineno)
                if alias.name == "*" and rule.startswith(module + "."):
                    self._fail(rule, node.lineno)
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        func = node.func
        if isinstance(func, ast.Name):
            if func.id in self.forbidden and func.id in ("sorted", "reversed", "set", "dict"):
                self._fail(func.id, node.lineno)
        elif isinstance(func, ast.Attribute):
            if func.attr == "sort" and "list.sort" in self.forbidden:
                self._fail("list.sort", node.lineno)
            if func.attr == "reverse" and "list.reverse" in self.forbidden:
                self._fail("list.reverse", node.lineno)
            if func.attr == "pop" and "list.pop0" in self.forbidden:
                if len(node.args) == 1 and _is_zero_int(node.args[0]):
                    self._fail("list.pop0", node.lineno)
            # Also catch dotted module calls like `collections.deque(...)`
            parts = _dotted_name(func)
            if parts and parts in self.module_rules:
                self._fail(parts, node.lineno)
        self.generic_visit(node)

    def visit_Delete(self, node: ast.Delete) -> None:
        if "del_index0" in self.forbidden:
            for target in node.targets:
                if isinstance(target, ast.Subscript) and _is_zero_int(target.slice):
                    self._fail("del_index0", node.lineno)
        self.generic_visit(node)


def _dotted_name(node: ast.AST) -> str | None:
    parts: list[str] = []
    cur: ast.AST | None = node
    while isinstance(cur, ast.Attribute):
        parts.append(cur.attr)
        cur = cur.value
    if isinstance(cur, ast.Name):
        parts.append(cur.id)
        return ".".join(reversed(parts))
    return None


def check_forbidden(source: str, forbidden: list[str] | tuple[str, ...]) -> None:
    """Parse source code and reject forbidden imports/calls outside `__main__`."""
    tree = ast.parse(source)
    rules = {str(r).strip() for r in forbidden if str(r).strip()}
    if not rules:
        return
    visitor = _ForbiddenVisitor(rules)
    for stmt in tree.body:
        if _is_main_guard(stmt):
            continue
        visitor.visit(stmt)
