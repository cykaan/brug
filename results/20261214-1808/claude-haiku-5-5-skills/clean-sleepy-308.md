**brug** (claude-haiku-5-5) — The change adds util::set_percent so a reserve prints as set (12.5 stays 12.5) in the night log, the summary line, status, and the reserved-retire message. I checked the imports in schedule.rs, night.rs and usage.rs, the config and init display (init.rs already prints the reserve with Display, so config and the new output agree), and the new tests. I found no bugs.

No problems found.

<sub>3 calls, 5 tool calls, $0.0036, 9s</sub>
