**brug** (claude-haiku-5-5) — The change adds a clap value parser so `--reserve 20%` is accepted and parsed as `20`, with the existing 0–100 range check still applied afterwards. I found no functional bugs. Only a small help-text nit.

- **nit** `src/main.rs:66` — --reserve help text does not mention the % form
  The new `percent` parser accepts `20%` as well as `20`, but the `--reserve` help still reads `Keep this % of budget ... (0-100)` with `value_name = "PERCENT"`. Users reading `--help` won't learn that the sign is optional or accepted. Consider noting it, e.g. `(0-100, like 20 or 20%)`. Not required for correctness.

<sub>4 calls, 4 tool calls, $0.0035, 9s</sub>
