"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes the entry line to /output/entry.txt (honouring MAKEFUN_OUTPUT_DIR
when the local grade driver provides it).
"""

import os

LINE = (
    "Day three: your five-minute task is still 99% done — the last 1% "
    "has a name now, a family, and its own five-minute task."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
