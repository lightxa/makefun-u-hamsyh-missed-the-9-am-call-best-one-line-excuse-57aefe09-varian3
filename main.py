"""One-line excuse for missing the 9 AM call.

Scene: a toddler, a rice cooker, a wife as witness, and a phone
found at 9:07. The counted time and the witness make it believable;
the last three words carry the payoff. No alarm, no traffic.
"""

import os

ENTRY = (
    "Sorry, my toddler hid my phone in the rice cooker; "
    "my wife found it at 9:07, warm, silent and lightly steamed."
)


def validate(text):
    """Gate: UTF-8 text, 1 to 120 characters, one line, not blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    text.encode("utf-8")
    return text


def output_path():
    """Prefer the grader path; fall back beside this file locally."""
    preferred = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        return preferred
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        fallback_dir = os.path.join(here, "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.txt")


def main():
    text = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
