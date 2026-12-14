**brug** (claude-opus-5-5) — I found no problems. The new `util::set_percent` prints a whole number without a decimal point and any other value as Rust prints the `f64`. That is the same text `config` already shows with `{r}`. NaN and values outside 0–100 are refused earlier, in `check_reserves` and in the `--reserve` check in `main.rs`. Every place the reserve used to be rounded now calls the helper. `util` is already imported in `schedule.rs` and `night.rs`, and `usage.rs` uses the full `crate::util::` path. The added `12.5` checks in the schedule and usage tests would fail on the old code.

No problems found.

<sub>6 calls, 8 tool calls, $0.1978, 19s</sub>
