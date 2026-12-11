"""The houseplant's long memory: a note left on the sill.

The premise: a houseplant that has gone three weeks without water
leaves its owner a note. It does not shout or beg — it is far too
polite for that. Instead it opens with breezy forgiveness ("take
your time") and lets one concrete detail do the guilt work: it has
been drinking its own drooping leaves. The passive aggression lands
through courtesy, and the plant's long memory is the punchline — it
noticed exactly what got watered, and it was not the plant. The
final sting is the plant's quiet surveillance: it watches its owner
sleep, so the neglect is not an accident it missed — it is a fact
it recorded, filed, and is now politely presenting.
"""

import os

ENTRY = (
    "Take your time — I've only been sipping my own drooping leaves "
    "for three weeks while you watered everything in this house except "
    "the plant that watches you sleep."
)


def write_entry():
    """Write the note to /output/entry.txt (gate: 1-200 chars)."""
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    write_entry()
