from pathlib import Path

ENTRY = "★☆☆☆☆ Sweet man, terrible client: as his wallet I've paid $9.99/mo since 2021 for a gym in a city he moved away from, and somehow I'm the one out of shape."


def validate_entry(entry: str) -> None:
    if not 1 <= len(entry) <= 199:
        raise ValueError("entry must be 1-199 characters long")
    if chr(10) in entry or chr(13) in entry:
        raise ValueError("entry must be a single line without newlines")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_entry(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
