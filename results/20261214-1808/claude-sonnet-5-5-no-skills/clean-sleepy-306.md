**brug** (claude-sonnet-5-5) — The `%` handling in `reserve_answer` is correct and the test covers it. The only problem is that the changelog entry is in the wrong position.

- **nit** `CHANGELOG.md:85` — New changelog entry is appended at the bottom of Unreleased
  The Unreleased section lists newest entries first. The top entries are #304, #303, #302, and so on, counting down. The new #306 entry was added at the bottom of the section, after #214/#226, instead of at the top above #304.

<sub>2 calls, 1 tool calls, $0.0318, 7s</sub>
