"""Keeps the test and agent eval counts in README.md in step with the repo.

Usage: uv run python scripts/readme-counts.py           fails if README.md is out of date
       uv run python scripts/readme-counts.py --write   updates README.md
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
EVALS = ROOT / ".claude" / "evals" / "cases.json"


def pytest_count() -> int:
    out = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "--collect-only",
            "-q",
            "--no-cov",
            "-p",
            "no:cacheprovider",
        ],
        cwd=ROOT,
        capture_output=True,
        encoding="utf-8",
        check=True,
    ).stdout
    return int(re.findall(r"^(\d+) tests? collected", out, re.M)[-1])


def counts() -> dict[str, int]:
    evals = len(json.loads(EVALS.read_text(encoding="utf-8"))["cases"])
    return {"tests": pytest_count(), "evals": evals}


def render(text: str, c: dict[str, int]) -> str:
    subs = [
        (r"tests-\d+%20pytest", f"tests-{c['tests']}%20pytest"),
        (r"agent%20evals-\d+%20cases", f"agent%20evals-{c['evals']}%20cases"),
        (r"\| \d+ pytest tests", f"| {c['tests']} pytest tests"),
        (r"\| \d+ cases that ask", f"| {c['evals']} cases that ask"),
    ]
    for pattern, repl in subs:
        text = re.sub(pattern, repl, text)
    return text


def main(args: list[str]) -> int:
    c = counts()
    summary = f"{c['tests']} pytest tests, {c['evals']} agent evals"
    old = README.read_text(encoding="utf-8")
    new = render(old, c)
    if "--write" in args:
        README.write_text(new, encoding="utf-8")
        print(f"README.md: {summary}")
        return 0
    if new != old:
        print(f"README.md counts are out of date ({summary}); run with --write.")
        return 1
    print(f"README.md counts match ({summary})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
