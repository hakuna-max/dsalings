"""Declarative manifest loader (`exercises.toml`) with Python 3.10 fallback."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

KIND_LABELS = {
    "bugfix": "改错",
    "skeleton": "填空",
    "trace": "计数实验",
    "quiz": "综合 Quiz",
}

VALID_KINDS = frozenset(KIND_LABELS.keys())


@dataclass(frozen=True)
class CourseMeta:
    title: str
    learn_base_url: str
    slides_base_url: str


@dataclass(frozen=True)
class Exercise:
    id: str
    title: str
    module: str
    lecture: str
    slide_slug: str
    node_id: str
    textbook_ref: str
    kind: str
    path: str
    solution: str
    check: str
    timeout_sec: float
    forbidden_calls: tuple[str, ...]
    hints: tuple[str, ...]

    @property
    def kind_label(self) -> str:
        return KIND_LABELS.get(self.kind, self.kind)

    def learn_url(self, course: CourseMeta) -> str:
        base = course.learn_base_url.rstrip("/")
        return f"{base}/{self.node_id}"

    def slides_url(self, course: CourseMeta) -> str:
        base = course.slides_base_url.rstrip("/")
        return f"{base}/{self.slide_slug.strip('/')}/"


def _strip_toml_comment(line: str) -> str:
    """Strip trailing `# ...` comment outside quoted strings."""
    in_basic = False
    in_literal = False
    escaped = False
    for idx, ch in enumerate(line):
        if in_basic:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_basic = False
        elif in_literal:
            if ch == "'":
                in_literal = False
        else:
            if ch == '"':
                in_basic = True
            elif ch == "'":
                in_literal = True
            elif ch == "#":
                return line[:idx]
    return line


def _parse_basic_string(raw: str) -> str:
    out: list[str] = []
    i = 0
    length = len(raw)
    escapes = {
        "n": "\n",
        "t": "\t",
        "r": "\r",
        "\\": "\\",
        '"': '"',
        "b": "\b",
        "f": "\f",
    }
    while i < length:
        ch = raw[i]
        if ch == "\\":
            i += 1
            if i >= length:
                raise ValueError("Invalid trailing backslash in TOML string")
            esc = raw[i]
            if esc in escapes:
                out.append(escapes[esc])
            elif esc == "u" and i + 4 < length:
                out.append(chr(int(raw[i + 1 : i + 5], 16)))
                i += 4
            elif esc == "U" and i + 8 < length:
                out.append(chr(int(raw[i + 1 : i + 9], 16)))
                i += 8
            else:
                raise ValueError(f"Unsupported TOML escape sequence: \\{esc}")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def _split_array_items(raw: str) -> list[str]:
    """Split a TOML array body on commas outside strings."""
    items: list[str] = []
    buf: list[str] = []
    in_basic = False
    in_literal = False
    escaped = False
    for ch in raw:
        if in_basic:
            buf.append(ch)
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_basic = False
        elif in_literal:
            buf.append(ch)
            if ch == "'":
                in_literal = False
        else:
            if ch == '"':
                in_basic = True
                buf.append(ch)
            elif ch == "'":
                in_literal = True
                buf.append(ch)
            elif ch == ",":
                token = "".join(buf).strip()
                if token:
                    items.append(token)
                buf = []
            else:
                buf.append(ch)
    tail = "".join(buf).strip()
    if tail:
        items.append(tail)
    return items


def _parse_value(raw: str) -> Any:
    val = raw.strip()
    if val.startswith('"') and val.endswith('"') and len(val) >= 2:
        return _parse_basic_string(val[1:-1])
    if val.startswith("'") and val.endswith("'") and len(val) >= 2:
        return val[1:-1]
    if val == "true":
        return True
    if val == "false":
        return False
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_parse_value(item) for item in _split_array_items(inner)]
    try:
        if any(c in val for c in (".", "e", "E")):
            return float(val.replace("_", ""))
        return int(val.replace("_", ""))
    except ValueError as exc:
        raise ValueError(f"Unsupported TOML value: {val!r}") from exc


def _array_bracket_balance(text: str) -> int:
    """Count unmatched `[` minus `]` outside quoted strings."""
    balance = 0
    in_basic = False
    in_literal = False
    escaped = False
    for ch in text:
        if in_basic:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_basic = False
        elif in_literal:
            if ch == "'":
                in_literal = False
        else:
            if ch == '"':
                in_basic = True
            elif ch == "'":
                in_literal = True
            elif ch == "[":
                balance += 1
            elif ch == "]":
                balance -= 1
    return balance


def parse_toml_fallback(text: str) -> dict[str, Any]:
    """Minimal pure-stdlib TOML parser for Python 3.10 compatibility.

    Supports `[table]`, `[[array_of_tables]]`, basic/literal strings, ints,
    floats, booleans, and single/multiline arrays.
    """
    data: dict[str, Any] = {}
    current: dict[str, Any] = data
    lines = text.splitlines()
    idx = 0
    while idx < len(lines):
        stripped = _strip_toml_comment(lines[idx]).strip()
        idx += 1
        if not stripped:
            continue
        if stripped.startswith("[[") and stripped.endswith("]]"):
            key = stripped[2:-2].strip()
            bucket = data.setdefault(key, [])
            if not isinstance(bucket, list):
                raise ValueError(f"TOML key {key!r} is not an array of tables")
            table: dict[str, Any] = {}
            bucket.append(table)
            current = table
            continue
        if stripped.startswith("[") and stripped.endswith("]"):
            key = stripped[1:-1].strip()
            table = data.setdefault(key, {})
            if not isinstance(table, dict):
                raise ValueError(f"TOML key {key!r} is not a table")
            current = table
            continue
        if "=" not in stripped:
            raise ValueError(f"Invalid TOML line: {stripped!r}")
        key, raw_val = stripped.split("=", 1)
        key = key.strip()
        raw_val = raw_val.strip()
        if raw_val.startswith("[") and _array_bracket_balance(raw_val) > 0:
            chunks = [raw_val]
            balance = _array_bracket_balance(raw_val)
            while balance > 0 and idx < len(lines):
                nxt = _strip_toml_comment(lines[idx]).strip()
                idx += 1
                if not nxt:
                    continue
                chunks.append(nxt)
                balance += _array_bracket_balance(nxt)
            if balance != 0:
                raise ValueError(f"Unclosed TOML array for key {key!r}")
            raw_val = " ".join(chunks)
        current[key] = _parse_value(raw_val)
    return data


def _loads_toml(text: str) -> dict[str, Any]:
    try:
        import tomllib  # Python 3.11+
    except ModuleNotFoundError:
        return parse_toml_fallback(text)
    return tomllib.loads(text)


def load_manifest(root: Path) -> tuple[CourseMeta, list[Exercise]]:
    """Load and validate `exercises.toml` from repository root."""
    manifest_path = root / "exercises.toml"
    if not manifest_path.exists():
        raise FileNotFoundError(f"未找到题库索引文件：{manifest_path}")
    raw = _loads_toml(manifest_path.read_text(encoding="utf-8"))
    course_raw = raw.get("course", {})
    course = CourseMeta(
        title=str(course_raw.get("title", "数据结构与算法（DSA）")),
        learn_base_url=str(course_raw.get("learn_base_url", "")),
        slides_base_url=str(course_raw.get("slides_base_url", "")),
    )

    exercises: list[Exercise] = []
    for entry in raw.get("exercises", []):
        ex = Exercise(
            id=str(entry["id"]),
            title=str(entry["title"]),
            module=str(entry["module"]),
            lecture=str(entry["lecture"]),
            slide_slug=str(entry["slide_slug"]),
            node_id=str(entry["node_id"]),
            textbook_ref=str(entry["textbook_ref"]),
            kind=str(entry["kind"]),
            path=str(entry["path"]),
            solution=str(entry["solution"]),
            check=str(entry["check"]),
            timeout_sec=float(entry.get("timeout_sec", 2.0)),
            forbidden_calls=tuple(str(x) for x in entry.get("forbidden_calls", [])),
            hints=tuple(str(h) for h in entry.get("hints", [])),
        )
        exercises.append(ex)
    return course, exercises
