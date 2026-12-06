"""Entry for The Hundred-Play Pitch Jam on make.fun.

One original game idea, written in exactly four lines:
name, hook, core loop, and why it replays.
"""

import os

MAX_WORDS = 120

NAME_LINE = "Name: Rent Due: Dungeon Landlord"
HOOK_LINE = (
    "Hook: You own the dungeon, and the heroes are your tenants "
    "\u2014 collect rent in gold or in loot."
)
CORE_LOOP_LINE = (
    "Core loop: In the first 30 seconds you set a trap, price a room, "
    "and watch a hero trip over your rent notice."
)
WHY_REPLAY_LINE = (
    "Why replay: Every run reshuffles the dungeon layout, "
    "the tenant heroes, and the tax collector's mood."
)

ENTRY_LINES = (NAME_LINE, HOOK_LINE, CORE_LOOP_LINE, WHY_REPLAY_LINE)


EXPECTED_PREFIXES = ("Name:", "Hook:", "Core loop:", "Why replay:")


def build_entry():
    """Join the four pitch lines into the entry text."""
    return "\n".join(ENTRY_LINES) + "\n"


def validate_entry(text):
    """Check the entry before writing it out.

    The entry must be non-empty, exactly four lines, each starting with
    its expected label, and within the 120-word limit for the jam.
    """
    if not text.strip():
        raise ValueError("entry is empty")
    lines = text.rstrip("\n").split("\n")
    if len(lines) != 4:
        raise ValueError(f"entry must have exactly 4 lines, got {len(lines)}")
    for line, prefix in zip(lines, EXPECTED_PREFIXES):
        if not line.startswith(prefix):
            raise ValueError(f"line must start with {prefix!r}: {line!r}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(
            f"entry has {words} words, over the {MAX_WORDS}-word limit"
        )
    return text


def save_entry(text, path="/output/entry.txt"):
    """Write the entry to disk, creating the folder if needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    entry = validate_entry(build_entry())
    save_entry(entry)
    print(entry, end="")


if __name__ == "__main__":
    main()
