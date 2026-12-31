#!/usr/bin/env python3
"""Rebuild PROMPT.md and ramble-to-prompt.zip from skills/ramble-to-prompt/SKILL.md.

Run with --check to report whether they are up to date without writing.
"""
import io
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/ramble-to-prompt/SKILL.md"

text = SKILL.read_text(encoding="utf-8")
body = text.split("---\n", 2)[2].lstrip()
prompt = (
    "Follow these instructions for the rest of this chat. When a "
    "request I send reads like messy dictation, fix it without being asked. "
    "Where they say \"the user\", they mean me. Reply \"Ready\" and "
    "wait for my first message.\n\n" + body
).encode("utf-8")

buf = io.BytesIO()
with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
    # A fixed date keeps the zip identical between builds.
    info = zipfile.ZipInfo("ramble-to-prompt/SKILL.md", (2026, 1, 1, 0, 0, 0))
    info.external_attr = 0o644 << 16
    z.writestr(info, text.encode("utf-8"))

outputs = {"PROMPT.md": prompt, "ramble-to-prompt.zip": buf.getvalue()}
if "--check" in sys.argv:
    stale = [n for n, d in outputs.items()
             if not (ROOT / n).exists() or (ROOT / n).read_bytes() != d]
    if stale:
        sys.exit(f"Out of date: {', '.join(stale)}. Run python3 scripts/build.py")
    print("Up to date")
else:
    for name, data in outputs.items():
        (ROOT / name).write_bytes(data)
        print("Wrote", name)
