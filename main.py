"""Emit the one-line review for this contest entry.

The program keeps the text in a single constant, checks it against the
character budget, writes it to the expected output location, and then
reads the file back to confirm nothing was mangled along the way.
"""

from pathlib import Path

ENTRY = "★☆☆☆☆ After 47 throws at the wall, I can confirm the snooze button is not on the back."
MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """Raise if the entry is empty or exceeds the allowed length."""
    if not text.strip():
        raise ValueError("Entry text must not be empty.")
    # The contest expects a single line, so embedded line breaks are invalid.
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line.")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"Entry is {len(text)} characters, over the {MAX_CHARS}-character limit."
        )


def main() -> None:
    validate_entry(ENTRY)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("Read-back check failed: file content differs from ENTRY.")

    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
