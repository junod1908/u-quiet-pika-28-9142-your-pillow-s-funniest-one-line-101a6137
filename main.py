# Stale Crepe Grievance
"""Stale Crepe Grievance: write the one-line entry to /output/entry.txt."""

import os

LINE = "Every night you fold me into a taco, and by morning I'm a stale crepe with a grievance."
LIMIT = 160


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
