"""Not on the Back: Forty-seven throws are reported like a product
test, and the deadpan conclusion lands on the last three words.
Running this script validates the entry length, writes it to
/output/entry.txt, reads it back, and prints it.
"""

import os

ENTRY = '★☆☆☆☆ After 47 throws at the wall, I can confirm the snooze button is not on the back.'


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"Entry must be 1-140 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("Written entry does not match ENTRY")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
