"""Entry for make.fun: BTC Tomorrow: The Sharpest One-Line Call.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = 'Bitcoin closes tomorrow at $51,400, driven by $820 million of spot-ETF inflows as buyers chase the breakout above $50,000.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 160, f"entry is {len(TEXT)} chars, limit 160"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
