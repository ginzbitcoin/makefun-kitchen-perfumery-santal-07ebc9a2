"""Write the Kitchen Perfumery Santal entry text."""

from pathlib import Path

ENTRY = """Santal 33 Inspired Eau de Parfum (5.00 g concentrate)
Top: cardamom oil 0.12 g, alpha-ionone (violet) 0.25 g.
Heart: methyl ionone gamma (iris) 0.55 g, violet leaf absolute 0.03 g.
Base: Polysantol 0.95 g, Javanol 0.30 g, Virginia cedarwood 1.80 g, Iso E Super 0.75 g, ambroxan 0.20 g, isobutyl quinoline 0.02 g, rectified birch tar 0.03 g.
Dilution: stir the 5.00 g concentrate into 20.00 g perfumer's ethanol (never rubbing alcohol): 25 g at 20%.
Method: weigh base, heart, then top into dark glass (0.01 g scale); swirl, rest 48 hours, add ethanol, macerate 3 to 4 weeks cool and dark, shaking daily in week one. Filter if hazy; rest 48 hours before bottling. Dry sandalwood and cedar lead, cardamom lifts the opening, iris softens the middle, leather traces the drydown.
Safety: patch-test one drop on the inner forearm for 24 to 48 hours; stop if redness or itching appears. Avoid eyes, broken skin and children, keep from flame, check supplier IFRA and allergen limits."""


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    validate(ENTRY)
    for output in (Path("/output/entry.txt"), Path("output/entry.txt")):
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
