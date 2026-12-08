#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when that variable is set).
"""

import os
import sys

# The entry: one sentence, written to make a complete stranger smile.
# Warmth first, a wink second — a tiny kindness delivered with a smile,
# and a small joke tucked in so the warmth does not feel like a greeting card.
SENTENCE = (
    "Somewhere between your first coffee and your last errand today, "
    "I hope a small, completely undeserved good thing finds you — "
    "the universe owes you one, and I already filed the paperwork."
)


def output_path() -> str:
    """Return the path of the entry file."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    # Report only the length, never the sentence itself.
    print(f"Wrote {len(SENTENCE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
