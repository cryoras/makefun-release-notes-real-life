"""Write one line of 1-160 UTF-8 characters with no trailing newline.

The destination is /output/entry.txt, overridden by $OUTPUT_PATH.
"""

from pathlib import Path
import os


ENTRY = "Fixed: Moved the donation bag to the car. It now has 800 miles."


def validate_entry(entry: str) -> None:
    character_count = len(entry)
    if not 1 <= character_count <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {character_count}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no trailing newline")
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
