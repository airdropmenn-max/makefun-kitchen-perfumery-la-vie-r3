"""Kitchen Perfumery entry: inspired-by La Vie Est Belle recipe.

The recipe is a 20g beginner batch at 17% scent oils, using only the
public notes plus perfumer's alcohol. This program writes that text,
exactly as judged, to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output). It never deletes
the output directory and is safe to run repeatedly.
"""

import os
from pathlib import Path

ENTRY = """La Vie Est Belle-inspired kitchen perfume (20g, 17% oils)
Beginner EDP: juicy pear-blackcurrant sparkle, powdery iris signature, warm praline-vanilla dry-down.
Top: pear 0.3g, blackcurrant 0.2g
Heart: iris 0.8g, jasmine 0.3g, orange blossom 0.3g
Base: praline 0.8g, vanilla 0.3g, patchouli 0.2g, tonka bean 0.2g
Perfumer's alcohol (not vodka) 16.6g; iris+praline co-lead, potent patchouli/tonka small.
Tare a clean jar on a kitchen scale. Weigh oils in order, taring between each; add alcohol. Stir until clear, cap, shake well, label date. Rest cool/dark 2 weeks, shaking daily. Chill overnight; coffee-filter into clean 30ml spray bottle (room to shake). Spray paper first; expect bright fruit, powdery iris, cozy praline-vanilla. Patch test: dab wrist, wait 24 hours, stop if irritation occurs."""


def main() -> None:
    # Honour the harness output directory; fall back to /output.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
