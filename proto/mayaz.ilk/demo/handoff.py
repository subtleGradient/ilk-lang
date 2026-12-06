#!/usr/bin/env python3
# demo: turn shift notes into a checklist of outstanding work and flag ambiguous notes
"""Extract a next-shift checklist from notes without inventing tasks."""

import argparse

from _workflow import open_model, read_lines, use_runner

QUESTION = "Which label best fits this handoff note?"
ACTION = "action required"
OPTIONS = [
    (ACTION, "The note assigns a task or tells the next shift what to do"),
    ("no action required", "The note only gives an update or mentions work already completed"),
]
SAMPLE = """The deliveries are complete; no follow-up is needed.
The next shift must call the carrier at 8 a.m. to confirm the pickup slot.
The loading dock was quiet throughout the afternoon.
Please reconcile the two unmatched invoices before closing the register.
The supplier mentioned they might send a revised packing list.
"""
MIN_CONFIDENCE = 2 / 3


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", help="one note per line; use - for stdin; omit for a sample")
    args = parser.parse_args()
    use_runner("handoff")
    notes = read_lines(parser, args.source, SAMPLE)
    tasks, review, updates = [], [], []

    model = open_model()
    try:
        for note in notes:
            result = model.decide("choice", note, QUESTION, OPTIONS)
            if result["confidence"] < MIN_CONFIDENCE:
                review.append(f"{note} ({result['probabilities'][ACTION]:.0%} action)")
            elif result["choice"] == ACTION:
                tasks.append(note)
            else:
                updates.append(note)
    finally:
        model.close()

    print("# Next-shift checklist")
    for task in tasks:
        print(f"- [ ] {task}")
    if not tasks:
        print("No clear outstanding tasks found.")
    if review:
        print("\n## Confirm with the outgoing shift")
        for note in review:
            print(f"- {note}")
    if updates:
        print("\n## For reference")
        for note in updates:
            print(f"- {note}")


if __name__ == "__main__":
    main()
