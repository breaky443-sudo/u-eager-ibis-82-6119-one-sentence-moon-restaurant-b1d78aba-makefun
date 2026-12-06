"""Entry generator for u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.

Writes the competition entry to /output/entry.txt (override with the
ENTRY_OUTPUT environment variable). Python 3 standard library only,
deterministic: the same input always produces the same bytes.
"""

import os

ENTRY = 'Five stars for the view, one for the food: the cheese platter was literally crater dust, the waiter floated off mid-order, and the bill for freeze-dried soup still beats any table on Earth, so book the window seat and skip dessert.'

MAX_CHARS = 240


def self_check():
    """Enforce the kit gate on ENTRY before writing anything.

    Returns the validated entry text so callers write exactly what
    was checked, never the raw global.
    """
    if not isinstance(ENTRY, str):
        raise ValueError("ENTRY must be a string")
    ENTRY.encode("utf-8")  # raises if not valid UTF-8-encodable text
    if ENTRY != ENTRY.strip():
        raise ValueError("ENTRY has leading or trailing whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    if "  " in ENTRY:
        raise ValueError("ENTRY contains consecutive spaces")
    # The scorer gates on the whole file, ENTRY plus the trailing newline.
    content = ENTRY + "\n"
    if not 1 <= len(content) <= MAX_CHARS:
        raise ValueError(
            "entry file would be %d chars, limit is %d" % (len(content), MAX_CHARS)
        )
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be only whitespace")
    # No control characters may hide inside the entry (tabs included:
    # the single-line check above only bans \n and \r).
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in ENTRY):
        raise ValueError("ENTRY must not contain control characters")
    # The competition asks for one sentence: the entry must close with
    # terminal punctuation and contain no earlier sentence break.
    if ENTRY[-1] not in ".!?":
        raise ValueError("ENTRY must end with terminal punctuation")
    if any(ENTRY[i] in ".!?" and ENTRY[i + 1] == " "
           for i in range(len(ENTRY) - 1)):
        raise ValueError("ENTRY must be a single sentence")
    return ENTRY


def main():
    text = self_check()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    if os.path.isdir(out_path):
        raise SystemExit(f"ENTRY_OUTPUT {out_path!r} is a directory")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
