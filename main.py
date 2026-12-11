"""Write the competition entry: one 3-ingredient recipe line to entry.txt.

The line names exactly three ingredients (chicken thighs, butter, lemon)
and one elevating trick (browning the butter, lemon squeezed over at the
end), and describes a result that tastes like fine dining.
"""

import os
from pathlib import Path

RECIPE = (
    "Sear chicken thighs skin-down in browned butter until the skin "
    "shatters, finish with lemon \u2014 crackling, juicy, tastes like "
    "a $40 bistro main."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir)
    else:
        target = Path(__file__).resolve().parent / "output"
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
