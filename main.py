"""The funniest three-word production outage alert.

Exactly three words of alert, then a parenthetical that undercuts
them: every on-call engineer has blamed DNS first and been wrong,
usually at 3 a.m., usually in front of the whole incident channel,
and usually right before someone checks the expired certificate.
"""

import os
from pathlib import Path

MAX_CHARS = 140  # alert budget, narrator included

TEXT = "It's DNS Again (narrator: it was not DNS)"

assert "\n" not in TEXT
assert TEXT == TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS
assert len(TEXT.split("(")[0].split()) == 3


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
