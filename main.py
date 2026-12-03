#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

A disappointed alien tourist files a two-sentence one-star review of
planet Earth. The program holds the review as fixed data, checks it
against the bounty gate (UTF-8, 1-250 chars, at most two sentences),
and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic: no network, no clock, no randomness. The output file is
created mode 0644; the output directory itself is never chmodded.
"""

import os
import sys
from pathlib import Path

# Repo root, resolved from this file's own location, never from the
# process working directory (the grader runs with cwd / and the repo
# at /bot).
REPO_ROOT = Path(__file__).resolve().parent

GRIEVANCE = (
    "The shuttle was a metal box on wheels that stopped every three "
    "minutes for more shouting primates to squeeze in, and nobody "
    "offered me a seat despite my seven legs"
)
VERDICT = (
    "One star; the view was lovely, but a comet's parking meter "
    "treated me better"
)


def build_review() -> str:
    """Assemble the two-sentence review from its two parts."""
    first = GRIEVANCE.strip()
    second = VERDICT.strip()
    review = first + ". " + second + "."
    return review


def check_gate(review: str) -> None:
    """Enforce the sealed scorer's gate before writing anything."""
    review.encode("utf-8")  # raises on non-UTF-8 content
    if not (1 <= len(review) <= 250):
        raise SystemExit(f"review is {len(review)} chars, gate needs 1-250")
    if not review.strip():
        raise SystemExit("review is only whitespace")
    sentences = [s for s in review.split(".") if s.strip()]
    if len(sentences) > 2:
        raise SystemExit(f"review has {len(sentences)} sentences, max 2")
    if not review.endswith("."):
        raise SystemExit("review must end with a period")


def main() -> int:
    review = build_review()
    check_gate(review)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(review, encoding="utf-8")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
