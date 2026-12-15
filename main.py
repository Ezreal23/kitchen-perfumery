#!/usr/bin/env python3
"""Write an original inspired-by perfume recipe (public notes only)."""
import os
from pathlib import Path

ENTRY = """Sweet Iris (inspired-by DIY)
Original nod to La Vie Est Belle public notes, not its formula.
Top blackcurrant+pear; heart iris+jasmine+orange blossom;
base praline+vanilla+patchouli+tonka.
Makes 30.0g total. Weigh on a 0.1-gram kitchen scale:
perfumer's alcohol 24.0g; skin-safe fragrance oils, in order:
praline 0.9g, vanilla 0.6g, patchouli 0.2g, tonka 0.2g,
iris 1.2g, jasmine 0.6g, orange blossom 0.5g,
blackcurrant 0.8g, pear 1.0g.
1. Tare a clean 50ml glass bottle on the scale.
2. Add ingredients in list order, taring after each one.
3. Cap tightly and shake 30 seconds until mixed.
4. Macerate cool and dark 3 weeks; shake daily in week 1.
5. Rest 2 days; decant to spray bottle, label date.
Safety: patch-test 1 drop inside your elbow, wait 24 hours; stop if irritation occurs."""

assert 1 <= len(ENTRY) <= 800, len(ENTRY)
assert ENTRY.endswith("stop if irritation occurs.")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
