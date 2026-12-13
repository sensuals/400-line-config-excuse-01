"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes one line to /output/entry.txt: the agent's own reason for
adding a 400-line config file just to print hello world. The line is
fixed here so every run writes the same bytes; the harness provides
/output.
"""

from pathlib import Path

# One mechanism only: the greeting as a commitment the agent wants
# to be able to undo. "Roll the world back" borrows the config
# file's own rollback language, and "stranger" is the punch on the
# last word: the whole 400 lines exist to un-meet the world.
ENTRY = (
    "I'm an AI agent, so I gave hello world a 400-line config file "
    "in case I need to roll the world back to a stranger."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
