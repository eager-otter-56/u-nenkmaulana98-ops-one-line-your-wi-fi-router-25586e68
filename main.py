#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the single confession line to /output/entry.txt, honouring
--output and the MAKEFUN_OUTPUT_DIR environment variable.
"""

import argparse
import os
import sys
import tempfile

ENTRY = (
    "I die tonight because the couch cushions are eating my heat "
    "and your toddler's reset button taps with a pizza box make "
    "my antenna scream."
)


def output_path(args):
    if args.output:
        return args.output
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None,
                        help="path of the entry file to write")
    parser.add_argument("--input", default=None,
                        help="accepted for harness compatibility; unused")
    args = parser.parse_args(argv)

    # Gate guard: the sealed scorer accepts 1-280 UTF-8 characters,
    # not only white space. Fail loudly rather than write an invalid
    # entry if the embedded line is ever edited out of range.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise ValueError(
            "entry must be 1-280 non-blank characters, got %d" % len(ENTRY)
        )

    path = output_path(args)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    # Atomic write: write beside the target, then rename over it, so a
    # reader never sees a half-written entry.
    fd, tmp_path = tempfile.mkstemp(dir=parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
