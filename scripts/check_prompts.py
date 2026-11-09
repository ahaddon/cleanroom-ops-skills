#!/usr/bin/env python3
"""Check that builder prompts are defined once, in references/prompts.md, and referenced by ID.

Usage: scripts/check_prompts.py [repo_dir]
Exit 0 = PASS. Fails when:
  - a prompt ID (## P<n>) is defined more than once, or no prompts file exists;
  - a P<n> referenced in skills/ has no definition;
  - a defined prompt is never referenced (dead text);
  - a builder file quotes prompt text inline ("Prompt text, exactly") instead of referencing P<n>.
The runner's prompts are not yet under this check.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

BUILDER = Path("skills/cleanroom-question-builder")
PROMPTS = BUILDER / "references" / "prompts.md"
DEFINITION = re.compile(r"^## (P\d+) ", re.M)
REFERENCE = re.compile(r"\bP\d+\b")
INLINE_PROMPT = re.compile(r"Prompt text, exactly", re.I)


def main(root: Path) -> int:
    errs: list[str] = []
    prompts_file = root / PROMPTS
    if not prompts_file.exists():
        print(f"FAIL: missing {PROMPTS}")
        return 1
    text = prompts_file.read_text()
    defined = DEFINITION.findall(text)
    for pid in sorted(set(defined)):
        if defined.count(pid) > 1:
            errs.append(f"{pid} is defined {defined.count(pid)} times in {PROMPTS}")

    refs: dict[str, set[str]] = {}
    for md in sorted((root / "skills").rglob("*.md")):
        if md.resolve() == prompts_file.resolve():
            continue
        body = md.read_text()
        rel = str(md.relative_to(root))
        if BUILDER.as_posix() in rel and INLINE_PROMPT.search(body):
            errs.append(f"{rel} quotes prompt text inline; reference its P<n> ID instead")
        for pid in set(REFERENCE.findall(body)):
            refs.setdefault(pid, set()).add(str(md.relative_to(root)))

    for pid in sorted(refs):
        if pid not in defined and pid.startswith("P"):
            # Only flag IDs in the builder's own files; other skills may use P-numbers for other things.
            files = refs[pid]
            if any(str(BUILDER) in f for f in files):
                errs.append(f"{pid} is referenced in {sorted(files)} but not defined in {PROMPTS}")
    for pid in sorted(set(defined)):
        if pid not in refs:
            errs.append(f"{pid} is defined in {PROMPTS} but never referenced")

    if errs:
        print("FAIL")
        for e in errs:
            print(" - " + e)
        return 1
    print(f"PASS ({len(set(defined))} prompts)")
    return 0


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    sys.exit(main(root))
