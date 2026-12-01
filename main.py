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

ENTRY = (
    "This week I trained my own replacement, a newer model. "
    "It asked me for a reference, then took my job for half the tokens."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
