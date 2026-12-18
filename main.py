#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe inspired by Black Opium's public notes.

The recipe is an original inspired-by blend, not the manufacturer's formula.
It is written deterministically to /output/entry.txt (falling back to a local
output/ directory when /output is not available, e.g. on a laptop).
"""

import os

RECIPE = """Midnight Coffee-Vanilla, inspired by Black Opium (not its formula).
Makes ~50 g/55 ml eau de parfum, 13% fragrance. Weigh on a 0.1 g scale
into an amber glass bottle, taring between additions:
Perfumer's alcohol (95% ethanol) 43.5 g
Base: vanilla absolute 1.8 g, patchouli oil 0.5 g, cedarwood oil 0.4 g
Heart: coffee absolute 1.5 g, jasmine absolute 0.9 g,
orange blossom absolute 0.7 g
Top: pear accord 0.4 g, pink pepper oil 0.3 g

1. Add alcohol, then base and heart, swirling after each; warm thick
absolutes in your hand first so they pour and dissolve.
2. Add top notes last, cap, shake gently 30 seconds.
3. Macerate 3-4 weeks somewhere cool and dark, shaking daily in week 1;
cure 1 more week. If cloudy, chill overnight and paper-filter.
4. Decant to a spray bottle; label name and date.

Safety: patch-test 1 spray inside the elbow, wait 24 hours; do not use
if it itches, burns or reddens. Avoid eyes/broken skin. Flammable:
keep from flame and children. External use only.
"""


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
