#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (make.fun text micro).

Writes the single entry line to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output, then ./output for local runs).
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""
import os
from pathlib import Path

ENTRY = (
    "I'd put 60% on this: by Dec 2027 BTC ends above $70,000, but AI agents "
    "settle over 90% of their payments in stablecoins\u2014Bitcoin becomes "
    "their savings account, not their wallet."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)
    # Re-read and verify exactly what the gate will see.
    back = path.read_text(encoding="utf-8")
    assert back == ENTRY
    assert 1 <= len(back) <= 200 and back.strip()
    print(f"wrote {path} ({len(back)} chars, {len(back.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
