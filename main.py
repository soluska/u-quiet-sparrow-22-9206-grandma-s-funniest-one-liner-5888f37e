#!/usr/bin/env python3
"""Write Grandma's one-line text to the entry file.

The joke is gentle meddling with a deadline: Grandma has already
announced an engagement that does not exist, purely to retire the
church matchmakers, and now her grandchild has until Sunday to
make her story true. One setup, one turn, no wasted words.
"""

from os import environ, makedirs
from os.path import join

LINE = (
    "Honey, I told church you're engaged so they'd stop "
    "matchmaking. Pick someone by Sunday."
)
LIMIT = 120


def checked(text):
    """Return text only if it passes the entry gate.

    The gate counts characters, so the check counts characters too,
    and it rejects a line break anywhere rather than trimming one
    away: what Grandma sends is exactly what the judge reads.
    """
    text.encode("utf-8")
    if not text.strip():
        raise ValueError("the line must not be blank")
    if len(text) > LIMIT:
        raise ValueError("the line is over the character limit")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must stay on one line")
    return text


def main():
    folder = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(folder, exist_ok=True)
    with open(join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(checked(LINE))


if __name__ == "__main__":
    main()
