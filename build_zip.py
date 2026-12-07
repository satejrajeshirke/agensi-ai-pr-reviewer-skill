"""Packages the Agensi PR Reviewer skill into dist/agensi-ai-pr-reviewer-skill.zip."""

from __future__ import annotations

from pathlib import Path
import zipfile


INCLUDE_PATHS = ["SKILL.md", "scripts/review_diff.py"]


def build_package(root: Path | None = None) -> Path:
    base = root or Path(__file__).resolve().parent
    dist_dir = base / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)
    zip_path = dist_dir / "agensi-ai-pr-reviewer-skill.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel in INCLUDE_PATHS:
            zf.write(base / rel, arcname=rel)
    return zip_path


if __name__ == "__main__":
    out = build_package()
    print(f"Built {out}")
