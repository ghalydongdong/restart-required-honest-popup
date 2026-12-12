"""Write the honest restart popup entry to /output/entry.txt."""

import os

ENTRY = "Restart required: your 40 unsaved tabs and that half-typed 'per my last email' will be preserved in spirit. Downtime: 4 minutes, or see you at lunch."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
