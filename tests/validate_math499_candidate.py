from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    ".gitignore",
    "requirements.txt",
    "AGENTS.md",
    "notebooks/SPX Daily Prediction.ipynb",
    "notebooks/BTC Daily Prediction.ipynb",
    "notebooks/US30 Daily Prediction.ipynb",
    "notebooks/Daily GBPUSD.ipynb",
]
FORBIDDEN_PATTERNS = [
    re.compile(r"api" + r"[_ -]?key\s*=\s*['\"][^'\"]+['\"]", re.IGNORECASE),
    re.compile(r"pYFTtRWZyKiAdj0BZDCXgcnRYDWeHlSS"),
    re.compile("/" + "Users/"),
    re.compile(r"access[_ -]?token", re.IGNORECASE),
    re.compile(r"password\s*=", re.IGNORECASE),
]


def cell_text(cell: dict) -> str:
    source = cell.get("source", "")
    if isinstance(source, list):
        return "".join(source)
    return str(source)


def main() -> None:
    errors: list[str] = []
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"missing required file: {rel}")

    for notebook in (ROOT / "notebooks").glob("*.ipynb"):
        data = json.loads(notebook.read_text(encoding="utf-8", errors="ignore"))
        cells = data.get("cells", [])
        if not cells:
            errors.append(f"{notebook.name}: no cells")
        for cell in cells:
            text = cell_text(cell)
            for pattern in FORBIDDEN_PATTERNS:
                if pattern.search(text):
                    errors.append(f"{notebook.name}: forbidden pattern {pattern.pattern}")
            if cell.get("cell_type") == "code":
                if cell.get("outputs"):
                    errors.append(f"{notebook.name}: code cell still has outputs")
                if cell.get("execution_count") is not None:
                    errors.append(f"{notebook.name}: execution_count not cleared")

    if errors:
        print("MATH 499 candidate validation failed")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)
    print("MATH 499 candidate validation passed")


if __name__ == "__main__":
    main()
