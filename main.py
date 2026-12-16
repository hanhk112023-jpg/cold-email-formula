"""Cold Email Formula Any Sales Team Can Send.

Drafts considered and rejected:
- A longer sequence with three follow-ups and a breakup email: complete,
  but over the 1000-character cap once the placeholders stay readable.
- A witty, personality-first opener ("your inbox called, it wants..."):
  memorable, yet it spends the first line on the sender instead of the
  prospect's trigger, which the brief weighs first.
- Subject lines built on curiosity gaps ("quick question", "thoughts?"):
  short, but vague clickbait that says nothing about the prospect.
- The previous draft's double ask (a 12-minute call AND reply "send"):
  two CTAs split the reply; the brief wants exactly one.
- A referral P.S. ("who owns this?"): a classic, but it smuggles in a
  second CTA and breaks the single-ask rule.

The final formula wins on the brief's order: four subject variants on
four different angles (pain, trigger, peer proof, time saved), an
opener that runs trigger -> hidden cost in two sentences, one value
line (outcome + mechanism + no tradeoff) backed by a named proof slot
with a timeframe, and a single low-friction CTA — reply "send" for an
example built from the prospect's own asset, no call or deck. The
day-3 follow-up repeats that one ask and adds an easy "later" exit.
Every slot is product-agnostic, so any sales team can fill it in
seconds and send.
"""

import os
import sys

TEXT = """FORMULA — replace every {{slot}}, pick one subject, send.

SUBJECT:
1. {{first_name}}, an idea for {{company}}'s {{pain_point}}
2. Saw {{trigger}} at {{company}} — worth fixing {{pain}}?
3. How {{peer}} got {{result}} without {{usual_cost}}
4. {{company}}'s {{process}}, in {{time_saved}}?

Hi {{first_name}} — noticed {{specific_trigger: launch / hire / post}} at {{company}}. When that happens, {{team}} often loses {{cost: hours / deals}} to {{problem}}.

{{product}} helps {{similar_teams}} {{measurable_outcome}} by {{one-line_mechanism}}, without {{tradeoff}}. {{customer}} got {{proof_number}} in {{timeframe}}.

Want a 2-minute example built from {{company}}'s own {{asset/data}}? Reply "send" and it's yours — no call, no deck. Not useful? Delete it.

— {{sender_name}}, {{sender_company}}

FOLLOW-UP (day 3): {{first_name}}, floating this to the top. Reply "send" for the {{company}} example, or "later" and I'll close the loop — either answer helps."""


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
