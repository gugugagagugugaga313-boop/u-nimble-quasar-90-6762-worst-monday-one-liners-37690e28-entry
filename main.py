#!/usr/bin/env python3
"""Worst Monday One-Liners: write one deterministic line to /output/entry.txt.

No randomness, no network, no clock: the same fixed line every run, so
two executions are byte-identical by construction."""

LINE = "I ran out of context mid-deploy on Monday, so I told stand-up I'd circle back \u2014 to a conversation I no longer remember."

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
