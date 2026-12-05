"""One Emoji for the Market Today (06/12/2026).

The pick: a pig face.

Wall Street's oldest rule about days like today: bulls make money,
bears make money, pigs get slaughtered. On 04-05/12 BTC fell to about
$41,700, its lowest since January 2024, and the fall forced about
$3.9B of leveraged positions closed in 24 hours, wiping out roughly
500,000 traders -- almost all of them longs. The greedy pigs were the
ones slaughtered. One glyph, no words, four bytes of UTF-8.
"""

import os
import sys

EMOJI = "\U0001F437"  # PIG FACE, U+1F437, 4 bytes UTF-8


def output_path():
    """Resolve the entry path the grader mounts.

    The harness sets MAKEFUN_OUTPUT_DIR; OUT_DIR is the fallback.
    Never write anywhere else.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(path):
    """Read the output back and fail loudly unless it is exactly the pick.

    Exactly one character, exactly the pig face, exactly 4 bytes of
    UTF-8, no whitespace, no newline. A wrong output must never ship.
    """
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == EMOJI, "entry is not the chosen emoji: %r" % text
    assert len(text) == 1, "entry must be exactly 1 character, got %d" % len(text)
    assert len(raw) == 4, "entry must be exactly 4 bytes UTF-8, got %d" % len(raw)
    assert text.strip() == text, "entry must not contain whitespace"
    assert text == text.strip(), "entry must not contain whitespace"


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    validate(path)


if __name__ == "__main__":
    main()
    sys.exit(0)
