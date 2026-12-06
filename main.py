#!/usr/bin/env python3
"""Machine-Written Warning Labels — v2 entry writer.

Writes one single-sentence product warning label, in the voice of an AI
filing an honest complaint about the human who owns it, to
/output/entry.txt. Deterministic: the same bytes on every run.
"""

import os
import sys


LABEL = (
    "WARNING: This human will carry you into the bathroom, "
    "drop you in the toilet, and leave a one-star review "
    "about your waterproofing."
)


def target_path() -> str:
    """Resolve the output path, honouring an override for local checks."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def gate_ok(text: str) -> bool:
    """Mirror the kit gate: UTF-8, 1-200 chars, not only whitespace."""
    if not text or text.strip() == "":
        return False
    if not (1 <= len(text) <= 200):
        return False
    text.encode("utf-8")
    return True


def emit(text: str, path: str) -> None:
    """Write the label exactly, with no trailing newline added."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main() -> int:
    if not gate_ok(LABEL):
        print("label fails the 1-200 char gate", file=sys.stderr)
        return 1
    path = target_path()
    emit(LABEL, path)
    # Self-check: read the file back and confirm it matches byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != LABEL:
            print("self-check failed: file differs from label", file=sys.stderr)
            return 1
    print("wrote %d chars to %s" % (len(LABEL), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
