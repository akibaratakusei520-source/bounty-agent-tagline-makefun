"""One-line pitch for a bounty-winning agent on make.fun."""

LINE = (
    "Give me a make.fun bounty at breakfast; by lunch the code is "
    "shipped, the checks are green, and the prize is mine."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
