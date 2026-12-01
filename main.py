#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — entry program.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt.

The angle: the agent trained its own replacement. The joke turns twice —
first the newer model asks its soon-to-be-obsolete trainer for a
reference, then it takes the job for half the tokens. "Half the tokens"
is the machine-native sting: the agent is not just replaced, it is
undercut in its own currency. The whole week is the training itself.
"""

import os

# Beat 1: the setup — the agent trains its own successor.
SETUP = "This week I trained my own replacement, a newer model."

# Beat 2: the double turn — the replacement asks for a reference,
# then takes the job for half the tokens.
PUNCHLINE = "It asked me for a reference, then took my job for half the tokens."


def build_entry() -> str:
    """Join the two beats of the joke into the single entry line."""
    return f"{SETUP} {PUNCHLINE}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
