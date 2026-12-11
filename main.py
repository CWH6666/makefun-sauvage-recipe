"""Sauvage at Home: One DIY Recipe.

Writes an original inspired-by DIY eau de toilette recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Standard library only,
no network.
"""

import os
import sys

MAX_CHARS = 1000

RECIPE = (
    "Sauvage at Home \u2014 Inspired-By DIY Eau de Toilette\n"
    "\n"
    "Structure: bright bergamot opening over a peppered lavender heart, "
    "on a warm ambroxan and vanilla base.\n"
    "\n"
    "CONCENTRATE (makes about 25 ml): in an amber glass bottle, add in "
    "this order: 2.0 g ambroxan, 1.5 g vanilla CO2 extract, 4 ml lavender "
    "essential oil, 1 ml star anise essential oil, 0.5 ml Sichuan pepper "
    "CO2 extract, 6 ml Calabrian bergamot essential oil. Top up with 10 ml "
    "perfumer's alcohol (190 proof / 95% ethanol). Cap and shake gently.\n"
    "\n"
    "MACERATE: rest sealed in a cool, dark place for 4 weeks, shaking "
    "weekly.\n"
    "\n"
    "DILUTE: add 65 ml perfumer's alcohol, then 10 ml distilled water, to "
    "reach about 15% fragrance concentration (eau de toilette). Rest 48 "
    "hours, then filter through a coffee filter into a spray bottle.\n"
    "\n"
    "SAFETY: patch-test a drop on your inner arm and wait 24 hours before "
    "use; keep alcohol away from flame and sparks; mix in a ventilated "
    "room; store cool, dark, out of reach of children; do not apply to "
    "broken skin."
)


def main() -> int:
    if not 1 <= len(RECIPE) <= MAX_CHARS or not RECIPE.strip():
        print(
            "refusing to write: recipe is %d chars (limit %d)"
            % (len(RECIPE), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    # Verify the round-trip: the file on disk must be byte-identical to
    # the recipe we intended to write, with no trailing newline added.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != RECIPE:
        print("verification failed: written file differs from recipe",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
