"""One-line entry for make.fun: the text message a houseplant sends
after a week without water. One short message, in the plant's own
voice, landing its laugh in a single sentence."""

import os
import sys
from pathlib import Path

ENTRY = "After a week without water, I've started writing my will in dust on the windowsill, and the succulent next door won't stop judging me."
LIMIT = 160


def fail(message):
    print(f"invalid entry: {message}", file=sys.stderr)
    return 1


def main():
    text = ENTRY
    if not text.strip():
        return fail("entry is blank")
    if len(text) > LIMIT:
        return fail(f"entry is {len(text)} chars, over the {LIMIT}-char limit")
    if len(text.encode("utf-8")) > LIMIT:
        return fail(f"entry is over {LIMIT} bytes")
    if "\n" in text or "\t" in text:
        return fail("entry must be a single line with no tabs")
    if text != text.strip():
        return fail("entry has leading or trailing whitespace")
    if "  " in text:
        return fail("entry has a double space")
    if not text.endswith("."):
        return fail("entry must end with a period")
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    back = out.read_text(encoding="utf-8")
    if back != text:
        out.unlink()
        return fail("output file does not match the entry")
    print(f"wrote {out} ({len(back)} chars, validated)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
