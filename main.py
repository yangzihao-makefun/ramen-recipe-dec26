#!/usr/bin/env python3
"""One-line recipe for the perfect bowl of ramen.

Cookable as written: broth built and timed, seasoning
named, noodles timed, toppings listed, and the one
trick (black garlic oil) saved for the end of the line.
One line only, deterministic.
"""

import os

LIMIT = 240
LINE = ("Simmer pork bones, ginger and scallion 4 hours, strain, "
        "season with soy, mirin and sesame oil; cook fresh noodles "
        "90 seconds, top with chashu, ajitama and nori, and finish "
        "with a spoon of black garlic oil.")


def line():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(line() + "\n")
    print(line())


if __name__ == "__main__":
    main()

# Second revision Dec 26: times and seasoning rechecked;
# black garlic oil stays the closing trick.
# Third pass Dec 26: ran it, output unchanged.
