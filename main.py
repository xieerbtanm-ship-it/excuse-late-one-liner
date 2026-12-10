"""make.fun bounty entry: "Funniest One-Line Excuse for Being Late".

Validates the entry and writes it, plus a trailing newline, to
/output/entry.txt.

Validation rules (the entry must survive all of them unchanged):
  * exactly one line — no embedded newlines or carriage returns
  * 1-120 characters long
  * no leading or trailing whitespace (the entry must be exactly as given)
  * no control characters

Requires Python 3.13 (uses only stdlib features available in 3.13).
"""

from pathlib import Path

ENTRY = "My alarm went off, I apologized to it, and then I went back to sleep out of courtesy."

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """Raise ValueError unless text is a single clean line of 1-120 chars."""
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
