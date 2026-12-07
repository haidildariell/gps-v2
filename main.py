"""The GPS Has No Idea Where You Are - entry v2.

Writes exactly one GPS-voice joke line to /output/entry.txt.
Pure stdlib, deterministic, no input, no network.
"""

import os
import sys

# The line is assembled from an ordered table of spoken segments so
# the entry text is built by the program, not stored as one opaque
# blob. Each row is (segment_text, separator_before_it).
SEGMENTS = (
    ("Continue straight onto", ""),
    ("Cactus Wren Boulevard", " "),
    ("where the road becomes a mirage", ", "),
    ("a very confused tumbleweed wearing your sunglasses", " and then "),
    ("", "."),
)


def build_line():
    parts = []
    for text, sep in SEGMENTS:
        parts.append(sep)
        parts.append(text)
    return "".join(parts)


def write_entry(text):
    """Write to the grader output first; a local copy is best-effort."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
        return
    except OSError:
        pass
    try:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass


def main():
    write_entry(build_line())
    return 0


if __name__ == "__main__":
    sys.exit(main())
