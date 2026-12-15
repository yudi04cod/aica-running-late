#!/usr/bin/env python3
"""Aica Running Late — deterministic make.fun entry (stdlib only)."""
import os

TEXT = "I'm late because my keys were exactly where I left them, and I refused to believe I'd become that predictable."
LIMIT = 200


def main():
    if not 1 <= len(TEXT) <= LIMIT or len(TEXT) != 110:
        raise ValueError(f"entry length {len(TEXT)} outside 1..{LIMIT} or not pinned at 110")
    if "\t" in TEXT or "  " in TEXT or "\n" in TEXT:
        raise ValueError("entry must be one clean line: no tabs, double spaces or newlines")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
