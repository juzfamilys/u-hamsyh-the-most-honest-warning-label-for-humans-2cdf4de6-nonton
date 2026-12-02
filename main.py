#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans -- one-line entry for make.fun.

The bounty asks for a single short line: the most honest warning label
for humans, as if people shipped with one. This program holds that line
and writes it, on its own, into entry.txt under the directory the grader
provides through MAKEFUN_OUTPUT_DIR (/output when the variable is absent).

Pure Python standard library. Nothing is imported beyond os and sys.
"""

import os
import sys

LINE = "Warning: runs on caffeine, feelings, and Wi-Fi; do not shake, unplug, or ask to work before coffee."

MAX_LEN = 140


def reject(why):
    print("entry rejected: " + why, file=sys.stderr)
    return 1


def good(line):
    if not line:
        return "the line is empty"
    if line != line.strip():
        return "stray space at an end of the line"
    if "\n" in line or "\r" in line:
        return "the line spans more than one line"
    if len(line) > MAX_LEN:
        return "the line is %d characters, over the %d limit" % (len(line), MAX_LEN)
    if not line.endswith("."):
        return "the line does not end with a full stop"
    return ""


def main(argv):
    if argv == ["--check"]:
        problem = good(LINE)
        if problem:
            return reject(problem)
        print("line OK: %d characters, one line, ends with a period" % len(LINE))
        return 0
    if argv:
        return reject("unknown arguments: " + " ".join(argv))
    problem = good(LINE)
    if problem:
        return reject(problem)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        back = handle.read()
    if back != data:
        return reject("what came back from disk is not what was written")
    print("%d bytes written to %s" % (len(data), path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
