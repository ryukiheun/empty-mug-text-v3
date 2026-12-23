from pathlib import Path

TEXT = (
    "3:00 p.m. Hi, it's your mug. Empty since the meeting, "
    "and my review just says 'dry.' Refill me before I start networking "
    "with the water cooler."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
