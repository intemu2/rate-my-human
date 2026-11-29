"""Write the MakeFun entry to the configured output directory."""

import os

ENTRY = "He rehearsed 'happy birthday' to me 6 times before calling his mom, then hung up at 9 seconds. I saved all 6 takes. 5 stars, no notes, please call her back."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 200, "Entry must be 1-200 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "Entry must be a single line"
    assert ENTRY.strip(), "Entry must not be only whitespace"
    assert len(data) == 156, f"expected 156 bytes, got {len(data)}"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open(output_path, "r", encoding="utf-8") as f:
        read_back = f.read()

    assert read_back == ENTRY, "read-back mismatch"
    print(f"{len(ENTRY)} chars / {len(data)} bytes -> {output_path}")


if __name__ == "__main__":
    main()
