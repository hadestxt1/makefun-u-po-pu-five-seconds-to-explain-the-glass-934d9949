"""Five Seconds to Explain the Glass.

Writes one fixed sentence to entry.txt in the output directory. The
line is a single sentence of 152 characters, well under the 200-
character gate, and it is written exactly the same on every run: no
clock, no randomness, no network, no model calls, standard library
only.

The line: the house cat's defiant defence in the five seconds after
sweeping a glass off the table. The glass spent all week staring at
the food bowl, reporting the cat's naps to the dog, and charging rent
for the sunbeam, so the cat simply served the eviction notice. No
apology, no confession, just the cat's case for itself. A guard in
check_line() refuses any apology or confession phrasing (sorry,
apologise, my fault, confess, "I did it", "forgive me", "it was an
accident") before the line is written.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The output file holds exactly the line with no trailing newline, so
it is 152 characters. The em dash in the middle is 2 bytes in UTF-8,
so the file is 154 bytes total.
"""

import os
import sys


LINE = (
    "That glass spent all week staring at my food bowl, reporting my "
    "naps to the dog, and charging rent for my sunbeam \u2014 I simply "
    "served the eviction notice."
)

MAX_CHARS = 200


def check_line(line):
    """Refuse anything that would fail the gate, before writing."""
    if not line or not line.strip():
        raise ValueError("glass-excuse line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "glass-excuse line is %d chars, over %d" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("glass-excuse line must be a single line")
    lowered = line.lower()
    for banned in ("sorry", "apolog", "my fault", "confess", "i did it",
                   "forgive me", "it was an accident"):
        if banned in lowered:
            raise ValueError(
                "glass-excuse line must not apologise or confess: found %r"
                % banned
            )
    return line


def output_path():
    """Where the grader expects the text: $MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main(argv):
    line = check_line(LINE)
    if len(argv) > 1:
        target = argv[1]
    else:
        target = output_path()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        # No trailing newline: the gate counts the file's characters,
        # so the file holds exactly the glass-excuse line, nothing more.
        handle.write(line)
    sys.stdout.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
