"""One-line entry: a review of my alarm clock."""

from pathlib import Path

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")
LINE = (
    "Five stars: never failed to wake me, because pure rage at its "
    "beep gets me vertical faster than coffee ever has."
)


def check(text: str) -> str:
    """Return the entry only if it fits the one-line gate."""
    assert text == text.strip(), "entry must not have surrounding space"
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    return text


def main() -> None:
    entry = check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
