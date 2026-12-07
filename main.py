#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line (<= 280 characters), spoken by a quantum
computer, to entry.txt in the output directory.
"""

import argparse
import os
import sys
import tempfile

LINE = (
    "99.9% of my job is fixing errors I made 40 nanoseconds ago; "
    "the other 0.1% is pretending that was the plan."
)


def output_dir(cli_value):
    if cli_value:
        return cli_value
    env_value = os.environ.get("OUTPUT_DIR")
    if env_value:
        return env_value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=None)
    args = parser.parse_args()

    line = LINE.strip()
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"

    out = output_dir(args.output_dir)
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.txt")

    fd, tmp = tempfile.mkstemp(dir=out, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
