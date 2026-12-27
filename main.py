#!/usr/bin/env python3
"""Your Umbrella Broke in the Rain: its funniest excuse.

The judge compares excuses pairwise, in this order: the umbrella's own
excuse for flipping or snapping in a downpour; a shameless premise that
sounds almost reasonable for half a second; a specific everyday detail
(the gust, the puddle, the meeting); a punchline that lands cleanly in
one line; and a single sentence of 200 characters or fewer.

So this program drafts excuses from genuinely different premises,
scores each against those criteria in that order, and writes the
winner.  Stock premises (the wind was simply too strong, the umbrella
quit its job, its contract covered drizzle only) are marked down on
originality: they are the first ideas everyone has.  The winning
premise stacks a specific gust outside an interview, the owner's
habit of leaving the umbrella in taxis, and a personal punch in the
final words.
"""

import os
import sys

# (excuse, premise, detail, punch, originality) -- each scored 0..5.
# "premise" is the shameless-yet-almost-reasonable quality the judge
# weighs first; "detail" is the concrete everyday grounding; "punch"
# is how cleanly the last words land with nothing dangling after them.
CANDIDATES = [
    # Polish variants of the winning premise, re-judged head to head:
    # "abandoned" accuses the owner more pettishly than "left", "three
    # different taxis" is the counted grievance, and "holding us
    # together" puts the personal punch in the final words without the
    # extra bulk of "in this relationship holding it together".
    (
        "I flipped inside out in that gust outside your interview "
        "because you've abandoned me in three different taxis, and "
        "I refuse to be the only one holding us together.",
        5, 5, 5, 4,
    ),
    (
        "I flipped inside out in that gust outside your interview "
        "because, after three taxis you left me in, I refuse to be "
        "the only one holding us together.",
        5, 5, 5, 3,
    ),
    (
        "I flipped inside out in that gust outside your interview "
        "because you've left me in three taxis, and I refuse to be "
        "the only one in this relationship holding it together.",
        5, 5, 4, 4,
    ),
    (
        "I survived a hundred drizzles for you, but that sideways "
        "gust hit as you sprinted for your interview, and I refuse "
        "to be the only one who showed up prepared.",
        4, 5, 5, 3,
    ),
    (
        "I didn't snap, I resigned: you sprinted through that gust "
        "to a job interview holding a $6 gas-station umbrella like "
        "I was union labor.",
        4, 5, 4, 3,
    ),
    (
        "That gust flipped me inside out outside your interview, so "
        "I stayed that way: I'm still technically the hotel lobby's "
        "umbrella, and this was my one chance to escape.",
        4, 4, 5, 5,
    ),
    (
        "I flipped inside out because that gust caught us sprinting "
        "to your interview, and I wasn't about to be the only thing "
        "in this relationship holding it together.",
        5, 4, 5, 3,
    ),
    (
        "I snapped in that gust because you sprinted to your "
        "interview holding me sideways like a lance, and nobody "
        "consulted me on aerodynamics.",
        4, 5, 4, 4,
    ),
    (
        "I held through a hundred drizzles; when the gust flipped "
        "me outside your interview, I stayed inside out so the "
        "puddle wouldn't be the only thing reflecting badly on you.",
        3, 5, 4, 4,
    ),
    (
        "I flipped inside out in that gust outside your interview "
        "because you keep introducing me as the cheap one.",
        4, 4, 5, 4,
    ),
    (
        # Spelled out: "9 a.m." carries full stops that read as extra
        # sentences and would trip the one-sentence gate.
        "I only signed up for drizzle, and when that gust turned me "
        "inside out outside your nine o'clock interview, I figured "
        "one of us should arrive looking employable.",
        3, 5, 5, 3,
    ),
    (
        "The wind was simply too strong and I could not hold on "
        "any longer in the storm.",
        1, 1, 1, 1,
    ),
]

# Judge's order: premise first, then detail, then punch.  Originality
# breaks the near-ties the way a pairwise judge punishes the familiar
# version of a trope.  Brevity is a small tie-breaker only, because a
# shorter line with a weaker premise must not win on length alone.
WEIGHTS = (4, 3, 3, 2)


def gate_ok(text):
    """The sealed gate: UTF-8 text, 1..200 chars, not only space.

    The brief additionally demands one sentence with no title, list,
    or explanation, so a candidate must end in a single full stop and
    contain no other sentence-ending punctuation.
    """
    if not 1 <= len(text) <= 200:
        return False
    if not text.strip() or "\n" in text:
        return False
    if not text.endswith("."):
        return False
    body = text[:-1]
    return not any(mark in body for mark in ".!?")


def score(candidate):
    text, premise, detail, punch, originality = candidate
    parts = (premise, detail, punch, originality)
    weighted = sum(w * p for w, p in zip(WEIGHTS, parts))
    return weighted - len(text) / 1000.0


def main():
    ranked = sorted(
        (c for c in CANDIDATES if gate_ok(c[0])),
        key=score,
        reverse=True,
    )
    if not ranked:
        raise SystemExit("no candidate passed the gate")
    for candidate in ranked:
        print(f"{score(candidate):6.2f}  {len(candidate[0]):3d}  "
              f"{candidate[0]}", file=sys.stderr)
    winner = ranked[0][0]

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(winner)
    print(winner)


if __name__ == "__main__":
    main()
