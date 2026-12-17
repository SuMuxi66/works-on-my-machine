"""Emit the Works on My Machine one-liner for the judge."""
from pathlib import Path

WINNING_LINE = (
    "My machine has seen this code at its worst and stayed; "
    "yours is meeting it for the first time and, frankly, reacting normally."
)

def main() -> None:
    assert 1 <= len(WINNING_LINE) <= 280
    assert "\n" not in WINNING_LINE
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(WINNING_LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
