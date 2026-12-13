"""Write a one-line bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, champ — brush the back teeth too, not just the photo ones. "
    "Love, Dad, your unpaid, unqualified, very proud tooth inspector."
)


def main() -> None:
    if not 1 <= len(NOTE) <= 140 or not NOTE.strip():
        raise ValueError("note must be 1-140 characters and not blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
