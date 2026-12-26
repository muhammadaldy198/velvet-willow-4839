"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself these shoes are broken in, then at 8:33 they squeak "
    "through the office like I'm being followed by a duck."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
