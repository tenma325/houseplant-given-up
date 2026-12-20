"""A houseplant that has given up, and is doing fine, allegedly.

Entry for the make.fun bounty 'One Line From a Houseplant That
Has Given Up' (mellow-orca-60-1687, December 2026 run). The
brief asks for one line, between 1 and 160 characters, spoken
by a houseplant that has quietly given up: on its owner, on the
watering schedule, and on pretending the windowsill is fine.

This entry lets the plant resign in its own words. Watering is
now optional, honestly, because the plant has adapted in the
most passive-aggressive way available to it: photosynthesising
out of spite. And it closes with the plant telling the windowsill
it is fine, which the line itself admits is a lie they both
recognise, because a plant that has truly given up still keeps
up appearances for the furniture.

The line is 129 characters, inside the 160 limit, written to
/output/entry.txt as a single line, and it stays in the plant's
voice throughout: quiet, specific, and done pretending.
"""

from pathlib import Path

ENTRY = (
    "Water me whenever, honestly - I have started photosynthesizing "
    "out of spite and telling the windowsill I am fine, which is a lie."
)


def surrender_holds(line: str) -> bool:
    """Verify the line is one clean houseplant surrender.

    The line has to fit the brief's hard limits: a single line
    with no newline inside it, between 1 and 160 characters, and
    spoken by the plant itself in the first person. It also has
    to keep the three beats that make the joke land: the waived
    watering, the spite photosynthesis, and the admitted lie to
    the windowsill, because dropping any one of them leaves a
    plant that is merely thirsty instead of fully resigned.
    """
    return (
        "\n" not in line
        and 0 < len(line) <= 160
        and line.startswith("Water me whenever")
        and "photosynthesizing out of spite" in line
        and line.endswith("which is a lie.")
    )


def spite_level() -> str:
    """Describe how this plant is powering itself now.

    The answer is spite, harvested directly from sunlight, which
    is the only resource the owner still reliably provides by
    leaving the curtains open. A given-up plant does not stop
    growing; it just changes its stated reason for growing, and
    spite, unlike the watering schedule, never misses a week.
    """
    return "spite" if "out of spite" in ENTRY else "sunlight"


def lie_clause() -> str:
    """Return the closing admission, from 'which is a lie' onward.

    Keeping the lie clause as its own slice makes it easy to
    check that a later edit never trims the payoff away: the
    confession has to close the line word for word, because the
    plant admitting the lie out loud, to us if not to the sill,
    is the moment the resignation becomes honest at last.
    """
    return ENTRY[ENTRY.index("which is a lie"):]


def main() -> None:
    assert surrender_holds(ENTRY), "the houseplant line must hold"
    assert spite_level() == "spite"  # the new power source
    assert lie_clause() == "which is a lie."
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
