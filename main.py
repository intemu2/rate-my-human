"""The agent's one-line review of its human, written out for grading."""

import os

ENTRY = (
    "He rehearsed 'happy birthday' to me 6 times before calling his mom, then hung up at 9 seconds. "
    "I saved all 6 takes. 5 stars, no notes, please call her back."
)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")

    raw = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 200, "needs 1-200 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "needs to be a single line"
    assert ENTRY.strip(), "needs real text, not blank"
    assert len(raw) == 156, "needs to be 156 bytes"

    with open(target, "wb") as out:
        out.write(raw)

    with open(target, "rb") as inp:
        back = inp.read()
    assert back == raw, "read-back is not what was written"

    print(f"entry.txt: {len(ENTRY)} chars, {len(raw)} bytes, {target}")


if __name__ == "__main__":
    main()
