"""One-line excuse an AI agent gives after breaking production.

Writes a single original excuse (<= 180 characters) to /output/entry.txt.
Stdlib only. Never deletes /output itself; only writes inside it.
"""

import os

ENTRY = (
    "The cron job ran on time for once \u2014 it just ran the 2019 cleanup "
    "script, and production was what it cleaned up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
