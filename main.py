"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself Maya won't mind the alarm, then at 6:31 she hands me "
    "my phone from her side of the bed like a referee returning "
    "a weapon."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
