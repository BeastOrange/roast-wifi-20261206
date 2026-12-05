from collections.abc import Iterable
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


def write_first_writable(paths: Iterable[Path], content: str) -> Path | None:
    """Write content to the first writable destination in paths, creating parent dirs."""
    # Try the container mount first, then system temp, then a local directory fallback.
    for path in paths:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            return path
        except OSError:
            continue
    return None


def main() -> None:
    """Persist the roast entry with a trailing newline and print it to stdout."""
    write_first_writable(OUTPUT_PATHS, f"{ENTRY}\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
