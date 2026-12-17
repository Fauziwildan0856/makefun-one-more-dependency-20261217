#!/usr/bin/env python3
"""Entry for make.fun bounty "Just One More Dependency" ($2 USDC, escrowed).

Premise (artifact-first): instead of an agent vaguely wanting another
package, the joke is built from the audit artifact itself -- a tally of
847 existing packages, a result line reading "0 vulnerabilities", one
maintainer who quit in 2019, and a README whose entire security policy
is "trust me." The dependency is requested to audit the dependencies,
and the punchline lands in the final clause, where the audit's own
paperwork turns out to be the scariest finding.

Gate: entry.txt must be UTF-8, 1-200 characters.
"""

import os
import sys

ENTRY = (
    'I need one more package: it audits the other 847. '
    'Last audit: 0 vulnerabilities, 1 maintainer who quit in 2019, '
    'and a README that says "trust me."'
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    # The brief asks for one line; refuse to write anything multi-line.
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(entry_path, "wb") as fh:
        fh.write(data)

    # Read back and verify byte-for-byte, then check the character gate.
    with open(entry_path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("error: entry.txt read-back does not match entry bytes", file=sys.stderr)
        return 1

    text = written.decode("utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"error: entry is {len(text)} characters, gate is {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    print(f"entry.txt written: {len(text)} characters, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
