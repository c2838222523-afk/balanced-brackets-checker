"""Balanced brackets checker: one true/false verdict per input line.

Reads the single file in /input, writes /output/<id>.out.
Only the six ASCII bracket bytes count; every other byte is ignored,
wherever it stands (quotes, backslashes, wide brackets, NUL, BOM).
Lines end at LF only: raw bytes are split on the LF byte and the
empty piece after the file's trailing LF is dropped, so a genuinely
empty last line (file ending in two LFs) still gets its own verdict.
A list is the stack, so 10,800-deep nests need no recursion.
Crossed kinds such as ([)] fail: a closer must match the latest opener.
An opener left open, or a closer with nothing open, also fails the line.
A line with no bracket at all, empty or blank, is balanced.
"""
import os

OPENERS = frozenset((40, 91, 123))                 # ( [ {
MATCH = {41: 40, 93: 91, 125: 123}                # closer -> opener


def balanced(line: bytes) -> bool:
    stack = []
    append = stack.append
    pop = stack.pop
    for b in line:
        if b in OPENERS:
            append(b)
        elif b in MATCH:
            if not stack or stack[-1] != MATCH[b]:
                return False
            pop()
    return not stack


def main() -> None:
    name = os.listdir("/input")[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()  # piece after the trailing LF is not a line
    out = b"".join(b"true\n" if balanced(line) else b"false\n" for line in lines)
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/output", stem + ".out"), "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
# Verdicts are lowercase true/false, one per input line, LF-terminated.
# Empty or blank lines have no brackets, so they are balanced: true.
