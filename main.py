"""Entry for Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

Writes the one-line entry to $OUTPUT_DIR/entry.txt (default /output).
Stdlib only; the line is checked against the competition limit first.
"""
import os
from pathlib import Path

LIMIT: int = 180
LINE = "I didn't drop it at 99%; I paused so you could appreciate the first 98% and reconsider downloading a 40GB update over my one working antenna."

def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
