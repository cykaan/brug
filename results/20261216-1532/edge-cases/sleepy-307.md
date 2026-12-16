<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-1.gif" alt="Brug bonks 1 villager(s)" width="720">

**brug** — The new `percent` parser looks right: `20` and `20%` both parse, and the existing range check in main.rs still rejects out-of-range values. The new test is likely to fail in CI, though, because it needs an agent on PATH that CI does not have.

- **test** `tests/errors.rs:113` — reserve_takes_a_percent_sign fails in CI when no coding agent is installed
  The test runs `run --dry-run --for 1m --reserve 20%` and asserts `out.status.success()`. In src/night.rs (around lines 213-233), `run` builds the list of agents found on PATH and bails with `no coding agent found on PATH (looked for claude, codex, …)` when that list is empty. Nothing in the test puts a stand-in agent on PATH, and .github/workflows/ci.yml runs `cargo test --locked` on a matrix of OSes with no agent installed. So the command exits 1 and the `assert!(out.status.success())` fails in CI, even though the percent parsing works. The `"reserve 20%"` check is also only reached because the start line is printed before the bail. Fix: have the test set PATH to a temp folder that holds a fake agent executable (for example a script named `claude` or `codex`) and point the test's HOME/SLEEPYTOKEN_HOME at temp dirs, the way other tests in the suite do. Alternatively, assert on the parse behaviour through `--reserve` with a command that stops before the agent check, such as an invalid `--until`, and check only the stderr text for the `20%` case.

<details><summary>Brug's club</summary>

```text
brug: 1 problem, 1 bonk, +1 gold
  (^‿^)(●)     _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 6 calls, 7 tool calls, $0.0060, 15s</sub>
