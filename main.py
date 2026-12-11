"""Entry for make.fun: BTC Tomorrow: The Sharpest One-Line Call.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = 'Bitcoin closes tomorrow at $51,400, driven by $820 million of spot-ETF inflows as buyers chase the breakout above $50,000.'

def write_entry(path, text):
    """Write text to path, then read it back and verify byte-identity."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt verification failed: content mismatch")


def validate_entry(text, limit):
    """Check the entry is one clean line within the character limit."""
    assert 1 <= len(text) <= limit, f"entry is {len(text)} chars, limit {limit}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    validate_entry(TEXT, 160)
    write_entry(os.path.join(out_dir, "entry.txt"), TEXT)

if __name__ == "__main__":
    main()
