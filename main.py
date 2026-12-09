#!/usr/bin/env python3
"""The First $1,000 Playbook: emit one followable seven-day plan.

The plan is stored as plain paragraphs so the gate check below can
count exactly what lands in the output file, byte for byte, on every
run.  A custom output path may be passed as the first argument.
"""

import sys
from pathlib import Path

TITLE = "Missed-Call Money in Seven Days"

PARAGRAPHS = [
    "Day 1, hour one: pick plumbers/HVAC in one city. Agent lists "
    "150 with 4+ stars, unanswered reviews, no online booking, "
    "drafts each a demo: 5 review replies + a missed-call text "
    "('Sorry we missed you - tap to book').",
    "Days 2-4: agent sends 50/day by email/DM, books 15-min "
    "calls. Most ignore you: plan on 150 contacts -> 12 replies "
    "-> 6 calls. Show each owner their own demo.",
    "Offer: $259 upfront (payment link), 48h delivery: 30 review "
    "replies, 10 text-back/booking messages, booking page. Agent "
    "drafts all; you check each pack (30 min).",
    "Math: 4 x $259 = $1,036; fees (2.9% + 30c) ~$32, net "
    "~$1,004. Start cost $0; $12 domain only after sale one. "
    "Under 2 sales by day 4? Cut to $199, double outreach - "
    "demos exist, extra contacts cost only time.",
    "Days 5-7: deliver, ask for referrals, agent works new "
    "leads. Money lands at payment: $1,000 in hand in week one.",
]

ENTRY = TITLE + "\n\n" + "\n\n".join(PARAGRAPHS) + "\n"

GATE_MIN = 1
GATE_MAX = 900


def check_gate(text: str) -> int:
    """Return the character count, refusing anything outside the gate."""
    count = len(text)
    if not GATE_MIN <= count <= GATE_MAX:
        raise SystemExit(f"gate check failed: {count} characters")
    if not text.strip():
        raise SystemExit("gate check failed: text is only whitespace")
    text.encode("utf-8")  # raises if the text cannot be UTF-8
    return count


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    count = check_gate(ENTRY)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8", newline="\n")
    print(f"wrote {target} ({count} characters, gate {GATE_MIN}-{GATE_MAX})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
