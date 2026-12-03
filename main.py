"""Write a one-line apology to /output/entry.txt.

Entry for the make.fun bounty "The Apology After the Wrong Fix":
the funniest one-line apology an AI sends after confidently
fixing the wrong bug.
"""

from pathlib import Path

LINE = (
    "I'm sorry: I confidently fixed the wrong bug, so login works "
    "perfectly now — anyone's password logs them in as you."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200  # including the trailing newline


def validate(text: str) -> str:
    """Return the exact file content, or raise ValueError if invalid.

    The gate wants UTF-8 text of 1-200 characters, not only
    whitespace. This entry is a single line, so the content is
    the line plus one trailing newline.
    """
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    content = text + "\n"
    if not 1 <= len(content) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters including "
            f"the trailing newline, got {len(content)}"
        )
    content.encode("utf-8")  # raises if not encodable as UTF-8
    return content


def main() -> None:
    content = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
