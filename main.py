"""The Printer Finally Answers - make.fun entry.

Writes one funny single-line comeback from the office printer to entry.txt.
Stdlib only, no network, deterministic.
"""

import os

# One line, 92 characters. The gate (RULES.txt) allows 1-240.
# The joke: two real-sounding error codes, then a third the printer
# confesses it invented — the twist lands on the person staring at it.
LINE = "Error 51: paper jam. Error 52: paper jam. Error 53: I made that one up, and you believed me."

# Enforce the gate locally: a line outside 1-240 characters is refused.
assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
