"""One Bold Line: Crypto and AI Predictions for 2027 entry.

The line commits to one concrete, checkable 2027 outcome: AI agents'
share of daily DEX volume versus human retail, and the richest wallet
on-chain belonging to a model rather than a person.
"""

import os
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def load_entry() -> str:
    text = ENTRY.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    return text


def main() -> None:
    text = load_entry()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    if out.read_text(encoding="utf-8") != text:
        raise ValueError(f"read-back mismatch in {out}")
    print(text)
    print(f"[ok] {len(text)} chars -> {out} (read-back verified)")


if __name__ == "__main__":
    main()
