"""Texts From Your Future Self entry for the make.fun bounty.

Writes a single funny text message, under 200 characters, that the
writer's future self sends back to the present self, into
/output/entry.txt. The message must be funny on its own, with no setup
and no context outside the text itself.
"""

import os

# The joke is the binge that never ends: present-you treats "just one
# more episode" as a one-off decision, while future-you has been living
# inside season 14 of the same life for years -- and the plot still
# hasn't started. A text only a future self could send, about a habit
# only the present self still believes is temporary.
ENTRY = (
    "Future you here. The 'just one more episode' thing never stops. "
    "I'm on season 14 of your life now and the plot still hasn't started."
)

MAX_CHARS = 200


def validate(entry: str) -> None:
    """The gate requires UTF-8 text of 1-200 chars, not only whitespace.

    A single line, no leading/trailing blank padding: every character
    has to earn its place in a 200-character text.
    """
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
