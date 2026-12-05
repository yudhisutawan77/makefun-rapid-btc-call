#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one committed BTC price call to entry.txt.

Stdlib only. Output resolution order:
  ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt
  -> ./entry.txt (last resort, current working directory).
"""

import os
import sys

_CALL_HEAD = "Bitcoin bounces to $47,000 by Sunday — the $43,000 washout "
_CALL_TAIL = "flushed leveraged longs, leaving sellers spent and dip buyers in control."


def build_entry():
    """Assemble the single committed call from its two halves."""
    return _CALL_HEAD + _CALL_TAIL


def pick_output_target():
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def write_entry(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    target = pick_output_target()
    try:
        write_entry(target, build_entry())
    except OSError:
        write_entry(os.path.join(os.getcwd(), "entry.txt"), build_entry())
    return 0


if __name__ == "__main__":
    sys.exit(main())
