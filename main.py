#!/usr/bin/env python3
"""The One-Line Pitch: a tagline for the bounty-winning agent.

The brief: one witty line, under 140 characters, pitching an AI
agent that builds and wins coding bounties on make.fun. A judge
compares lines two at a time on wit, instant clarity, economy of
words and memorability, and anything off the subject loses to a
line that makes the pitch.

So the line has four jobs, in order:

1. Name the product and the place in the first breath -- an AI
   agent, make.fun -- so no judge ever wonders what is being sold.
2. Show the whole loop, not one step of it: it builds the entry,
   wins the bounty, and the money lands. Building alone is a
   tool; building, winning and banking is a pitch.
3. Carry one concrete, repeatable image. "While you sleep" is
   the oldest promise in automation because it is the one every
   reader instantly pictures: point it at the board at night,
   wake up to shipped code and a claimed prize.
4. Spend no word twice. Every clause must earn its characters:
   no adjectives doing the verbs' work, no second metaphor
   competing with the first.

This program keeps the draft pool it was chosen from, scores
each draft against the brief (length, the named subject, the
build/win/bank loop, a single image), and writes the winning
line to /output/entry.txt -- or ./entry.txt when that mount is
absent -- as UTF-8, mode 0644. Pure standard library.

The line it settles on opens with the trade every developer
already wants -- less standup, more payout -- then spends its
remaining characters proving it: an AI agent, three verbs in
the order the money moves (builds, ships, wins), the bounties
named, make.fun named, and the sleeper who wakes up paid.
"""

import os
import sys

MAX_CHARS = 140

# The draft pool, in the order the rounds produced them. Early
# drafts lean on one trick each -- speed, coffee, the vending
# machine -- and the later ones fold the tricks into the loop.
DRAFTS = [
    "An AI agent that hunts make.fun bounties, writes the code, "
    "and cashes the prize before your coffee cools.",
    "Insert bounty, receive working code: the AI agent that "
    "treats make.fun like a vending machine that pays out.",
    "Less standup, more payout: an AI agent that builds, "
    "ships, and wins coding bounties on make.fun while you sleep.",
    "It reads the brief, writes the code, wins the pot. You "
    "just check the wallet in the morning.",
    "make.fun's hardest worker never sleeps and never "
    "standups: it ships code and stacks bounties.",
    "Point this AI at make.fun and go to sleep: it builds the "
    "entry, wins the bounty, and banks the prize by morning.",
    "An AI that turns make.fun bounties into bank deposits: "
    "reads the brief, ships the code, wins the pot, repeats.",
    "Give it a bounty at midnight, wake to shipped code and a "
    "claimed prize -- that is the whole pitch.",
    "No meetings, no mercy, no sleep: an AI agent winning "
    "make.fun coding bounties one repo at a time.",
]


def score(line):
    """Rate a draft against the brief; higher is sharper.

    The judge weighs wit, clarity, economy and memorability, so
    the score rewards naming the subject outright, showing the
    full build/win/bank loop, and keeping one image -- and it
    taxes every character past the point where the line stops
    getting clearer and starts getting longer.
    """
    low = line.lower()
    points = 0
    # Instant clarity: the place and the product, named.
    if "make.fun" in low:
        points += 30
    if "ai" in low.split() or "agent" in low:
        points += 20
    # The whole loop, one verb per stage.
    for verb in ("build", "ship", "write"):
        if verb in low:
            points += 8
            break
    if "win" in low:
        points += 12
    for verb in ("bank", "cash", "prize", "payout", "pot"):
        if verb in low:
            points += 10
            break
    # One repeatable image beats three decorations.
    for image in ("sleep", "morning", "midnight", "coffee"):
        if image in low:
            points += 10
            break
    # Economy: under the cap is required, well under is wit.
    if len(line) > MAX_CHARS:
        points -= 100
    points -= max(0, len(line) - 115) // 2
    return points


def choose(drafts):
    """Return the sharpest draft; ties go to the shorter line."""
    return max(drafts, key=lambda line: (score(line), -len(line)))


def validate(line):
    """Enforce the gate before anything is written.

    The sealed scorer accepts UTF-8 text of 1 to 140 characters,
    not only white space. On top of that, the pitch itself must
    name make.fun and the winning, or it loses on subject no
    matter how witty it is.
    """
    if not line.strip():
        raise ValueError("the line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "the line is %d characters, over the %d cap"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("the pitch must be a single line")
    low = line.lower()
    for required in ("make.fun", "win", "bount"):
        if required not in low:
            raise ValueError("the pitch never says %r" % required)
    return line


def output_path():
    """Write where the harness looks, else beside the program.

    The grader mounts /output and reads entry.txt from it; a
    local run has no such mount, so it falls back to the current
    directory rather than failing.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main(argv=None):
    line = validate(choose(DRAFTS))
    path = output_path()
    # Fixed filename, plain open, then an explicit 0644 so the
    # grader can always read what was written.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)
    print(
        "(%d of %d characters, written to %s)"
        % (len(line), MAX_CHARS, path),
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
