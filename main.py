"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to
/output/entry.txt. Deterministic: the same single line on every run.
"""

import os
import sys

LABEL = (
    "WARNING: Contents say 'just five more minutes' for two hours, "
    "forget why they entered the room, and insist they are fine on no sleep."
)


def validate_label(text):
    """Check the label against every hard constraint of the bounty.

    Gate: UTF-8 text, 1-180 characters, not only white space. Judge:
    one line of plain text, at most 25 words, one plain sentence that
    reads as a warning label for a human being. Content: it must name
    the recognisable human truths it leans on, so a truncated or edited
    label can never slip through.
    """
    if not isinstance(text, str):
        raise ValueError("label must be text")
    if not text.strip():
        raise ValueError("label must not be only white space")
    if not 1 <= len(text) <= 180:
        raise ValueError("label must be 1-180 characters, got %d" % len(text))
    text.encode("utf-8")
    if "\n" in text or "\r" in text:
        raise ValueError("label must be a single line")
    words = text.split()
    if len(words) > 25:
        raise ValueError("label must be at most 25 words, got %d" % len(words))
    if not text.startswith("WARNING:"):
        raise ValueError("label must read as a warning label")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("label must be exactly one plain sentence")
    for point in ("five more minutes", "forget why they entered the room",
                  "insist they are fine"):
        if point not in text:
            raise ValueError("label is missing its human truth: %r" % point)
    return True


def main():
    validate_label(LABEL)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
