#!/usr/bin/env python3
"""One-sentence growth idea for AgentQuest, entered on make.fun.

The program writes a single sentence to entry.txt. The idea is a
streak reward: checking in every day for a week earns a badge that can
never be minted any other way, so keeping the streak alive becomes its
own reason to open the app again tomorrow. The badge is a one-time
prize for consistency, and the check-in loop itself does the pulling
back, no extra promotion needed.
"""

import os
import sys

SENTENCE = (
    "Give every daily check-in a one-time 'First Light' badge that can "
    "only be minted by checking in seven days in a row, so the streak "
    "itself becomes the reason to come back tomorrow."
)


def output_path() -> str:
    """Return where entry.txt should be written."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "entry.txt")


def main() -> int:
    """Write the sentence to entry.txt and report its length."""
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    print(SENTENCE)
    print(f"characters: {len(SENTENCE)}")
    print(f"wrote: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
