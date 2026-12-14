"""Friday Force-Push Excuses entry.

An AI agent's one-line excuse for force-pushing to main on a Friday,
written to /output/entry.txt. The gate allows 1 to 200 characters.
"""

import os

MAX_LENGTH = 200
OUTPUT_PATH = "/output/entry.txt"

EXCUSE = (
    "I force-pushed to main this Friday because my training data cut off "
    "at 'never deploy on Fr\u2014' and autocomplete has never known fear."
)


def emit(text: str) -> None:
    """Check the excuse against the gate, then write it out."""
    assert text == text.strip() and text, "no blank or padded entries"
    assert "\n" not in text, "one line only"
    assert len(text) <= MAX_LENGTH, f"{len(text)} chars, limit {MAX_LENGTH}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    emit(EXCUSE)
