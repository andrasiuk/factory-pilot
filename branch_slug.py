#!/usr/bin/env python3
"""Convert a title to an ASCII branch-name component without external effects."""

import argparse
import re
import sys

MAX_LENGTH = 48
EMPTY_TITLE_ERROR = "title must contain an ASCII letter or digit"


def slugify(title: str) -> str:
    """Normalize a string per PILOT-BR-001, rejecting empty ASCII content."""
    slug = re.sub(r"[^A-Za-z0-9]+", "-", title).lower().strip("-")
    if not slug:
        raise ValueError(EMPTY_TITLE_ERROR)
    return slug[:MAX_LENGTH].rstrip("-")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title", help="Task title; use -- before a leading hyphen")
    args = parser.parse_args(argv)
    try:
        slug = slugify(args.title)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(slug)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
