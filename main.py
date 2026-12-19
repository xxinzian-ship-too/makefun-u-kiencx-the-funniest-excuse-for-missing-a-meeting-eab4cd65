#!/usr/bin/env python3
"""Missing-a-meeting excuse entry, handwritten dec19.

Emits one sentence to entry.txt under MAKEFUN_OUTPUT_DIR (default
/output), after checking it fits the 150 character gate.
"""
import os
import sys
from pathlib import Path

LINE = "Sorry, my calendar reminded me so confidently about tomorrow that I believed it over today."
LIMIT = 150  # characters allowed for this excuse


def validate(line):
    """Raise ValueError unless line is a single in-limit sentence."""
    if not line.strip():
        raise ValueError("line is empty")
    if len(line) > LIMIT:
        raise ValueError("line has %d chars, over %d" % (len(line), LIMIT))
    if line.count("\n"):
        raise ValueError("line must not contain newlines")
    line.encode("utf-8")  # must be encodable
    return line


def output_path():
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return base / "entry.txt"


def write_line(line, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".part")
    tmp.write_text(line + "\n", encoding="utf-8", newline="\n")
    tmp.replace(path)
    if path.read_text(encoding="utf-8") != line + "\n":
        raise IOError("read-back mismatch for %s" % path)


def main():
    try:
        line = validate(LINE)
        path = output_path()
        write_line(line, path)
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
