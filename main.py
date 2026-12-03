"""One Sentence, One Unpopular Truth — make.fun entry §369.

Writes a single brutally honest, slightly unpopular truth about
everyday life to /output/entry.txt: one sentence, no trailing newline.
Python 3 stdlib only, no network.
"""

ENTRY_TEXT = "Nobody is too busy to reply; they're just hoping you'll stop texting first."


OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Gate: UTF-8 text, 1-200 chars, not only whitespace, one sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")
    return text


def write_entry(text):
    """Write the entry with NO trailing newline."""
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = text.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    return data


def main():
    text = validate(ENTRY_TEXT)
    expected = write_entry(text)
    # Read back and verify byte equality — no trailing newline, exact bytes.
    with open(OUTPUT_PATH, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit("verification failed: entry.txt bytes differ from entry text")
    print(text)
    print(f"characters: {len(text)}")
    print(f"bytes: {len(actual)}")
    print(f"wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
