from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
EXCUSE = (
    "I didn't die at 12%; I need the rest to keep flashing "
    "that empty-battery icon out of spite."
)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
