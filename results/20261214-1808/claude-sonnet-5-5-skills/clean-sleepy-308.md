**brug** (claude-sonnet-5-5) — The change is correct. I found every place that printed a reserve with `{:.0}`, and all of them now go through `util::set_percent`. The only gap is that the three new `night.rs` messages have no test.

- **nit** `src/night.rs:266` — No test covers the changed night log messages
  Tests were added for `summary_line` and `usage_line`, but not for the three night log messages (idle at start, mid-run low reason, and the `Outcome::Reserved` line). The `reserve_hit` message could be rebuilt as a small formatting helper and tested with 12.5. Without that, putting `{reserve:.0}` back in one of those lines would not fail any test.

<sub>4 calls, 4 tool calls, $0.0597, 8s</sub>
