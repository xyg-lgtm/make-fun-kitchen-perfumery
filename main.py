"""Print the Kitchen Perfumery contest entry exactly as stored in entry.txt."""

from pathlib import Path

TITLE = "Kitchen Perfumery: An Inspired-by J'adore Recipe"


def main() -> None:
    entry = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    print(TITLE)
    print("=" * len(TITLE))
    print()
    print(entry, end="")


if __name__ == "__main__":
    main()
