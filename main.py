"""Write the phone-battery verdict to /output/entry.txt for the make.fun gate."""

from pathlib import Path

ENTRY = "You watched a digital detox video instead of charging me. Here's your detox."
OUTPUT = Path("/output/entry.txt")

MAX_CHARS = 200
MAX_WORDS = 25


def word_count(text: str) -> int:
    return len(text.split())


def validate(text: str) -> None:
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over {MAX_CHARS}")
    words = word_count(stripped)
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, over {MAX_WORDS}")


def main() -> None:
    line = ENTRY + "\n"
    validate(line)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
