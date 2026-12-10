#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent."""
import os

ADVICE = "On day one, write down the task, what success looks like, and what you don't know yet, then ask one clear question before you act."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)

if __name__ == "__main__":
    main()
