"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself Mrs Chen won't notice my bins, then at 6:47 she wheels "
    "hers out beside mine and lines them up like soldiers."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
