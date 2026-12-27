#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the battery's own excuse for dying at 12 percent. Standard library
only, no network, no external files.
"""

import os
import sys

ENTRY = (
    "I didn't run out at 12% \u2014 I quit after you used me as a "
    "flashlight to find the charger you were holding."
)
MAX_CHARS = 140


def validate(text):
    """Return the text if it passes the gate, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not be padded with whitespace")
    if text[0] in "\"'" and text[-1] == text[0]:
        raise ValueError("entry must not be wrapped in quotation marks")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def audit(text):
    """Check the joke's beats and that the gate rejects bad variants.

    The line must speak as the battery (first person), name the
    12 percent, spring the unexpected angle (it quit, it did not
    run out), and land on the last word: the charger was in the
    owner's hand all along.
    """
    lowered = text.lower()
    for beat in ("12%", "i quit", "flashlight", "charger"):
        if beat not in lowered:
            raise ValueError(f"missing beat: {beat!r}")
    if not text.endswith("holding."):
        raise ValueError("punchline must land on the final word")
    for bad in ("", "   ", "x" * (MAX_CHARS + 1), "two\nlines",
                " padded ", '"quoted"'):
        try:
            validate(bad)
        except ValueError:
            continue
        raise ValueError(f"gate accepted a bad variant: {bad!r}")
    return text


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    text = audit(validate(ENTRY))
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, encoding="utf-8", newline="") as handle:
        readback = handle.read()
    if readback != text:
        print(f"readback mismatch: {readback!r} != {text!r}", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
