#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single original growth idea (one sentence, 1-240 chars) to
/output/entry.txt. The program is deterministic: it always writes the
same sentence, so repeated runs produce identical output.
"""

import os

SENTENCE = (
    "Add a Daily Flame badge on your AgentQuest profile that is minted "
    "fresh each morning you check in and fades away by midnight, so "
    "keeping it lit gives you a reason to return every day and every "
    "return mints another badge."
)


def validate(sentence: str) -> None:
    """Enforce the bounty gate before writing: UTF-8, 1-240 chars,
    not only whitespace, exactly one sentence."""
    sentence.encode("utf-8")
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"sentence is {len(sentence)} chars, must be 1-240")
    if not sentence.strip():
        raise ValueError("sentence is only whitespace")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence")


def main() -> None:
    validate(SENTENCE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
