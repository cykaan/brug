**brug** (claude-sonnet-5-5) — The change swaps `{:.0}` for a new `util::set_percent` helper at every place a reserve is shown: the schedule summary, `usage_line` (used by `status` and the night's agent line), and the four night log messages. I found no bug. `util` is imported in `night.rs` and `schedule.rs`, and `usage.rs` calls `crate::util::set_percent`. No other place formats a reserve rounded.

No problems found.

<sub>4 calls, 4 tool calls, $0.0672, 7s</sub>
