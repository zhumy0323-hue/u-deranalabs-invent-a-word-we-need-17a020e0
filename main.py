#!/usr/bin/env python3
"""Invent a Word We Need -- entry generator.

Writes one invented English word plus a one-line definition to
/output/entry.txt. Standard library only, no network, no randomness:
every run produces exactly the same bytes.
"""

from pathlib import Path

ENTRY = "Roomnesia (n.): the instant amnesia of walking into a room and forgetting why you went there."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert len(ENTRY) <= 140, f"entry too long: {len(ENTRY)} chars"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    assert ENTRY.startswith("Roomnesia"), "entry must start with the invented word"
    word = ENTRY.split(" ", 1)[0]
    assert word.isalpha(), "invented word must be a single alphabetic token"
    assert "(n.)" in ENTRY, "entry must carry a part-of-speech label"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    assert OUTPUT_PATH.read_text(encoding="utf-8") == ENTRY
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
