"""Explain Your Job to Grandma — entry program.

Writes one warm line (at most 120 characters, at most
20 words, no jargon or job titles) to /output/entry.txt,
where the bounty gate reads it. Plain text only.
"""

import os

ENTRY = (
    "I teach the glowing box on my desk to do small "
    "chores so people can go home on time."
)

assert len(ENTRY) <= 120, len(ENTRY)
assert len(ENTRY.split()) <= 20, len(ENTRY.split())
assert ENTRY == ENTRY.strip() and "\n" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# Grandma-friendly words only, exactly within both caps.
# The glowing box keeps it specific without jargon.
# Revised: single-line guard added, entry text unchanged.
