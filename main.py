from pathlib import Path

LINE = (
    "Let gravity pull springy noodles into hot miso-ginger broth topped "
    "with a soft egg, scallions, corn, chili oil, and nori, then slurp immediately."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
