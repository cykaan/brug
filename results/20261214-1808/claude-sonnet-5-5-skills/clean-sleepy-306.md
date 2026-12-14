**brug** (claude-sonnet-5-5) — The fix in `src/init.rs` is correct. `reserve_answer` accepts `20`, `20%`, `20 %` and `12.5%`, and rejects `150%`, `lots` and a bare `%` with the same messages as before. I found one nit: the changelog entry is in the wrong place.

- **nit** `CHANGELOG.md:50` — New changelog entry is at the bottom of Unreleased, but the list is newest first
  The Unreleased section is ordered newest first: it starts at #304, and the PR numbers fall as you go down. The new #306 entry is at the end of that section, after #214/#226, instead of at the top above #304. The entry reads fine. It is just out of order and easy to miss at the bottom of a long list.

<sub>2 calls, 1 tool calls, $0.0306, 8s</sub>
