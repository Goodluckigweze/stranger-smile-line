#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes the entry text to /output/entry.txt and prints it.
Stdlib only: the grader runs pinned stock python:3.13 with no network.
"""

import os

ENTRY = (
    "At 7:12 this morning, a man in a yellow raincoat gave his umbrella "
    "to a woman he had never met, walked the last six blocks in the rain, "
    "and arrived at work soaked to the skin, grinning like he had won "
    "something, and exactly on time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)} bytes: {len(ENTRY.encode('utf-8'))}")


if __name__ == "__main__":
    main()
