"""Maintainer CI validator for dsalings.

Checks:
1. Manifest integrity: unique IDs, valid kind, 3 non-empty hints, files exist.
2. Initial exercises: every file in `exercises/` must FAIL without harness_error.
3. Reference solutions: every file in `solutions/` must PASS full 2-layer checks.
4. Academic expression lint: forbid Chinese exclamation marks, draft-doubt leaks,
   and colloquial/training-tone terms across student-visible files.
5. Optional `--graph <graph.yaml>`: cross-check node_id / module / lecture /
   slide_slug / textbook_ref against learn-platform's graph.yaml (pure stdlib).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from dsalings.manifest import VALID_KINDS, load_manifest  # noqa: E402
from dsalings.runner import run_exercise  # noqa: E402
from dsalings.terminal import init_terminal  # noqa: E402


_ACADEMIC_BANNED_RE = re.compile(
    r"！|刷题|刷绿|手写|铁律|教学坑|边界坑|幽灵键|守门员|拽回|塞进|"
    r"倾倒|倒进去|彻底消除|均摊|速查|踩坑|🎉|见题面"
)


def _check_academic_style(root: Path) -> list[str]:
    targets = [root / "README.md", root / "pyproject.toml", root / "exercises.toml"]
    for folder in ("dsalings", "exercises", "solutions", "checks"):
        targets.extend(sorted((root / folder).rglob("*.py")))

    issues: list[str] = []
    for path in targets:
        if not path.exists():
            continue
        rel = path.relative_to(root).as_posix()
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            m = _ACADEMIC_BANNED_RE.search(line)
            if m:
                issues.append(f"[academic] {rel}:{lineno} 命中禁用表述 {m.group(0)!r}")
            if path.name == "exercises.toml" and "？" in line:
                issues.append(f"[academic] {rel}:{lineno} hints/元数据含中文疑问号 '？'")
    return issues


def _parse_graph_nodes(graph_path: Path) -> dict[str, dict[str, str]]:
    text = graph_path.read_text(encoding="utf-8")
    blocks = re.split(r"\n  - id:\s*", text)[1:]
    nodes: dict[str, dict[str, str]] = {}
    for block in blocks:
        lines = block.splitlines()
        if not lines:
            continue
        node_id = lines[0].strip().strip("\"'")
        info: dict[str, str] = {"id": node_id}
        for line in lines[1:]:
            m = re.match(r"    (\w+):\s*(.*)", line)
            if m and m.group(1) in ("module", "lecture", "slidesPath", "textbookRef"):
                info[m.group(1)] = m.group(2).strip().strip("\"'")
        nodes[node_id] = info
    return nodes


def main(argv: list[str] | None = None) -> int:
    init_terminal()
    parser = argparse.ArgumentParser(description="Validate dsalings manifest, exercises, and solutions.")
    parser.add_argument("--graph", type=Path, help="Optional path to learn-platform graph.yaml")
    args = parser.parse_args(argv)

    course, exercises = load_manifest(REPO_ROOT)
    print(f"加载题库：{course.title}，共 {len(exercises)} 题")

    errors: list[str] = []

    # 1. Manifest metadata & file existence
    seen_ids: set[str] = set()
    for ex in exercises:
        if ex.id in seen_ids:
            errors.append(f"[manifest] 重复的题目 ID：{ex.id}")
        seen_ids.add(ex.id)
        if ex.kind not in VALID_KINDS:
            errors.append(f"[manifest] {ex.id} 的 kind 非法：{ex.kind!r}")
        if len(ex.hints) != 3 or any(not h.strip() for h in ex.hints):
            errors.append(f"[manifest] {ex.id} 必须包含 3 级非空 hints")
        for label, rel in (("exercise", ex.path), ("solution", ex.solution), ("check", ex.check)):
            if not (REPO_ROOT / rel).exists():
                errors.append(f"[manifest] {ex.id} 缺少 {label} 文件：{rel}")

    if errors:
        for err in errors:
            print(f"ERROR: {err}")
        return 1
    print(f"[1/4] 元数据完整性：{len(exercises)}/{len(exercises)} 通过")

    # 1b. Academic expression lint
    academic_issues = _check_academic_style(REPO_ROOT)
    if academic_issues:
        for err in academic_issues:
            print(f"ERROR: {err}")
        return 1
    print("[academic] 学术表达规范检查：0 项违规")

    # 2. Optional graph.yaml cross-check
    graph_checked = 0
    if args.graph is not None:
        if not args.graph.exists():
            print(f"ERROR: 未找到 graph.yaml：{args.graph}")
            return 1
        nodes = _parse_graph_nodes(args.graph)
        for ex in exercises:
            node = nodes.get(ex.node_id)
            if node is None:
                errors.append(f"[graph] {ex.id} 引用的 node_id 不存在：{ex.node_id}")
                continue
            if node.get("module") != ex.module:
                errors.append(
                    f"[graph] {ex.id} module 不一致：exercises.toml={ex.module}, graph.yaml={node.get('module')}"
                )
            if ex.kind != "quiz":
                if node.get("lecture") != ex.lecture:
                    errors.append(
                        f"[graph] {ex.id} lecture 不一致：exercises.toml={ex.lecture}, graph.yaml={node.get('lecture')}"
                    )
                slide_from_graph = node.get("slidesPath", "").strip("/")
                if slide_from_graph and slide_from_graph != ex.slide_slug.strip("/"):
                    errors.append(
                        f"[graph] {ex.id} slide_slug 不一致：{ex.slide_slug} vs {slide_from_graph}"
                    )
            graph_checked += 1
        if errors:
            for err in errors:
                print(f"ERROR: {err}")
            return 1
        print(f"[graph] 知识图谱锚点校核：{graph_checked}/{len(exercises)} 通过")

    # 3. Initial exercises must FAIL cleanly (no harness_error)
    init_fail_ok = 0
    for ex in exercises:
        res = run_exercise(REPO_ROOT, ex)
        if res.passed:
            errors.append(f"[initial] {ex.id} 初始题通过了校验，期望失败")
        elif res.stage == "harness_error":
            errors.append(f"[initial] {ex.id} 触发内部运行器错误：{res.message} | {res.detail}")
        else:
            init_fail_ok += 1
            print(f"  INIT-FAIL OK  {ex.id:<30} [{res.stage}] ({res.duration_ms} ms)")
    print(f"[2/4] 初始题必失败校验：{init_fail_ok}/{len(exercises)} 通过")

    # 4. Reference solutions must PASS cleanly
    sol_pass_ok = 0
    for ex in exercises:
        sol_path = REPO_ROOT / ex.solution
        res = run_exercise(REPO_ROOT, ex, target_override=sol_path)
        if not res.passed:
            errors.append(
                f"[solution] {ex.id} 参考解未通过 [{res.stage}]：{res.message}\n{res.detail}"
            )
        else:
            sol_pass_ok += 1
            print(f"  SOL-PASS  OK  {ex.id:<30} ({res.duration_ms} ms)")
    print(f"[3/4] 参考解必通过校验：{sol_pass_ok}/{len(exercises)} 通过")

    if errors:
        print("\n校验失败详情：")
        for err in errors:
            print(f"ERROR: {err}")
        return 1

    print("\n全部校验通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
