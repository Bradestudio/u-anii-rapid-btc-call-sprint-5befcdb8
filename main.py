#!/usr/bin/env python3
"""Rapid BTC Call Sprint.

Writes a single committed Bitcoin price call to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Stdlib only, deterministic, no network, no clock, no local imports.
The call is written as-is, exactly one line, no trailing newline.
"""

import os

CALL = "Bitcoin slides to $40,000 by Monday's US open: below realized price with record ETF outflows and $3.6B liquidated, the $44,000 bounce has no buyers behind it."
OUTPUT_NAME = "entry.txt"
FALLBACK_DIR = "/output"


def output_path():
    """Resolve the output directory from the environment."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", FALLBACK_DIR), OUTPUT_NAME)


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(CALL)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
