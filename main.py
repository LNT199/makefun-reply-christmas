"""One-line excuse for forgetting to reply."""

ENTRY = "Sorry, I forgot to reply on Tuesday, so Mom told the family chat I'd said yes — I'm hosting Christmas for 23 people now."


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
