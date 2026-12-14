#!/usr/bin/env python3
"""Write one single-sentence excuse for being late to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late; my houseplant staged an intervention "
    "over my snooze button, and it brought receipts."
)


def main() -> None:
    """Write the excuse where the grader reads it, and print it too."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
