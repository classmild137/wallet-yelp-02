#!/usr/bin/env python3
"""Write one tired wallet's Yelp review to /output/entry.txt.

The review is a single fixed line, hand-written for this bounty, so
every run emits identical bytes and the grader sees the same text
twice. The wallet does the rating here: two stars for an owner who
keeps emptying it, with the receipts to prove it.
"""

import os
import sys

# The whole entry. It opens with the star rating, names the 1:47am
# impulse buy and the forgotten subscription only a wallet would
# remember, and closes warm instead of bitter: the receipts stay.
REVIEW = (
    "★★☆☆☆ Would not be emptied here again: $58 'lucky' desk plant "
    "at 1:47am, gym app unopened yet billing since spring, me running "
    "on lint — but he keeps my receipts like love letters, so I stay."
)

MAX_CHARS = 199


def destination(argv):
    """Decide where the review lands.

    The grader runs the program bare and reads /output/entry.txt.
    A path argument, or MAKEFUN_OUTPUT_DIR, redirects the write so
    the entry can be rehearsed locally without touching /output.
    """
    if len(argv) > 1:
        return argv[1]
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check_gate(review):
    """Hold the line to the bounty gate before anything is written."""
    assert 1 <= len(review) <= MAX_CHARS, "outside the 1-199 char gate"
    assert review == review.strip(), "stray whitespace at an edge"
    assert "\n" not in review, "a Yelp review here is one line only"
    # Star-rating energy up front: two stars earned, three withheld.
    stars = review.split(" ", 1)[0]
    assert stars == "★★☆☆☆" and len(stars) == 5, "must open ★★☆☆☆"
    # Specifics only the wallet was present for.
    assert "$58" in review and "1:47am" in review, "keep the impulse buy"
    assert "gym app" in review and "spring" in review, "keep the sub"
    # The warm turn is the landing; do not let an edit lose it.
    assert review.endswith("so I stay."), "must land the warm turn"
    # The gate reads UTF-8 characters, stars and dash included, so
    # prove the line survives an encode/decode round trip intact.
    assert review.encode("utf-8").decode("utf-8") == review


def main(argv):
    check_gate(REVIEW)
    path = destination(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = (REVIEW + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    # Read the file back and insist on exactly the review plus one
    # newline: no truncation, no second line, no encoding surprise.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == payload, "round-trip mismatch"
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    assert written.decode("utf-8").rstrip("\n") == REVIEW
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
