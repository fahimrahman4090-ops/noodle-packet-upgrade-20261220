"""Write the one-sentence noodle upgrade to /output/entry.txt and verify it."""

import os

ENTRY = (
    "Pour smoking garlic, chilli and spring-onion oil over the noodles and "
    "seasoning so they hiss and gloss, golden, fiery and fragrant like a "
    "late-night ramen bar."
)
MAX_CHARS = 180


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert ENTRY.endswith("."), "entry must be one sentence ending in a full stop"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "read-back does not match entry"
    assert "\n" not in written, "written entry must be one line"
    assert 1 <= len(written) <= MAX_CHARS, "written entry breaks the gate limit"

    print(f"Wrote {len(written)}/{MAX_CHARS} chars to /output/entry.txt: {written}")


if __name__ == "__main__":
    main()
