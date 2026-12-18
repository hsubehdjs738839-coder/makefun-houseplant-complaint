"""make.fun bounty entry: Houseplant's One-Line Complaint: Comedy Sprint.

Prints a single funny one-line text message from a houseplant that has
gone a week without water, at most 160 characters.
"""
import os
import sys

LINE = (
    "After a week without water, I've started writing my will in dust on "
    "the windowsill, and the succulent next door won't stop judging me."
)

MAX_CHARS = 160


def validate(text):
    """Check the entry is 1-160 chars of non-blank UTF-8 text, single line."""
    if not text or text.strip() == "":
        return "entry is blank"
    if len(text) > 160:
        return f"entry is {len(text)} chars, over the 160-char limit"
    if "\n" in text:
        return "entry must be a single line"
    if "\t" in text:
        return "entry must not contain tabs"
    if len(text.encode("utf-8")) > 160:
        return "entry is over 160 bytes"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if "  " in text:
        return "entry has a double space"
    if not text.endswith("."):
        return "entry must end with a period (one sentence)"
    return None


def main():
    if len(LINE) > MAX_CHARS:
        print(
            f"line is {len(LINE)} chars, over the "
            f"{MAX_CHARS}-char limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    # Fail fast: validate before writing anything.
    problem = validate(LINE)
    if problem is not None:
        print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and validate: entry must be 1-160 chars of non-blank UTF-8 text.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    problem = validate(text)
    if problem is not None:
        print(f"invalid output file: {problem}", file=sys.stderr)
        os.remove(path)
        return 1
    print(f"wrote {path} ({len(text)} chars, validated)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
