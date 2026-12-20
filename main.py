"""Write one toddler negotiation line to /output/entry.txt."""

import os

LINE = (
    "Fine, I'll sleep — but Teddy gets two stories, I get his cookie, "
    "and the moon says goodnight FIRST. Pinky swear?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
