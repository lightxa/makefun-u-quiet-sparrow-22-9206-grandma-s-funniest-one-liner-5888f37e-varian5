"""Grandma's funniest one-liner: the housesitting report."""

import os

ENTRY = (
    "I watered your plants, fed your cat, and read your mail, "
    "sweetheart, in exactly the order I enjoyed them."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
