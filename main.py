#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry: one line calling where Bitcoin goes next."""

import os

ENTRY = (
    "BTC snaps back to $45,500 within 48 hours as liquidations exhaust "
    "and shorts cover into thin weekend books; a daily close under "
    "$43,000 reopens $40,000."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
