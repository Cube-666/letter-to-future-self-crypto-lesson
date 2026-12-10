#!/usr/bin/env python3
"""Write a letter to my future self about one crypto lesson.

The lesson is specific: I once watched a coin I had already decided
to sell climb for one more hour, cancelled my plan, and then held
it all the way down because admitting the plan was right felt worse
than losing. The letter keeps that moment, the cost, and the new
habit in one short piece addressed to the person I will become.
"""

import os

LETTER = """Dear future me,

Remember the night you cancelled your sell order because the chart climbed one more hour? You called the plan too cautious, then held through every red candle — not from belief, but because selling meant admitting you had known better at 9 p.m.

That coin taught me: urgency is not information. Now I write my exit before I buy, and let the calmer me outvote the excited one.

If you read this mid-panic, breathe and follow the note you left yourself. I trust you.

— Past you"""

REQUIRED_PHRASES = [
    "Dear future me",
    "cancelled your sell order",
    "urgency is not information",
    "write my exit before I buy",
    "Past you",
]


def build_letter() -> str:
    """Return the letter after checking its form and gate limits."""
    text = LETTER.strip()
    assert 1 <= len(text) <= 500, f"letter must be 1-500 chars, got {len(text)}"
    assert text.startswith("Dear future me"), "letter must address future self"
    assert text.endswith("Past you"), "letter must close as past self"
    for phrase in REQUIRED_PHRASES:
        assert phrase in text, f"missing required phrase: {phrase}"
    return text


def main() -> None:
    text = build_letter()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    print(f"\n[{len(text)} characters]")


if __name__ == "__main__":
    main()
