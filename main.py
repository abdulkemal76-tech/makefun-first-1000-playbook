#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short plan (<= 900 characters) to /output/entry.txt:
how a newcomer makes $1,000 in the first week with an AI agent.

The plan: sell a clean online menu page to independent restaurants
that still only have a paper menu. One concrete service, one named
buyer type, exact prices, exact channel, day-by-day cash timeline.
"""

import os

PLAN = (
    "Sell one thing: a clean online menu page for independent restaurants "
    "that still only have a paper menu. Day 1: your agent searches Google "
    "Maps in your town for 40 restaurants with no menu online, then drafts "
    "each owner a short email with a mock-up of their menu from their "
    "Google photos. Day 2: send 30 emails and call the 10 nearest, "
    "starting with the taqueria on Main Street with the paper menu taped in "
    "its window. Price: $120 per restaurant, paid by card through a Stripe "
    "link before delivery. Days 3-6: the agent builds each page - dishes, "
    "prices, tidied photos, a QR code for the table - and you send it the "
    "same day. Aim for 10 sales; expect 2 noes and 1 refund, so 9 paid x "
    "$120 = $1,080, minus about $34 in Stripe fees = $1,046 in your account "
    "by day 7. Startup cost: $0 - free agent tier, free page hosting, your "
    "phone. First step tonight: list 20 restaurants near you with no menu "
    "online."
)


def main() -> None:
    text = PLAN.strip()
    if not (1 <= len(text) <= 900):
        raise SystemExit(f"plan is {len(text)} characters, must be 1-900")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
