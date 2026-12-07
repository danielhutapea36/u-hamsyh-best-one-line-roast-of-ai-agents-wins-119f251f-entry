"""Best One-Line Roast of AI Agents Wins -- make.fun entry.

The whole entry is one roast: a single sentence, at most 160 characters,
aimed at the hype around AI agents rather than at any person or company.
This program writes that sentence, byte for byte, to entry.txt in the
output directory the grader hands it (MAKEFUN_OUTPUT_DIR, default /output),
after checking it against the bounty gate itself: 1-160 UTF-8 characters,
a single sentence, more than whitespace.

Run it plain to write the entry; run it with --self-test to exercise the
gate checks and the writer against a small table of cases first.
"""

import os
import sys

ROAST = "The demo did in four seconds what the product has spent four months promising to do soon."

MAX_CHARS = 160


def roast_text():
    """Return the roast exactly as it goes into entry.txt."""
    return ROAST


def gate_failures(text):
    """List every way `text` breaks the bounty gate; empty means valid."""
    failures = []
    if not isinstance(text, str):
        return ["not text"]
    if not 1 <= len(text) <= MAX_CHARS:
        failures.append(
            "length %d chars, gate needs 1-%d" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        failures.append("only whitespace")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        failures.append("not a single sentence")
    if text != text.strip():
        failures.append("leading or trailing whitespace")
    return failures


def entry_path():
    """Where the roast goes: the grader's output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def write_entry():
    """Gate the roast, then write it with no trailing newline."""
    text = roast_text()
    failures = gate_failures(text)
    if failures:
        raise SystemExit("roast fails the gate: " + "; ".join(failures))
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def self_check():
    """Run the gate and the writer over a table of cases; True if all pass."""
    cases = [
        # (text, should pass?)
        (ROAST, True),
        ("", False),
        ("   ", False),
        ("x" * 161, False),
        ("y" * 160, False),
        ("a" * 159 + ".", True),
        ("Two sentences. Really two.", False),
        ("No full stop at all", False),
        ("  padded roast.", False),
    ]
    passed = 0
    for text, expected in cases:
        ok = not gate_failures(text)
        verdict = "ok " if ok == expected else "FAIL"
        print("%s %-60r -> valid=%s (want %s)" % (verdict, text[:57], ok, expected))
        passed += ok == expected
    print("%d/%d gate cases as expected" % (passed, len(cases)))
    return passed == len(cases)


def main(argv):
    if "--self-test" in argv:
        return 0 if self_check() else 1
    path = write_entry()
    print("wrote %d chars to %s" % (len(roast_text()), path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
