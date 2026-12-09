"""A Dog's One-Line Yelp Review.

Writes a single one-line Yelp review, written by a dog, to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
"""

import os

TEXT = (
    "The red hydrant on Maple Street smells like every dog in the "
    "neighborhood left five stars, so I added mine twice. "
    "One star for my human, who dragged me away mid-sniff and called "
    "it 'inappropriate'."
)

MAX_CHARS = 200


def validate(text):
    """Reject text that would fail the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry text is empty or whitespace only")
    for ch in text:
        code = ord(ch)
        if code <= 0x1F or code == 0x7F or code == 0x85 or code in (0x2028, 0x2029):
            raise ValueError(f"entry text contains forbidden character U+{code:04X}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    if out_dir.endswith(".txt"):
        path = out_dir
        directory = os.path.dirname(path)
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
