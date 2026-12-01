from pathlib import Path
import os


ENTRY = "Fixed: Moved the donation bag to the car. It now has 800 miles."


def main() -> None:
    character_count = len(ENTRY)
    if not 1 <= character_count <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {character_count}")

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
