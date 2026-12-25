#!/usr/bin/env python3
"""Build a ZIP with the portable OpenAI plugin at the archive root."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_ROOT = ROOT / "plugins" / "prompt-optimizer"
DIST = ROOT / "dist"


def main() -> None:
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate-package.py")],
        cwd=ROOT,
        check=True,
    )
    manifest = json.loads((PLUGIN_ROOT / "plugin.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    DIST.mkdir(exist_ok=True)
    archive = DIST / f"prompt-optimizer-openai-plugin-{version}.zip"

    with ZipFile(archive, "w", compression=ZIP_DEFLATED) as package:
        for path in sorted(PLUGIN_ROOT.rglob("*")):
            if path.is_file():
                package.write(path, path.relative_to(PLUGIN_ROOT).as_posix())

    with ZipFile(archive, "r") as package:
        names = set(package.namelist())
        required = {"plugin.json", "skills/prompt-optimizer/SKILL.md"}
        if not required.issubset(names):
            raise SystemExit(f"Built ZIP is missing required files: {sorted(required - names)}")
        if any(name.startswith("prompt-optimizer/") for name in names):
            raise SystemExit("Plugin files must be at the ZIP root, not inside an extra wrapper directory.")

    print(f"Created {archive.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
