**brug** (claude-sonnet-5-5) — The change is correct and small. `tilde` now returns `~` for the home folder itself, and `shell_path` returns it unquoted. I checked the callers in `report.rs`, `init.rs` and the sources, and found nothing that depends on the old `~/` form.

No problems found.

<sub>3 calls, 3 tool calls, $0.0447, 7s</sub>
