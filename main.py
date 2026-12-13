#!/usr/bin/env python3
"""The Houseplant's Long Memory: leave one polite, cutting note.

The plant keeps a rota. Since the watering stopped, its leaves take
turns drooping so that at least one of them is always awake to witness
where the water glass actually goes. That rota is the whole joke, and
the note below is assembled from its three beats -- the courtesy, the
rota, and the witness -- so each beat can be sharpened on its own
without disturbing the others.

Gate (make.fun judged-artifact): /output/entry.txt, UTF-8, 1-200
characters, not only whitespace. One line, no explanation.
"""

import os
from pathlib import Path

# Beat one: courtesy that costs the reader nothing and accuses anyway.
COURTESY = "No rush at all"

# Beat two: the date first, because the long memory is the accusation;
# then the concrete plant detail, leaves drooping in shifts.
ROTA = "since Tuesday my leaves have drooped in shifts"

# Beat three: why the rota exists -- one of the leaves keeps the record,
# and "one of us" makes the plant a household member, not an object.
WITNESS = "so one of us is always awake to watch your water glass go elsewhere"


def compose_note() -> str:
    """Join the three beats into the single line the plant leaves.

    An em dash after the courtesy lets the politeness hang for a beat
    before the dated evidence arrives; a colon read like a label.
    """
    return f"{COURTESY} \u2014 {ROTA}, {WITNESS}."


def check_gate(note: str) -> None:
    """Refuse to ship anything the gate or the brief would reject."""
    if "\n" in note:
        raise SystemExit("the note must stay on one line")
    if not note.strip():
        raise SystemExit("the note must not be only whitespace")
    if not 1 <= len(note) <= 200:
        raise SystemExit(f"note is {len(note)} characters; gate allows 1-200")


def deliver(note: str) -> Path:
    """Write the note where the grader looks, honouring the local override."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(note + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    line = compose_note()
    check_gate(line)
    deliver(line)
