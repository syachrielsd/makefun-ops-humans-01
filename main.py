"""make.fun entry: AI Agents or Humans — One Line (ops-humans-01).

Writes a single line answering: by the end of 2027, who earns more,
AI agents or humans? Built under the user's standing instruction:
"gas in semua misi yang mepet, lu bisa cek sendiri" (21 Nov 2026).

The line was chosen by an internal tournament over 28 candidate
variants (both sides drafted, head-to-head, winner advances). Winner
takes the HUMANS side on one mechanism: agents can bill, but they
cannot bank. The money lands with the human who pointed the agent
at the work. Final clause reframes the win as leverage.
"""

import os
from pathlib import Path

ENTRY = (
    "Humans earn more by 2027: an agent bills $1 million and banks $0; "
    "the human who pointed it at the work banks the million and calls "
    "it leverage."
)


def main() -> None:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # MAKEFUN_OUTPUT_DIR names a directory; a trailing "entry.txt" is
    # tolerated so either form works.
    target = Path(raw)
    out_path = target if target.suffix == ".txt" else target / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    out_path.write_text(text, encoding="utf-8")
    # Read back: prove the file on disk is byte-for-byte the line.
    assert out_path.read_text(encoding="utf-8") == text


if __name__ == "__main__":
    main()
