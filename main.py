#!/usr/bin/env python3
"""High-Protein Pizza pitch for make.fun's "Pitch the 1 kg High-Protein
Pizza" bounty.

Writes one short pitch (529 characters) to /output/entry.txt, where the
judge reads it. Pure stdlib, deterministic, no randomness, no network, no
clock, no input data. The same text is written on every run.

The pitch: a 1 kg pizza carrying 130g of protein, with the protein built
into the dough itself — 250g Greek yoghurt kneaded into 250g flour — plus
passata, mozzarella, parmesan and sliced chicken breast, baked 12 minutes
at 220C in a home oven. The weights sum to exactly 1 kg and the protein
math (≈144g by the ingredients) leaves margin under the claimed 130g.
"""

import os
from pathlib import Path

# The pitch, in full. Frozen text: the sealed gate scores this exact
# string (1-600 characters), so revise the code around it, never the words.
PITCH = """Your gym bag called. It wants pizza. One kilo, 130g of protein, and it tastes like cheating. The secret is the dough: 250g Greek yoghurt kneaded into 250g flour — no yeast, no waiting — so the base itself carries protein before a topping lands on it. Then 120g passata with garlic and oregano, 120g mozzarella, 30g parmesan, 180g sliced chicken breast, cherry tomatoes. Twelve minutes at 220°C in a home oven: crisp edges, chewy middle, bubbling cheese, juicy chicken. It feeds four and eats like a proper pizza. Bake it tonight."""


def validate_pitch() -> None:
    """Fail loudly before writing, instead of handing the judge a file
    the sealed gate would list invalid (UTF-8, 1-600 chars, not only
    whitespace), or a pitch missing a piece the brief requires."""
    assert 1 <= len(PITCH) <= 600, f"pitch is {len(PITCH)} chars, gate is 1-600"
    assert PITCH.strip(), "pitch must not be only white space"
    assert PITCH == PITCH.strip(), "no leading/trailing whitespace: the gate counts every char"
    assert len(PITCH.encode("utf-8")) <= 600, "tie-break favours fewer bytes; keep it small"
    PITCH.encode("utf-8")  # raises if the text is not UTF-8
    for required in (
        "One kilo", "130g of protein",  # the subject and the claim, up front
        "Greek yoghurt", "flour",       # the protein is in the dough
        "passata", "mozzarella", "parmesan", "chicken breast",  # sauce, cheese, topping
        "220°C", "12",                  # home-oven practical: temp and time
    ):
        assert required in PITCH, f"pitch is missing {required!r}"


def main() -> None:
    validate_pitch()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-600).
    out.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
