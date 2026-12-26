"""Write Andy's locked one-line excuse for being late to work.

The program is deterministic: every run writes exactly the same
UTF-8 bytes to ``/output/entry.txt`` with no trailing newline.
The official gate requires a single line of 1-140 characters
that is not whitespace-only.
"""

from pathlib import Path

LINE = (
    "My coffee maker held me hostage until I admitted that work "
    "is not the most important relationship in my life."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def validate_line(line: str) -> str:
    """Enforce the full official gate and return ``line`` unchanged.

    Rules, each with its own specific ``ValueError``:
    - the value must be a ``str``;
    - it must be a single line: no newline (``\\n``) and no
      carriage return (``\\r``) anywhere in the text;
    - it must not be empty;
    - it must be at most ``MAX_CHARS`` (140) characters long;
    - it must not consist of whitespace only;
    - it must be encodable as UTF-8, so the bytes written to
      ``/output/entry.txt`` are always valid UTF-8.

    A line that passes every rule is returned exactly as given:
    never stripped, never re-wrapped, never given a trailing
    newline, so the output bytes stay byte-identical every run.
    """
    if not isinstance(line, str):
        raise ValueError(
            f"entry must be a str, got {type(line).__name__}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError(
            "entry must be a single line without newline or "
            "carriage return characters"
        )
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry must be at most {MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be whitespace only")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(
            f"entry must be encodable as UTF-8: {exc}"
        ) from exc
    return line


def write_entry(path: Path = OUTPUT_PATH, line: str = LINE) -> Path:
    """Validate ``line`` and write it as UTF-8 bytes without a newline."""
    validated = validate_line(line)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(validated.encode("utf-8"))
    return path


def main() -> None:
    """Write the locked entry line to the official output path."""
    write_entry()


if __name__ == "__main__":
    main()
