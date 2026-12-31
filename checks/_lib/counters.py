"""Deterministic operation-count probes for DSA complexity verification."""

from __future__ import annotations

from typing import Any, Generic, TypeVar

T = TypeVar("T")


class ComparisonCounter:
    """Shared counter incremented by `TrackedInt` comparisons."""

    def __init__(self) -> None:
        self.comparisons = 0

    def reset(self) -> None:
        self.comparisons = 0


class TrackedInt:
    """Integer wrapper that counts every comparison deterministically."""

    __slots__ = ("value", "_counter")

    def __init__(self, value: int, counter: ComparisonCounter) -> None:
        self.value = int(value)
        self._counter = counter

    def _unwrap(self, other: object) -> int | None:
        if isinstance(other, TrackedInt):
            return other.value
        if isinstance(other, int) and not isinstance(other, bool):
            return other
        return None

    def __lt__(self, other: object) -> bool:
        rhs = self._unwrap(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.value < rhs

    def __le__(self, other: object) -> bool:
        rhs = self._unwrap(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.value <= rhs

    def __gt__(self, other: object) -> bool:
        rhs = self._unwrap(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.value > rhs

    def __ge__(self, other: object) -> bool:
        rhs = self._unwrap(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.value >= rhs

    def __eq__(self, other: object) -> bool:
        rhs = self._unwrap(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.value == rhs

    def __ne__(self, other: object) -> bool:
        rhs = self._unwrap(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.value != rhs

    def __hash__(self) -> int:
        return hash(self.value)

    def __int__(self) -> int:
        return self.value

    def __repr__(self) -> str:
        return f"TrackedInt({self.value})"


class TrackedRecord:
    """Record ordered strictly by `.key` while retaining original index `.tag`.

    Enables simultaneous deterministic testing of sorting stability and
    key-comparison counts without inflating the counter during assertions.
    """

    __slots__ = ("key", "tag", "_counter")

    def __init__(self, key: int, tag: int, counter: ComparisonCounter) -> None:
        self.key = int(key)
        self.tag = int(tag)
        self._counter = counter

    def _unwrap_key(self, other: object) -> int | None:
        if isinstance(other, TrackedRecord):
            return other.key
        return None

    def __lt__(self, other: object) -> bool:
        rhs = self._unwrap_key(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.key < rhs

    def __le__(self, other: object) -> bool:
        rhs = self._unwrap_key(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.key <= rhs

    def __gt__(self, other: object) -> bool:
        rhs = self._unwrap_key(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.key > rhs

    def __ge__(self, other: object) -> bool:
        rhs = self._unwrap_key(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.key >= rhs

    def __eq__(self, other: object) -> bool:
        rhs = self._unwrap_key(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.key == rhs

    def __ne__(self, other: object) -> bool:
        rhs = self._unwrap_key(other)
        if rhs is None:
            return NotImplemented
        self._counter.comparisons += 1
        return self.key != rhs

    def __repr__(self) -> str:
        return f"TrackedRecord(key={self.key}, tag={self.tag})"


class TrackedArray(Generic[T]):
    """Fixed-capacity 0-based array wrapper counting reads and writes."""

    def __init__(self, data: list[T]) -> None:
        self._data: list[T] = list(data)
        self.capacity = len(self._data)
        self.reads = 0
        self.writes = 0

    def _check_index(self, index: int) -> None:
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError(f"数组下标必须为整数，收到：{type(index).__name__}")
        if index < 0 or index >= self.capacity:
            raise IndexError(f"数组下标越界：{index}（合法范围 0..{self.capacity - 1}）")

    def __len__(self) -> int:
        return self.capacity

    def __getitem__(self, index: int) -> T:
        self._check_index(index)
        self.reads += 1
        return self._data[index]

    def __setitem__(self, index: int, value: T) -> None:
        self._check_index(index)
        self.writes += 1
        self._data[index] = value

    def reset_stats(self) -> None:
        self.reads = 0
        self.writes = 0

    def snapshot(self) -> list[T]:
        return list(self._data)


class CallTracker:
    """Context manager wrapping a module-level function to count calls & depth."""

    def __init__(self, module: Any, func_name: str) -> None:
        self.module = module
        self.func_name = func_name
        self.calls = 0
        self.max_depth = 0
        self._depth = 0
        self._orig: Any = None

    def reset(self) -> None:
        self.calls = 0
        self.max_depth = 0
        self._depth = 0

    def __enter__(self) -> "CallTracker":
        orig = getattr(self.module, self.func_name)
        self._orig = orig
        tracker = self

        def wrapped(*args: Any, **kwargs: Any) -> Any:
            tracker.calls += 1
            tracker._depth += 1
            if tracker._depth > tracker.max_depth:
                tracker.max_depth = tracker._depth
            try:
                return orig(*args, **kwargs)
            finally:
                tracker._depth -= 1

        setattr(self.module, self.func_name, wrapped)
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        if self._orig is not None:
            setattr(self.module, self.func_name, self._orig)
