"""Cold Email Formula Any Sales Team Can Send.

Drafts considered and rejected:
- A longer sequence with three follow-ups and a breakup email: complete,
  but over the 1000-character cap once the placeholders stay readable.
- A witty, personality-first opener ("your inbox called, it wants..."):
  memorable, yet it spends the first line on the sender instead of the
  prospect's trigger, which the brief weighs first.
- Subject lines built on curiosity gaps ("quick question", "thoughts?"):
  short, but vague clickbait that says nothing about the prospect.

The sent formula wins on the brief's order: three distinct subject
variants (pain, trigger, result-without-cost), a two-sentence opener
whose placeholders a rep fills in seconds, one low-friction CTA
(reply "send" beats booking a call), a proof slot, and a day-3
follow-up that gives an easy "later" exit. Every slot is product-
agnostic, so the same skeleton carries any offer.
"""

import os
import sys

TEXT = """SUBJECT (pick one):
1. {{first_name}}, quick idea for {{company}}'s {{pain_point}}
2. Saw {{trigger}} at {{company}} — worth a look?
3. {{result}} without {{usual_cost}}

Hi {{first_name}} — saw {{trigger: launch / hire / post}} at {{company}}. Teams like yours usually lose {{pain: hours / deals}} to {{problem}}; {{product}} fixes that by {{one-line mechanism}}, so you get {{measurable_result}} without {{tradeoff}}. {{proof: customer + number}}.

Worth a 12-minute look Thursday? Reply "send" and I'll share one example built on {{company}}'s own {{asset/data}} first — no call needed.

— {{sender}}

FOLLOW-UP (day 3): {{first_name}}, floating this up. If {{pain_point}} isn't a priority, reply "later" and I'll close the loop. If it is, "send" gets you the {{company}} example."""


def main() -> int:
    assert 1 <= len(TEXT) <= 1000
    assert TEXT == TEXT.strip()
    assert all(ch.isprintable() or ch == "\n" for ch in TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as err:
        print(f"could not write /output/entry.txt: {err}", file=sys.stderr)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
