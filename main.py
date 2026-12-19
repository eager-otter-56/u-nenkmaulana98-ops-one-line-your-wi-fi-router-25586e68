#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the single confession line to the requested output location.
Plain open() only -- no mkstemp/os.replace, so the file is never left
with restrictive 0600 permissions that the grader cannot read.
"""
import argparse
import os
import sys

ENTRY = (
    "I die tonight because the couch cushions are eating my heat and "
    "your toddler's reset button taps with a pizza box make my antenna scream."
)


def resolve_output(output_arg):
    if output_arg:
        if output_arg.endswith(".txt"):
            return output_arg
        return os.path.join(output_arg, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the router confession line.")
    parser.add_argument("--output", default=None, help="Output file (.txt) or directory.")
    parser.add_argument("--input", default=None, help="Accepted for contract compatibility; unused.")
    args = parser.parse_args(argv)

    text = ENTRY.strip()
    if not (1 <= len(text) <= 280) or not text.strip():
        raise ValueError("entry must be 1-280 non-blank characters")
    text.encode("utf-8")  # validate UTF-8 encodability
    path = resolve_output(args.output)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
