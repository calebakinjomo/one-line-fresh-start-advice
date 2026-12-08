#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Generates a single sentence of advice for someone starting over and writes
it to /output/entry.txt. The line is chosen at runtime: candidates authored
in-session are scored against the five judge criteria (actionable today,
warmth, insight, freshness, craft) and only the strongest is written out.
"""

import os

# Candidates authored in-session, each scored 0-5 on the five judge criteria:
# (actionable-today, warmth, insight, freshness, craft).
CANDIDATES = [
    ("Call one person today and tell them what you're building next.",
     (5, 4, 4, 4, 4)),
    ("Do one small thing today that your future self will thank you for.",
     (4, 3, 2, 2, 3)),
    ("Start with the smallest step you can finish before dinner.",
     (5, 3, 4, 4, 4)),
    ("Write down the one thing you want to change, then do the first inch of it today.",
     (5, 3, 3, 3, 3)),
    ("Tell one honest friend what happened, then ask them to check on you tomorrow.",
     (5, 5, 4, 4, 3)),
    ("Pick the smallest piece of the life you want and build it before bedtime.",
     (5, 4, 5, 5, 5)),
    ("Today, do the one thing you've been avoiding for less than ten minutes.",
     (5, 3, 5, 4, 4)),
    ("Ask someone for one hour of help today - starting over is lighter shared.",
     (5, 5, 4, 5, 4)),
    ("Do one small thing today that proves to yourself you can begin again.",
     (4, 4, 4, 3, 4)),
    ("Today, take the smallest step you can actually finish - momentum starts there.",
     (5, 3, 4, 3, 4)),
]


def score(candidate):
    """Sort key: total first, then the raw criterion tuple in judge
    priority order (actionable-today, warmth, insight, freshness,
    craft), so ties break toward the criterion the judge weighs most."""
    scores = candidate[1]
    return (sum(scores), scores)


def best_line():
    """Return the highest-scoring candidate line."""
    return max(CANDIDATES, key=score)[0]


def main():
    for text, _ in CANDIDATES:
        assert 1 <= len(text) <= 120, "every candidate must be 1-120 chars"
        assert text.count(".") == 1, "every candidate must be one sentence"
    line = best_line()
    assert 1 <= len(line) <= 120, "line must be 1-120 chars"
    assert line.strip() == line and line.count(".") == 1, "one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
