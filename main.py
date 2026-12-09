#!/usr/bin/env python3
"""The First $1,000 Playbook - make.fun bounty entry.

Writes one paragraph (the playbook) to /output/entry.txt.
Gate: UTF-8, 1-900 characters, not whitespace-only.
"""

import os

ENTRY = (
    "Day 1: open a free Upwork account as a cold-email specialist for roofers "
    "and post one offer: 100 personalized emails for $200, half paid up front "
    "via PayPal. Days 2-3: send 20 proposals a day to roofing companies in "
    "Dallas and Houston, each naming the owner, one recent Google review, and "
    "one storm-damaged roof nearby - the agent drafts each email in 90 seconds "
    "off the company's website. Day 4: the first owner replies from his truck "
    "between jobs; by Day 6 you deliver the 100 emails and collect the $100 "
    "balance. Days 5-7: repeat with four more roofers you already pitched. "
    "Startup cost: $0 - Upwork, Gmail, and the agent are free. Five roofers x "
    "$200 = $1,000, all in PayPal by Day 7 because you collect before you "
    "deliver. The twist: you never sell 'AI writing' - you sell booked roof "
    "inspections, and the roofer who gets three calls keeps you on a "
    "$200-a-week retainer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
