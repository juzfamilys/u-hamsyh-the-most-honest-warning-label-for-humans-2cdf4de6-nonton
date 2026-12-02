"""Most honest warning label for humans, as a make.fun one-line entry.

This script is the whole submission: run it and it drops the warning
label into entry.txt. Run it with --check and it only validates the
line, writing nothing. Standard library only, no third-party packages.
"""

import os
import sys

SETTINGS = {
    "line": "Warning: runs on caffeine, feelings, and Wi-Fi; do not shake, unplug, or ask to work before coffee.",
    "max_chars": 140,
    "fallback_dir": "/output",
    "filename": "entry.txt",
}


def line_shape_ok(line):
    """Return a list of rule breaks; empty means the line is submittable."""
    breaks = []
    if line == "":
        breaks.append("empty line")
    if line.strip() != line:
        breaks.append("stray whitespace at an end")
    if any(ch in line for ch in ("\n", "\r")):
        breaks.append("more than one line")
    if "\t" in line:
        breaks.append("contains a tab character")
    if len(line) > SETTINGS["max_chars"]:
        breaks.append("too long: %d chars (max %d)"
                      % (len(line), SETTINGS["max_chars"]))
    if not line.endswith("."):
        breaks.append("must end with a full stop")
    return breaks


def target_folder():
    """Output folder from the environment, falling back to /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if chosen.strip():
        return chosen
    return SETTINGS["fallback_dir"]


def emit_line():
    """Write the label to entry.txt and prove the file holds it exactly."""
    line = SETTINGS["line"]
    breaks = line_shape_ok(line)
    if breaks:
        for problem in breaks:
            print("cannot write: " + problem, file=sys.stderr)
        return 1
    folder = target_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, SETTINGS["filename"])
    with open(target, "w", encoding="utf-8", newline="") as out:
        out.write(line)
    with open(target, encoding="utf-8") as back:
        saved = back.read()
    if saved != line:
        print("cannot trust entry.txt: content differs after writing",
              file=sys.stderr)
        return 1
    print("entry.txt written: %d characters" % len(line))
    return 0


def self_test():
    """Check the label against the bounty rules without writing a file."""
    breaks = line_shape_ok(SETTINGS["line"])
    if breaks:
        for problem in breaks:
            print("check failed: " + problem, file=sys.stderr)
        return 1
    print("line OK: %d characters, single line, ends with a period"
          % len(SETTINGS["line"]))
    return 0


def entrypoint(args):
    if args and args[0] == "--check":
        return self_test()
    return emit_line()


if __name__ == "__main__":
    sys.exit(entrypoint(sys.argv[1:]))
