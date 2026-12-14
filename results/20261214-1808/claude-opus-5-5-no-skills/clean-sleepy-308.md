**brug** (claude-opus-5-5) — The change does what it says. Every place that showed a reserve with `{:.0}` now goes through `set_percent`, `schedule.rs` already imports `util`, and the new tests cover 12.5. The fix leaves one small display problem, and the helper could be simpler.

- **nit** `src/night.rs:265` — Rounded 'left' can now read higher than the reserve it hit
  `reserve_hit` fires when `left <= reserve`. These messages still round `left` with `{left:.0}` but now print the reserve unrounded. So when the reserve has a fraction, the message can say the agent stopped while it seems to still be above its reserve. Before this PR both numbers were rounded, so they matched. The same pattern appears at lines 610 and 796. A fix is to show `left` with the same precision as the reserve (for example `util::set_percent((left*10.0).round()/10.0)`), or to show one decimal place whenever the reserve has a fraction.
  Example: reserve_percent = 12.9 and the agent reports 12.8% left → `at 13% left (reserve 12.9%), keeping the rest for morning`
- **nit** `src/util.rs:49` — set_percent's integer branch is redundant
  Rust's `Display` for `f64` already prints `20.0` as `20` and `12.5` as `12.5`, so `format!("{p}")` alone gives the same output for every value. `config` (init.rs:436) already relies on this with `reserve {r}%`. The `fract()` branch can be dropped, or the helper kept as a single `format!("{p}")`.

<sub>6 calls, 6 tool calls, $0.2241, 21s</sub>
