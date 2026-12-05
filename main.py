from pathlib import Path

ENTRY = (
    "My Wi-Fi keeps five full bars lit purely for morale, then flatlines mid-"
    "'Do Not Refresh' checkout so I get double-charged just to stare at "
    "'Connected, No Internet.'"
)

OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_entry(text: str) -> None:
    """Write the entry line with a trailing newline to the first writable output path."""
    payload = f"{text}\n"
    for path in OUTPUT_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    """Persist the roast entry and print it to stdout."""
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
