**brug** (claude-opus-5-5) — The parsing change is correct. `reserve_answer` removes one trailing `%` and any spaces around it. It keeps the old error text and the old 0–100 range check, and `collect_answers` uses it just as the inline code did before. The only issue is where the changelog entry was put.

- **nit** `CHANGELOG.md:85` — Changelog entry is at the bottom of Unreleased instead of the top
  The Unreleased section lists the newest changes first: it starts with #304, #303, #302 and goes down to #226 at the end. The new #306 entry was added after #226, at the very bottom, so it sits among the oldest unreleased changes. It belongs above the #304 line at the top of the section.
  Example: The `## Unreleased` list reads #304, #303, … #226, #306. The expected order is #306, #304, #303, …

<sub>2 calls, 2 tool calls, $0.0843, 10s</sub>
