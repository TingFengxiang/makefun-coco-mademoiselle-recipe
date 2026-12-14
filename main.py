#!/usr/bin/env python3
"""Entry for make.fun "The Coco Mademoiselle Copycat Perfume Recipe Contest".

Writes one short DIY recipe (at most 800 characters) for an original
inspired-by blend built from the public notes -- Sicilian orange and
bergamot on top; May rose, jasmine and lychee in the heart; patchouli,
vetiver, vanilla and white musk at the base -- to /output/entry.txt,
as the judged-artifact harness requires. Not the commercial formula.
"""

import os

TITLE = "Sicilian Morning -- an original inspired-by blend (not the Chanel formula), 10 ml spray."

NEED = (
    "You need: a 10 ml glass spray bottle, perfumer's alcohol "
    "(or 190-proof vodka), a pipette, and fragrance oils/essential oils below."
)

# Drops are listed base-first, the order a beginner actually mixes in:
# the heavy base anchors the bottle before the volatile citrus goes in.
DROPS = """Add to the bottle, base first:
- Base: patchouli 4 drops, vetiver 2, vanilla 3, white musk 3
- Heart: May rose 6, jasmine 4, lychee 3
- Top: Sicilian orange 6, bergamot 5"""

METHOD = (
    "Top up with alcohol to 10 ml, cap and shake 30 seconds. Rest 14 days "
    "in a dark cupboard, shaking once a day for the first week; the citrus "
    "softens and the rose-lychee heart blooms over the clean patchouli-musk base."
)

USE = (
    "Patch-test on your inner arm, then 1-2 sprays on wrists or neck. "
    "Store upright, away from light; use within a year."
)

TEXT = "\n\n".join([TITLE, NEED, DROPS, METHOD, USE])


def main():
    # The judged-artifact harness reads /output/entry.txt; the env override
    # only exists so the recipe can be previewed locally without root paths.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
