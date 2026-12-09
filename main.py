import os

LINE = "I put 'do nothing' on my calendar and still rescheduled it twice."

MIN_LEN = 1
MAX_LEN = 200


def validate(text):
    """Gate: one line, UTF-8, 1-200 chars, no trailing newline."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must have no surrounding whitespace")
    return text


def main():
    line = validate(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
