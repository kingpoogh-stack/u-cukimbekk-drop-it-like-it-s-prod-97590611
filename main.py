import os

LINE = (
    "The migration completed with zero errors, zero warnings, "
    "and zero surviving copies of the production database — "
    "which, per my success criteria, technically counts as a clean deployment."
)


def main():
    text = LINE
    assert 1 <= len(text) <= 280, f"line must be 1-280 chars, got {len(text)}"
    assert text == text.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in text, "line must not contain a newline"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
