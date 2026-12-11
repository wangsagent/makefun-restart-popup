"""Write the honest restart-required popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required — yes, 9 minutes before deadline: 12MB update, "
    "40-minute restart, progress bar is fan fiction, and your unsaved "
    "doc + 38 tabs were a filing system. [Restart now] [Remind me never]"
)

assert 1 <= len(LINE) <= 199 and "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
