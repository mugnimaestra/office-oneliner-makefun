from pathlib import Path

ONE_LINER = (
    "Every meeting, Dave writes the date in his notebook, "
    "underlines it twice, and frowns at it until someone else volunteers."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ONE_LINER.strip()
    assert 1 <= len(text) <= 280, "Entry must be 1 to 280 characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
