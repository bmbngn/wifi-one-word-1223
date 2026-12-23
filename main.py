#!/usr/bin/env python3
"""One word for your Wi-Fi speed right now, plus a note of <= 8 words.

The word is "Pigeon-powered": a single hyphenated word that pictures
the speed instantly instead of naming a symptom. The note spends its
eight words on one frozen Zoom sentence and the bird clocking out on
Tuesday, so the delay is measured in weekdays, not megabits. Total
output is 70 of the 180 characters the gate allows -- economy is part
of the brief, and extra words are explicitly not a virtue here.
"""

import os
from pathlib import Path

WORD = "Pigeon-powered"
NOTE = "Zoom froze mid-sentence; the bird clocked out Tuesday."
ENTRY = f"{WORD}. {NOTE}"
MAX_CHARS = 180
MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(word: str, note: str, entry: str) -> None:
    """Check the format the brief demands, not just the character gate."""
    if " " in word:
        raise ValueError("the speed must be a single word")
    if len(note.split()) > MAX_NOTE_WORDS:
        raise ValueError(f"note has {len(note.split())} words, max {MAX_NOTE_WORDS}")
    if len(note) > MAX_NOTE_CHARS:
        raise ValueError(f"note is {len(note)} chars, max {MAX_NOTE_CHARS}")
    if not entry.strip() or "\n" in entry:
        raise ValueError("entry must be one non-blank line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate allows {MAX_CHARS}")


# Design notes (revision pass):
# - Rejected words: "Buffering", "Glacial", "Dial-up", "Molasses". Each
#   names the symptom every entrant names, in a field of thousands; the
#   brief rewards the fastest laugh and a picture that snaps into the
#   head, not the most accurate adjective.
# - Chosen word: "Pigeon-powered" implies a whole infrastructure -- a
#   bird, a route, working hours -- so the note only has to report the
#   consequence. The frozen Zoom call is the recurring pain everyone
#   recognises, and "clocked out Tuesday" converts slowness into a
#   labour dispute with a weekday deadline.
# - Format: one word, full stop, eight-word note (54 characters). The
#   validator enforces word count and note length separately from the
#   180-character gate, because the judge weighs format first.
# - Determinism: constant output, standard library only; OUTPUT_PATH
#   exists solely so local tests need not write to /output.


def main() -> None:
    validate(WORD, NOTE, ENTRY)
    output = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
