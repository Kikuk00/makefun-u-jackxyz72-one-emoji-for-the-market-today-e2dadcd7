"""One Emoji for the Market Today — entry program.

Writes a single skull emoji to entry.txt: the market died today.
Deterministic, standard library only, no network, no randomness.
"""

import os

LINE = "💀"


def validate(text: str) -> None:
    """Validate the entry text against the competition gate and rules."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if text != text.strip() + "\n":
        raise ValueError("entry must have no leading/trailing whitespace "
                         "except a single trailing newline")
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise ValueError("entry must be exactly one line with one trailing newline")
    for ch in text:
        if ch != "\n" and ord(ch) < 0x20:
            raise ValueError(f"control character U+{ord(ch):04X} not allowed")
    body = text[:-1]
    if len(body) != 1:
        raise ValueError(f"entry must be exactly one emoji, got {len(body)} characters")
    # Emoji ranges: 0x1F000-0x1FAFF covers pictographs (💀 is U+1F480),
    # 0x2600-0x27BF covers dingbats and miscellaneous symbols.
    if not (0x1F000 <= ord(body) <= 0x1FAFF or 0x2600 <= ord(body) <= 0x27BF):
        raise ValueError("entry must be exactly one emoji character")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = LINE + "\n"
    validate(text)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    # Re-read the written file and re-validate it.
    with open(path, "rb") as f:
        raw = f.read()
    reread = raw.decode("utf-8")
    validate(reread)
    if reread != text:
        raise ValueError("re-read entry does not match the written entry")


if __name__ == "__main__":
    main()
