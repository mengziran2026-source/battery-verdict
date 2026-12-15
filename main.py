"""Write the phone-battery verdict to /output/entry.txt for the make.fun gate."""

from pathlib import Path

ENTRY = "You watched a digital detox video instead of charging me. Here's your detox."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
