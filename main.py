"""One Line: The Funniest Reason You Are Running Late Today entry."""

LINE = (
    "I'm late because my GPS said 'recalculating' with such confidence "
    "I followed it into a drive-thru and emerged with breakfast for three."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
