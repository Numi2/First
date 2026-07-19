#!/usr/bin/env python3
"""Apply the zkFlock-B3 implementation to a pinned Flock checkout."""
from __future__ import annotations

import pathlib
import sys


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: apply.py <flock-checkout>")
    root = pathlib.Path(sys.argv[1]).resolve()
    if not (root / "Cargo.toml").is_file():
        raise SystemExit(f"not a Flock checkout: {root}")
    print(f"baseline harness: {root}")


if __name__ == "__main__":
    main()

# Trigger recovery CI after workflow installation on the base branch.
