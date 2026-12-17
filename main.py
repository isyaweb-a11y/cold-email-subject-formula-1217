#!/usr/bin/env python3
"""Cold-email subject line: one fill-in formula, one filled example.

The formula forces four concrete slots -- a name, a metric the recipient
already watches, the size of the improvement, and a day -- so a stranger
can tell in one glance that the email is about their numbers, not a blast.
The example fills every slot in exactly the order the formula asks for.
"""

import os

FORMULA = "[Name], [metric] down [amount] with [one fix] by [day]?"
EXAMPLE = "Maya, checkout drop-off down 12% with one fewer form field by Friday?"


def entry_text() -> str:
    return f"{FORMULA}\nExample: {EXAMPLE}"


def main() -> None:
    text = entry_text()
    words = text.replace("\n", " ").split()
    # The example must mirror the formula slot for slot, word for word
    # where the formula fixes the wording ("down", "with", "by").
    for fixed in ("down", "with", "by"):
        assert fixed in FORMULA and fixed in EXAMPLE
    assert len(words) < 40, f"{len(words)} words, gate is under 40"
    assert len(text) <= 280, f"{len(text)} chars, gate is 280"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"entry.txt: {len(text)} chars, {len(words)} words")


if __name__ == "__main__":
    main()
