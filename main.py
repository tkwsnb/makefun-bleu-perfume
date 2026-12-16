from pathlib import Path

FORMULA_PART = (
    "Inspired-by Bleu, kitchen edition (not the proprietary formula, just its public "
    "citrus-wood-musk mood). For 30ml: 24ml perfumer's alcohol, then 18 drops bergamot, "
    "10 lemon, 6 grapefruit, 8 cedarwood, 5 sandalwood, 4 vetiver, 3 ginger, 2 pink "
    "pepper, 1 drop patchouli."
)

METHOD_AND_SAFETY_PART = (
    "Stir, seal in a dark bottle, rest 14 days, shake daily. Strain through a coffee "
    "filter into a spray bottle. Fresh citrus opens, dry woods carry it, vetiver keeps "
    "it clean. Patch test first; keep off broken skin and away from flame while it cures."
)

ENTRY = " ".join((FORMULA_PART, METHOD_AND_SAFETY_PART))


def main() -> None:
    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
