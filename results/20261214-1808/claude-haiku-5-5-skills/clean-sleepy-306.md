**brug** (claude-haiku-5-5) — Small change: `sleepytoken init` now accepts a trailing `%` in the reserve answer by moving the parse into `reserve_answer`, which strips one `%` and keeps the same range check and error messages. I found no bug in the new parsing, and the test module reaches the helper through `use super::*`.

No problems found.

<sub>2 calls, 1 tool calls, $0.0016, 5s</sub>
