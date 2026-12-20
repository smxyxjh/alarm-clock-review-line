"""Alarm-clock review: five stars, awarded through gritted teeth.

The entry asks for a short product review of an alarm clock. This
module stores the chosen review as a constant, validates it against
the shape a punchy review needs (a star rating up front, one line,
one complete thought), and prints it unchanged.

The validator guards the joke's timing as much as its formatting:
the rating must open the line, the colon must set up the verdict,
and the comparison at the end must survive any future edit intact.
"""

# The entry sentence, kept verbatim. Do not reword it here; any
# revision belongs in the surrounding validation and documentation.
ENTRY_SENTENCE = (
    "Five stars: never failed to wake me, because pure rage at its "
    "beep gets me vertical faster than coffee ever has."
)

# Shape limits for a one-line review. Too short and the rating has
# no justification; too long and it stops reading like a review a
# half-awake person would actually leave at dawn.
MIN_CHARACTERS = 60
MAX_CHARACTERS = 200
MIN_WORDS = 12
MAX_WORDS = 30

# The review must open with this rating prefix, colon included, so
# the verdict lands before the complaint that explains it.
REQUIRED_PREFIX = "Five stars:"


def validate_sentence(sentence: str) -> str:
    """Return ``sentence`` unchanged, or raise ``ValueError``.

    Checks, in order: non-empty text, exactly one line, no leading
    or trailing whitespace, no double spaces, the required rating
    prefix, a final period, and character and word counts inside
    the agreed range for a single-sentence review.
    """
    if not sentence:
        raise ValueError("entry sentence is empty")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry sentence must be a single line")
    if sentence != sentence.strip():
        raise ValueError("entry sentence has surrounding whitespace")
    if "  " in sentence:
        raise ValueError("entry sentence contains a double space")
    if not sentence.startswith(REQUIRED_PREFIX):
        raise ValueError(f"entry sentence must start with {REQUIRED_PREFIX!r}")
    if not sentence.endswith("."):
        raise ValueError("entry sentence must end with a period")
    if sentence.count(":") != 1 or sentence.count(".") != 1:
        raise ValueError("review must be one rated sentence, not several")
    if not MIN_CHARACTERS <= len(sentence) <= MAX_CHARACTERS:
        raise ValueError(f"character count out of range: {len(sentence)}")
    words = sentence.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        raise ValueError(f"word count out of range: {len(words)}")
    return sentence


def main() -> None:
    """Validate the entry sentence, then print it exactly once."""
    print(validate_sentence(ENTRY_SENTENCE))


if __name__ == "__main__":
    main()
