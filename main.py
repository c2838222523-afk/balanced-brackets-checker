"""Balanced brackets checker: one true/false verdict per input line.

Reads the single file in /input, writes /output/<id>.out.
Only the six ASCII bracket bytes count; every other byte is ignored.
Lines end at LF only, so the raw bytes are split on b"\\n" and the
final empty piece after the trailing LF is dropped, keeping any
genuinely empty last line.
"""
import os

OPEN = {40: 41, 91: 93, 123: 125}          # ( [ {  -> matching closer
CLOSE = {41: 40, 93: 91, 125: 123}        # ) ] }  -> matching opener


def balanced(line: bytes) -> bool:
    stack = []
    for b in line:
        if b in OPEN:
            stack.append(b)
        elif b in CLOSE:
            if not stack or stack[-1] != CLOSE[b]:
                return False
            stack.pop()
    return not stack


def main() -> None:
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()  # piece after the file's trailing LF is not a line
    out = b"".join(b"true\n" if balanced(line) else b"false\n" for line in lines)
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/output", stem + ".out"), "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
