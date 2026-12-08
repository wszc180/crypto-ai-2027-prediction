"""One Bold Line: Crypto and AI Predictions for 2027 entry."""

from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")


def main() -> None:
    print(ENTRY.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()
