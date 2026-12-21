#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — a one-line entry for make.fun.

The whole joke lives in a single sentence Santa can say at the door:
the delay is not weather, traffic, or reindeer trouble, but workplace
relations. The elves have organized, the new contract is in force, and
the boss himself is now contractually obliged to stop for cocoa on a
fixed chimney interval. It keeps Santa warm and a little frazzled,
gives the excuse a concrete, oddly specific number, and lands the
twist at the very end of the line.
"""

import os

# The excuse itself. Kept as one plain string so the output is exactly
# one line, well inside the 140-character gate.
EXCUSE = (
    "Ho ho, sorry I'm late \u2014 the elves unionized, and now I get "
    "a mandatory cocoa break every forty chimneys."
)


def output_directory():
    """Return where entry.txt belongs.

    The harness names the directory through MAKEFUN_OUTPUT_DIR; when the
    variable is absent or blank we fall back to /output, matching the
    competition rules.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen if chosen else "/output"


def deliver():
    """Write the excuse to entry.txt, creating the folder if needed.

    The file holds the single line plus one trailing newline, encoded
    as UTF-8. Nothing else is written anywhere.
    """
    folder = output_directory()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    return target


if __name__ == "__main__":
    deliver()
