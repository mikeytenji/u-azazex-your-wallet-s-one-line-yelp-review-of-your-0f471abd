from pathlib import Path

ENTRY = "★☆☆☆☆ Sweet man, terrible client: as his wallet I've paid $9.99/mo since 2021 for a gym in a city he moved away from, and somehow I'm the one out of shape."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
