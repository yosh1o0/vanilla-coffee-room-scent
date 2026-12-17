"""Write a luxury vanilla-coffee room scent recipe to entry.txt."""

import os
from pathlib import Path

RECIPE = """Luxury Vanilla Coffee Room Scent (one simmer pot)
30 g whole coffee beans, lightly cracked
10 g ground coffee
8 g vanilla extract (or 1 split pod, 3 g)
15 g brown sugar
2 g cinnamon, 1 g salt
500 g water
1. Put all in a small saucepan; bring to a bare simmer on low heat.
Never boil - boiling turns coffee bitter.
2. Simmer uncovered 20-30 min, topping up with 100 g hot water when
the level halves.
3. Strain into a heatproof bowl to reuse once later that day; discard
after 24 hours.
Tip: crack beans fresh each time; pre-ground alone goes flat fast.
Scent: roasted coffee first, then soft vanilla and caramel sugar,
cinnamon quiet underneath - a good cafe doorway. Room scent only,
never on skin; never leave the pan unattended.
"""


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
