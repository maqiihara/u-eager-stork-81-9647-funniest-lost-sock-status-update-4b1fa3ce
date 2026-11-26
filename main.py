#!/usr/bin/env python3
"""Funniest Lost Sock Status Update.

One status update (at most 120 characters) written in the voice of a lost
sock that has ended up somewhere it should not be.
"""
import os

ENTRY = "Status: I live in a guitar case now. Rent-free, great acoustics, but the landlord shreds at 2 a.m."


def validate(text):
    """Mirror the sealed gate: UTF-8 text of 1 to 120 characters, not only white space."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-120")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
