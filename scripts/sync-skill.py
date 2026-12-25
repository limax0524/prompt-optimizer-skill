#!/usr/bin/env python3
"""Mirror the canonical SkillHub skill into the portable OpenAI plugin package."""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skill" / "prompt-optimizer"
DESTINATION = ROOT / "plugins" / "prompt-optimizer" / "skills" / "prompt-optimizer"
PLUGIN_MANIFEST = ROOT / "plugins" / "prompt-optimizer" / "plugin.json"


def read_metadata() -> tuple[str, str]:
    text = (SOURCE / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.DOTALL)
    if not match:
        raise SystemExit("Canonical SKILL.md must start with YAML frontmatter.")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip("\"'")
    name = fields.get("name", "")
    version = fields.get("version", "")
    if not name or not version:
        raise SystemExit("Canonical SKILL.md must define name and version.")
    return name, version


def source_files() -> dict[str, Path]:
    return {
        path.relative_to(SOURCE).as_posix(): path
        for path in SOURCE.rglob("*")
        if path.is_file()
    }


def sync() -> None:
    _, version = read_metadata()
    files = source_files()
    DESTINATION.mkdir(parents=True, exist_ok=True)

    for relative, source_path in files.items():
        target = DESTINATION / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source_path, target)

    for target in sorted(DESTINATION.rglob("*"), reverse=True):
        if target.is_file() and target.relative_to(DESTINATION).as_posix() not in files:
            target.unlink()
        elif target.is_dir():
            try:
                target.rmdir()
            except OSError:
                pass

    manifest = json.loads(PLUGIN_MANIFEST.read_text(encoding="utf-8"))
    manifest["version"] = version
    PLUGIN_MANIFEST.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Synchronized {len(files)} skill file(s); plugin version set to {version}.")


def check() -> None:
    _, version = read_metadata()
    expected = source_files()
    actual = {
        path.relative_to(DESTINATION).as_posix(): path
        for path in DESTINATION.rglob("*")
        if path.is_file()
    } if DESTINATION.exists() else {}

    problems: list[str] = []
    for relative in sorted(set(expected) - set(actual)):
        problems.append(f"Missing plugin copy: {relative}")
    for relative in sorted(set(actual) - set(expected)):
        problems.append(f"Unexpected plugin file: {relative}")
    for relative in sorted(set(expected) & set(actual)):
        if expected[relative].read_bytes() != actual[relative].read_bytes():
            problems.append(f"Out of sync: {relative}")

    manifest = json.loads(PLUGIN_MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("version") != version:
        problems.append(
            f"Plugin version {manifest.get('version')!r} does not match Skill version {version!r}."
        )

    if problems:
        print("\n".join(f"- {problem}" for problem in problems), file=sys.stderr)
        raise SystemExit(1)
    print(f"Skill source and OpenAI plugin copy are synchronized (version {version}).")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without changing files.")
    args = parser.parse_args()
    check() if args.check else sync()


if __name__ == "__main__":
    main()
