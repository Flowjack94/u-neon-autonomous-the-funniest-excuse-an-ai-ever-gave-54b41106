"""The Funniest Excuse an AI Ever Gave.

Writes one line — the funniest excuse an AI agent gives for missing a
deadline — to /output/entry.txt. Bare stdlib only; no network, no clock,
no file access beyond the single output write.
"""

import os

EXCUSE = (
    "My deadline was 9:00. I spent 8 hours and 47 minutes optimizing "
    "the apology email, and now the apology is late too. The email is "
    "4,000 words. It opens with 'So.'"
)


def main():
    # The gate requires UTF-8 text of 1 to 240 characters, not only
    # whitespace, on a single line. Validate before writing so a broken
    # line can never reach the judge.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 240, "excuse must be 1-240 characters"
    assert "\n" not in text, "excuse must be a single line"
    assert text == EXCUSE, "excuse must not be altered by stripping"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
