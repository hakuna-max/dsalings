"""Unit tests for dsalings runner core and shared verification helpers."""

from __future__ import annotations

import tempfile
import time
import types
import unittest
from pathlib import Path

from checks._lib.ast_guard import check_forbidden
from checks._lib.counters import CallTracker, ComparisonCounter, TrackedArray, TrackedInt, TrackedRecord
from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import (
    CountingTreeNode,
    assert_avl_invariant,
    assert_bst_invariant,
    assert_max_heap,
    assert_min_heap,
    assert_same_node_ids,
    assert_stable_sorted,
    assert_valid_topological_order,
    build_list,
    to_python_list,
)
from dsalings.manifest import load_manifest, parse_toml_fallback
from dsalings.state import StateStore
from dsalings.watcher import FileWatcher

REPO_ROOT = Path(__file__).resolve().parent.parent


class _Node:
    def __init__(self, val: int, next: "_Node | None" = None) -> None:
        self.val = val
        self.next = next


class _TreeNode:
    def __init__(
        self,
        val: int,
        left: "_TreeNode | None" = None,
        right: "_TreeNode | None" = None,
        height: int = 0,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right
        self.height = height


class ManifestParserTests(unittest.TestCase):
    def test_fallback_matches_tomllib_on_real_manifest(self) -> None:
        import tomllib

        raw = (REPO_ROOT / "exercises.toml").read_text(encoding="utf-8")
        self.assertEqual(parse_toml_fallback(raw), tomllib.loads(raw))

    def test_load_manifest_count(self) -> None:
        course, exercises = load_manifest(REPO_ROOT)
        self.assertTrue(course.learn_base_url.startswith("https://"))
        self.assertEqual(len(exercises), 72)
        self.assertEqual(len({e.id for e in exercises}), 72)


class StateStoreTests(unittest.TestCase):
    def test_atomic_persistence_and_hint_progression(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            store = StateStore(root)
            self.assertFalse(store.is_done("ex1"))
            self.assertEqual(store.reveal_next_hint("ex1", 3), 1)
            self.assertEqual(store.reveal_next_hint("ex1", 3), 2)
            self.assertEqual(store.reveal_next_hint("ex1", 3), 3)
            self.assertEqual(store.reveal_next_hint("ex1", 3), 3)
            store.set_current("ex1")
            store.mark_done("ex1")

            reloaded = StateStore(root)
            self.assertTrue(reloaded.is_done("ex1"))
            self.assertEqual(reloaded.current_id, "ex1")
            self.assertEqual(reloaded.revealed_count("ex1"), 3)
            self.assertEqual(reloaded.completed["ex1"]["hints_used"], 3)

            reloaded.reset_exercise("ex1")
            self.assertFalse(reloaded.is_done("ex1"))
            self.assertEqual(reloaded.revealed_count("ex1"), 0)


class AstGuardTests(unittest.TestCase):
    def test_catches_forbidden_import_and_calls(self) -> None:
        with self.assertRaises(CheckFailure):
            check_forbidden("import bisect\n", ["bisect"])
        with self.assertRaises(CheckFailure):
            check_forbidden("from collections import deque\n", ["collections.deque"])
        with self.assertRaises(CheckFailure):
            check_forbidden("from collections import OrderedDict\n", ["collections.OrderedDict"])
        with self.assertRaises(CheckFailure):
            check_forbidden("import collections\nx = collections.OrderedDict()\n", ["collections.OrderedDict"])
        with self.assertRaises(CheckFailure):
            check_forbidden("def f(a):\n    return sorted(a)\n", ["sorted"])
        with self.assertRaises(CheckFailure):
            check_forbidden("def f(a):\n    return a.pop(0)\n", ["list.pop0"])
        with self.assertRaises(CheckFailure):
            check_forbidden("def f(a):\n    del a[0]\n", ["del_index0"])

    def test_ignores_main_guard(self) -> None:
        src = (
            "def f(a):\n"
            "    return a\n\n"
            "if __name__ == '__main__':\n"
            "    import bisect\n"
            "    assert sorted([2, 1]) == [1, 2]\n"
        )
        check_forbidden(src, ["bisect", "sorted", "list.pop0"])


class CountersAndInvariantsTests(unittest.TestCase):
    def test_tracked_int_counts_comparisons(self) -> None:
        c = ComparisonCounter()
        a = TrackedInt(3, c)
        b = TrackedInt(7, c)
        self.assertTrue(a < b)
        self.assertTrue(b >= 7)
        self.assertFalse(a == b)
        self.assertEqual(c.comparisons, 3)
        self.assertEqual(int(a), 3)
        self.assertEqual(hash(a), hash(3))

    def test_tracked_array_bounds_and_stats(self) -> None:
        arr = TrackedArray([1, 2, 3])
        _ = arr[0]
        arr[2] = 9
        self.assertEqual(arr.reads, 1)
        self.assertEqual(arr.writes, 1)
        self.assertEqual(arr.snapshot(), [1, 2, 9])
        with self.assertRaises(IndexError):
            _ = arr[3]

    def test_call_tracker_counts_recursion(self) -> None:
        mod = types.SimpleNamespace()

        def f(n: int) -> int:
            if n <= 1:
                return n
            return mod.f(n - 1) + mod.f(n - 2)

        mod.f = f
        with CallTracker(mod, "f") as ct:
            self.assertEqual(mod.f(5), 5)
            self.assertEqual(ct.calls, 15)
            self.assertEqual(ct.max_depth, 5)

    def test_linked_list_invariants(self) -> None:
        head, nodes = build_list(_Node, [1, 2, 3])
        self.assertEqual(to_python_list(head), [1, 2, 3])
        assert_same_node_ids([id(n) for n in nodes], head)

        with self.assertRaises(CheckFailure):
            assert_same_node_ids([id(n) for n in nodes], _Node(1, _Node(2, _Node(3))))

        cyc_head, _ = build_list(_Node, [1, 2, 3], cycle_pos=1)
        with self.assertRaises(CheckFailure):
            to_python_list(cyc_head)

    def test_bst_and_avl_invariants(self) -> None:
        valid_bst = _TreeNode(10, _TreeNode(5), _TreeNode(15, _TreeNode(12), _TreeNode(20)))
        self.assertEqual(assert_bst_invariant(valid_bst), [5, 10, 12, 15, 20])

        grandparent_bad = _TreeNode(10, _TreeNode(5), _TreeNode(15, _TreeNode(6), _TreeNode(20)))
        with self.assertRaises(CheckFailure):
            assert_bst_invariant(grandparent_bad)

        dup_bad = _TreeNode(10, _TreeNode(10), None)
        with self.assertRaises(CheckFailure):
            assert_bst_invariant(dup_bad)

        valid_avl = _TreeNode(
            10,
            _TreeNode(5, height=0),
            _TreeNode(15, _TreeNode(12, height=0), height=1),
            height=2,
        )
        self.assertEqual(assert_avl_invariant(valid_avl), (2, 4, [5, 10, 12, 15]))

        stale_height = _TreeNode(10, _TreeNode(5, height=0), None, height=0)
        with self.assertRaises(CheckFailure):
            assert_avl_invariant(stale_height)

        unbalanced = _TreeNode(
            30,
            _TreeNode(20, _TreeNode(10, height=0), None, height=1),
            None,
            height=2,
        )
        with self.assertRaises(CheckFailure):
            assert_avl_invariant(unbalanced)

    def test_counting_tree_node_visits(self) -> None:
        counter = {"visits": 0}
        node = CountingTreeNode(42, counter=counter)
        self.assertEqual(node.raw_val, 42)
        self.assertEqual(counter["visits"], 0)
        self.assertEqual(node.val, 42)
        self.assertEqual(node.val, 42)
        self.assertEqual(counter["visits"], 2)

    def test_heap_and_stability_invariants(self) -> None:
        assert_max_heap([10, 8, 9, 3, 5, 7])
        with self.assertRaises(CheckFailure):
            assert_max_heap([10, 8, 12, 3])
        assert_min_heap([1, 4, 3, 7, 8, 5])
        with self.assertRaises(CheckFailure):
            assert_min_heap([5, 4, 3])

        counter = ComparisonCounter()
        orig = [
            TrackedRecord(2, 0, counter),
            TrackedRecord(1, 1, counter),
            TrackedRecord(2, 2, counter),
        ]
        self.assertEqual(counter.comparisons, 0)
        good_sorted = [orig[1], orig[0], orig[2]]
        assert_stable_sorted(orig, good_sorted)
        self.assertEqual(counter.comparisons, 0)
        self.assertTrue(orig[0] == orig[2])
        self.assertEqual(counter.comparisons, 1)

        unstable = [orig[1], orig[2], orig[0]]
        with self.assertRaises(CheckFailure):
            assert_stable_sorted(orig, unstable)

    def test_topological_order_invariant(self) -> None:
        edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
        assert_valid_topological_order(4, edges, [0, 1, 2, 3])
        assert_valid_topological_order(4, edges, [0, 2, 1, 3])
        with self.assertRaises(CheckFailure):
            assert_valid_topological_order(4, edges, [0, 3, 1, 2])
        with self.assertRaises(CheckFailure):
            assert_valid_topological_order(4, edges, [0, 1, 2])


class FileWatcherTests(unittest.TestCase):
    def test_detects_change_after_debounce(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.py"
            p.write_text("x = 1\n", encoding="utf-8")
            watcher = FileWatcher(p, poll_interval=0.05, debounce_sec=0.05)
            self.assertFalse(watcher.poll_changed())

            time.sleep(0.02)
            p.write_text("x = 22\n", encoding="utf-8")
            # First poll records pending signature
            self.assertFalse(watcher.poll_changed())
            time.sleep(0.08)
            self.assertTrue(watcher.poll_changed())
            # Subsequent poll with no new edit returns False
            self.assertFalse(watcher.poll_changed())


if __name__ == "__main__":
    unittest.main()
