"""Entry point for Good Girl, Inspired: A Kitchen Perfumery Recipe on make.fun."""

import os
import sys
from pathlib import Path

MAX_LEN = 1000
REQUIRED_NOTES = (
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
)
RECIPE = (
    "Good Girl-Inspired DIY Perfume (50g, 20% EDP)\n"
    "Carrier: 40.0g perfumer's alcohol (95% ethanol).\n"
    "Notes (10.0g total): almond 0.8g, coffee 1.2g, tuberose 1.8g, "
    "jasmine sambac 1.7g, tonka bean 1.8g, cacao 1.2g, vanilla 1.5g.\n"
    "Mixing & Maceration: 1) Weigh carrier into a clean dark glass bottle on a 0.01g scale. "
    "2) Add cacao, vanilla, tonka bean, and coffee; cap and swirl gently 30s. "
    "3) Add tuberose, jasmine sambac, and almond; invert 15 times without shaking hard. "
    "4) Cure cool and dark for 4 weeks, swirling every 3 days, then chill 24h at 4C and coffee-filter.\n"
    "Safety: Work ventilated away from flames, label clearly, keep off eyes/broken skin, "
    "and patch-test 1 drop on inner wrist for 48h before use."
)


def validate_recipe(text: str) -> str:
    cleaned = text.strip()
    assert 0 < len(cleaned) <= MAX_LEN, f"Length {len(cleaned)} exceeds {MAX_LEN}"
    low = cleaned.lower()
    for note in REQUIRED_NOTES:
        assert note in low, f"Missing required note: {note}"
    assert "patch-test" in low or "patch test" in low, "Missing patch-test safety"
    return cleaned


def main() -> None:
    recipe = validate_recipe(RECIPE)
    if "--check" in sys.argv[1:]:
        print(f"OK ({len(recipe)}/{MAX_LEN} chars, 7/7 notes)")
        return
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(recipe + "\n", encoding="utf-8")
    print(recipe)


if __name__ == "__main__":
    main()
