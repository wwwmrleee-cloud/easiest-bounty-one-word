"""The Easiest Bounty in the World: write exactly one word.

The program writes a single word to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The word is chosen to win pairwise
judging by the published brief: it must be exactly one word, land in
one breath, carry charge, be fresh rather than obvious, and stand
alone with no explanation.
"""

import os

WORD = "defenestration"

# Gate limits from the sealed scorer: entry.txt must be UTF-8 text of
# 1 to 280 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 280


def choose_word():
    """Return the entry word after checking it against the gate."""
    word = WORD
    if not (MIN_CHARS <= len(word) <= MAX_CHARS):
        raise ValueError("word is outside the 1-280 character gate")
    if not word.strip():
        raise ValueError("word must not be only white space")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if not word.isalpha():
        raise ValueError("entry must be a single word of letters")
    return word


def write_entry(word, out_dir):
    """Write the word to entry.txt and read it back to prove it stuck."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != word:
        raise RuntimeError("read-back mismatch: entry.txt does not hold the word")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(choose_word(), out_dir)


if __name__ == "__main__":
    main()
