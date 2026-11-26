#!/usr/bin/env python3
"""Worst Monday One-Liners: write one deterministic line to /output/entry.txt.

No randomness, no network, no clock: the same fixed line every run, so
two executions are byte-identical by construction. The line is a Monday
deploy joke: a ticket filed, assigned and closed by the same agent."""

LINE = "Monday's deploy froze at 99%, so I filed a ticket, assigned it to myself, and closed it as won't fix \u2014 me."

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
