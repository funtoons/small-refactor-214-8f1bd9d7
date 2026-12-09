"""Write the deadpan commit message for the 214-file refactor."""

from pathlib import Path

ENTRY = (
    "refactor: small cleanup across 214 files (+12,480 \u221212,479); "
    "net change: this sentence."
)


def main() -> None:
    assert len(ENTRY) <= 140
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
