"""Shared verification utilities for dsalings Layer 2 checks."""

from .ast_guard import check_forbidden
from .counters import CallTracker, ComparisonCounter, TrackedArray, TrackedInt, TrackedRecord
from .diagnostics import CheckFailure, format_exception
from .invariants import (
    CountingTreeNode,
    assert_avl_invariant,
    assert_bst_invariant,
    assert_max_heap,
    assert_min_heap,
    assert_same_node_ids,
    assert_stable_sorted,
    assert_valid_topological_order,
    build_list,
    collect_node_ids,
    to_python_list,
    tree_inorder,
    tree_preorder,
)

__all__ = [
    "CallTracker",
    "CheckFailure",
    "ComparisonCounter",
    "CountingTreeNode",
    "TrackedArray",
    "TrackedInt",
    "TrackedRecord",
    "assert_avl_invariant",
    "assert_bst_invariant",
    "assert_max_heap",
    "assert_min_heap",
    "assert_same_node_ids",
    "assert_stable_sorted",
    "assert_valid_topological_order",
    "build_list",
    "check_forbidden",
    "collect_node_ids",
    "format_exception",
    "to_python_list",
    "tree_inorder",
    "tree_preorder",
]
