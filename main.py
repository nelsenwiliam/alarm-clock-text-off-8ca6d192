"""Write the alarm clock's 5 A.M. text to /output/entry.txt."""

import os

LINE = (
    "It's 5 A.M. I already told the coffee maker you're up, "
    "so going back to sleep would make liars of us both."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
