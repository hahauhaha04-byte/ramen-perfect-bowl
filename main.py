from pathlib import Path


LINE = (
    "Simmer chicken stock, ginger, and garlic 10 min; ladle over bowl-whisked soy, miso, sesame oil, and mayo for creamy body; add fresh wavy ramen boiled 2 min; top with 6-min egg, scallions, and nori."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
