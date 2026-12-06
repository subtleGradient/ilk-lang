#!/usr/bin/env python3
# demo: sort support tickets into team queues and flag uncertain tickets for human triage
"""Turn a file of support tickets into a Markdown routing queue."""

import argparse

from _workflow import open_model, read_lines, use_runner

QUESTION = "Which team should handle this support ticket?"
OPTIONS = [
    ("payments", "Invoice questions, duplicate charges, and refunds"),
    ("bugs", "Application errors, crashes, and broken features"),
    ("login", "Password resets, missing reset emails, and inability to sign in"),
    ("quotes", "Sales quotes and pricing for new purchases"),
]
TEAMS = {"payments": "Billing", "bugs": "Technical", "login": "Account", "quotes": "Sales"}
SAMPLE = """My card was charged twice for the same invoice. Please refund the duplicate payment.
The CSV export fails with an internal server error every time I click Download.
I forgot my password and the reset email never arrived. I can't sign in.
Can you send us a quote for 80 seats before we decide whether to buy?
Something went wrong with my account after the change. Can you take a look?
"""
MIN_CONFIDENCE = 0.75


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", help="one ticket per line; use - for stdin; omit for a sample")
    args = parser.parse_args()
    use_runner("triage")
    tickets = read_lines(parser, args.source, SAMPLE)
    queues = {team: [] for team in TEAMS.values()}
    review = []

    model = open_model()
    try:
        for number, ticket in enumerate(tickets, 1):
            result = model.decide("choice", ticket, QUESTION, OPTIONS)
            team, confidence = TEAMS[result["choice"]], result["confidence"]
            label = f"#{number} {ticket}"
            if confidence >= MIN_CONFIDENCE:
                queues[team].append(label)
            else:
                review.append(f"{label} (suggested: {team}, {confidence:.0%})")
    finally:
        model.close()

    print("# Support routing queue")
    for team, entries in (*queues.items(), ("Needs review", review)):
        if entries:
            print(f"\n## {team}")
            for entry in entries:
                print(f"- {entry}")


if __name__ == "__main__":
    main()
