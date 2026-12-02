"""Write the dinner-table argument line to the make.fun output directory."""

import os

LINE = "Nobody at the table believes dinner was 'just thrown together' — that sentence is a humblebrag with a timer attached."

# The bounty gate: one plain-text sentence, a single line, 1-180 characters.
MAX_CHARS = 180


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS) or "\n" in text:
        raise ValueError("entry line fails the bounty gate (1-180 chars, one line)")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
