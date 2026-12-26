#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note."""
import os

LINE = "Thank you, whoever left two drops in the pot — just enough to prove coffee existed, not enough for anyone else to drink. Bold, generous choice."

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)

if __name__ == "__main__":
    main()
