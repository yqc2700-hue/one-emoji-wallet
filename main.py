"""One-emoji entry: prints the wallet emoji and writes it to output/entry.txt."""

from pathlib import Path

TEXT = "🫠"


def main() -> None:
    out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
