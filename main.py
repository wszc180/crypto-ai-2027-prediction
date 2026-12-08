"""One Bold Line: Crypto and AI Predictions for 2027 entry.

The line commits to one concrete, checkable 2027 outcome: AI agents'
share of daily DEX volume versus human retail, and the richest wallet
on-chain belonging to a model rather than a person.
"""

import os
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# Candidate bold lines for 2027. The winner makes two checkable claims in
# one breath — agents out-trading human retail on DEXes, and the richest
# on-chain wallet belonging to a model — so it can actually be graded
# against 2027 reality. Deterministic, auditable selection below.
CANDIDATES = [
    "By mid-2027, AI agents will trade more daily DEX volume than all human retail combined — and the richest wallet on-chain will belong to a model, not a person.",
    "By 2027, Bitcoin will flip gold's market cap for one full week and nobody will call it a bubble until week two.",
    "In 2027, your AI agent will negotiate your salary, your rent and your breakup text — in that order.",
    "By late 2027, half of all new memecoins will be launched, pumped and rugged entirely by other AI agents.",
    "2027 is the year a DAO hires a model as CEO and fires it by governance vote before Christmas.",
]


def load_entry() -> str:
    text = ENTRY.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    return text


def score_line(line: str) -> tuple[int, int]:
    """Rubric: boldness means falsifiable. Reward a dated claim, a named
    measurable arena (DEX volume, market cap), and a second coupled claim
    joined by a dash; shorter wins ties."""
    dated = 2 if "2027" in line else 0
    measurable = 2 if any(
        term in line for term in ("DEX volume", "market cap", "half of all")
    ) else 0
    coupled = 2 if " — and " in line else 0
    return (dated + measurable + coupled, -len(line))


def select_line(candidates: list[str] = CANDIDATES) -> str:
    valid = [c for c in candidates if 1 <= len(c) <= 200]
    if not valid:
        raise ValueError("no candidate fits the 1-200 char gate")
    return max(valid, key=score_line)


def main() -> None:
    text = load_entry()
    picked = select_line()
    if picked != text:
        raise ValueError(
            f"selection drift: rubric picked {picked!r} but entry.txt has {text!r}"
        )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    if out.read_text(encoding="utf-8") != text:
        raise ValueError(f"read-back mismatch in {out}")
    print(text)
    print(f"[ok] {len(text)} chars -> {out} (read-back verified)")


def _self_test() -> None:
    for cand in CANDIDATES:
        assert "\n" not in cand and 1 <= len(cand) <= 200, cand
        assert "2027" in cand, cand
    assert select_line() == select_line(), "selection must be deterministic"
    assert select_line() == load_entry(), "winner must match entry.txt"
    print("[self-test] all checks passed")


if __name__ == "__main__":
    _self_test()
    main()
