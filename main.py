"""One-line excuse for hitting snooze, written to /output/entry.txt."""

import os

ENTRY = (
    "I hit snooze because Past Me set this alarm, "
    "and I don't take orders from that delusional optimist."
)


assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-empty line"


def write_entry(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


write_entry("/output/entry.txt")
