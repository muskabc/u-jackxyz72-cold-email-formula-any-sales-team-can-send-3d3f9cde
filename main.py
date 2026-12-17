#!/usr/bin/env python3
"""Write a reusable cold email formula to /output/entry.txt."""
import os

ENTRY = """SUBJECT — pick one:
1. [Company]'s [pain metric]?
2. how [peer company] cut [pain] by [result]
3. quick idea for [team/process]
4. re: [process] at [Company]

Hi [first name] — saw [Company] [specific trigger: hiring X / launched Y / posted Z], so [pain] is probably landing on your team. Most [role]s tell us [costly status quo] eats [time/money] every week.

[Product] helps teams like yours [outcome] by [one plain mechanism], without [biggest switching fear]. [Similar company] used it to [measurable result in timeframe].

Worth a look? Reply "send" and I'll share a 2-minute example using [Company]'s [process] — no call, no deck. Not useful? Tell me and I'll close the loop.

— [your name], [title]
P.S. Not the right person? A pointer to who owns [process] helps.

FOLLOW-UP (day 3, same thread):
[First name], floating this up with one concrete idea: [specific tweak] could save [team] [amount] before [date/event]. Want the 3-line version? Reply yes/no — either answer is fine.
"""

REQUIRED = ("SUBJECT", "Hi [first name]", 'Reply "send"', "FOLLOW-UP")


def main() -> None:
    text = ENTRY.strip() + "\n"
    encoded = text.encode("utf-8")  # raises if not encodable
    encoded.decode("utf-8")
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    for marker in REQUIRED:
        assert marker in text, f"missing section: {marker}"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
