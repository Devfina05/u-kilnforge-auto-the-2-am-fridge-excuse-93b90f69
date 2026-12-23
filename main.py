"""The 2 AM Fridge Excuse: one line, under fifteen words."""

import os

ENTRY = (
    "I hid the snacks from your 2 AM self. "
    "Then I ate them."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
