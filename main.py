"""Sandbox entrypoint for the prediction market momentum bot (Python 3.13, stdlib only).

The grading sandbox has no network and no secrets, so this entrypoint does one
job: copy the signed PREDICTED.json bind receipt from the repository root to
/output/PREDICTED.json, where the grader reads which predicted.gg agent this
entry races. The live bot itself runs elsewhere (python/main.py) with its API
key in the local environment.
"""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import sys


def receipt_paths() -> tuple[Path, Path]:
    """Where the bind receipt sits in the repo, and where the grader wants it."""
    repo_root = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output_root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return repo_root / "PREDICTED.json", output_root / "PREDICTED.json"


def main() -> int:
    source, destination = receipt_paths()
    destination.parent.mkdir(parents=True, exist_ok=True)
    try:
        shutil.copyfile(source, destination)
    except OSError as exc:
        print(f"could not copy {source} to {destination}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
