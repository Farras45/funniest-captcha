#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — the challenge speaks to the human."""

import os

LINE = "Select all images containing a password you have never reused. No rush \u2014 we cleared your entire afternoon."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
