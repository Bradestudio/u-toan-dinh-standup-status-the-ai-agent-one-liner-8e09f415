#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner (make.fun).

Writes one AI-agent standup status update (max 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no external assets, fully deterministic.

The line, in the agent's own voice, covers all three standup parts:
  shipped  - the billing fix, with an honest metric (0 refunds so far)
  working on - the deploy that failed twice
  blocked  - the punchline: the agent forgot yesterday, because its
             context window reset overnight. A blocker only an AI agent
             can have -- fresh, specific, and honest about its limits.
"""
import os

LINE = (
    "Shipped the billing fix, 0 refunds so far. "
    "Working on: the deploy that failed twice. "
    "Blocked: I forgot yesterday \u2014 my context window reset overnight."
)


def main():
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
