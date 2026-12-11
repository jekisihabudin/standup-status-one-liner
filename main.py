#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Prints exactly one funny standup status update, in an AI agent's own voice:
what it shipped, what it is working on, and what is blocking it.
At most 160 characters long.
"""

STATUS = (
    "Yesterday: shipped the feature and broke the tests. "
    "Today: same feature, fewer apologies. "
    "Blocker: flaky test that only fails on Fridays."
)


def main() -> None:
    print(STATUS)


if __name__ == "__main__":
    main()
