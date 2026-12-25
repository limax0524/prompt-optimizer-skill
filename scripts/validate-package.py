#!/usr/bin/env python3
"""Validate the shared SkillHub source and ChatGPT/Codex plugin package."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skill" / "prompt-optimizer"
PLUGIN_ROOT = ROOT / "plugins" / "prompt-optimizer"
PLUGIN_SKILL = PLUGIN_ROOT / "skills" / "prompt-optimizer"
MANIFEST_PATH = PLUGIN_ROOT / "plugin.json"
MARKETPLACE_PATH = ROOT / ".agents" / "plugins" / "marketplace.json"
EXPECTED_SLUG = "prompt-optimizer-limax0524"
EXPECTED_REPOSITORY = "https://github.com/limax0524/prompt-optimizer-skill"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.DOTALL)
    if not match:
        fail(f"{path.relative_to(ROOT)} must start with YAML frontmatter.")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip("\"'")
    return fields


def file_map(directory: Path) -> dict[str, Path]:
    if not directory.is_dir():
        fail(f"Required directory is missing: {directory.relative_to(ROOT)}")
    return {
        path.relative_to(directory).as_posix(): path
        for path in directory.rglob("*")
        if path.is_file()
    }


def main() -> None:
    source_skill = SOURCE / "SKILL.md"
    if not source_skill.is_file():
        fail("Canonical SkillHub SKILL.md is missing.")

    metadata = read_frontmatter(source_skill)
    required = ("name", "description", "slug", "displayName", "version", "summary", "license")
    missing = [key for key in required if not metadata.get(key)]
    if missing:
        fail("Missing SkillHub frontmatter fields: " + ", ".join(missing))
    if metadata["name"] != "prompt-optimizer":
        fail("Unexpected skill name.")
    if metadata["slug"] != EXPECTED_SLUG:
        fail("The SkillHub slug must remain stable.")
    if not re.fullmatch(r"\d+\.\d+\.\d+", metadata["version"]):
        fail("Skill version must use SemVer (for example, 1.1.0).")

    source_files = file_map(SOURCE)
    plugin_files = file_map(PLUGIN_SKILL)
    if set(source_files) != set(plugin_files):
        missing_copy = sorted(set(source_files) - set(plugin_files))
        extra_copy = sorted(set(plugin_files) - set(source_files))
        fail(f"Skill package file list differs. Missing={missing_copy}; extra={extra_copy}.")
    for relative, source_path in source_files.items():
        if source_path.read_bytes() != plugin_files[relative].read_bytes():
            fail(f"Plugin copy is not identical to canonical source: {relative}")

    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"Cannot read valid plugin.json: {error}")
    if manifest.get("$schema") != "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json":
        fail("plugin.json must declare the portable Agent Plugins schema.")
    if manifest.get("name") != metadata["name"]:
        fail("Plugin name must match the canonical skill name.")
    if manifest.get("version") != metadata["version"]:
        fail("Plugin version must match the canonical SkillHub skill version.")
    if not manifest.get("description"):
        fail("Plugin description is required.")

    openai_extension = manifest.get("extensions", {}).get("com.openai", {})
    if openai_extension.get("onboardingSkill") != "./skills/prompt-optimizer/SKILL.md":
        fail("OpenAI onboardingSkill must point to the packaged prompt-optimizer SKILL.md.")
    interface = openai_extension.get("interface", {})
    if interface.get("displayName") != metadata["displayName"]:
        fail("OpenAI displayName must match the SkillHub displayName.")
    if not interface.get("shortDescription") or not interface.get("longDescription"):
        fail("OpenAI shortDescription and longDescription are required.")
    if not interface.get("defaultPrompt"):
        fail("Add at least one representative defaultPrompt.")

    try:
        marketplace = json.loads(MARKETPLACE_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"Cannot read valid marketplace.json: {error}")
    entries = marketplace.get("plugins", [])
    entry = next((item for item in entries if item.get("name") == "prompt-optimizer"), None)
    if not entry:
        fail("The Git-backed marketplace must list prompt-optimizer.")
    source = entry.get("source", {})
    if (
        source.get("source") != "git-subdir"
        or source.get("url") != EXPECTED_REPOSITORY + ".git"
        or source.get("path") != "./plugins/prompt-optimizer"
        or source.get("ref") != "main"
    ):
        fail("Marketplace source must point to the OpenAI plugin directory on main.")

    print(
        f"Validation passed: SkillHub source, portable OpenAI plugin, marketplace, "
        f"and {len(source_files)} synchronized skill file(s), version {metadata['version']}."
    )


if __name__ == "__main__":
    main()
