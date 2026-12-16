<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-2.gif" alt="Brug bonks 2 villager(s)" width="720">

**brug** — The `--reserve` percent parser is small and correct for `20`, `20%`, `20 %` and `lots`. The new test is likely to fail in CI, because its success assertion depends on a coding agent being on PATH, which the CI runner does not have.

- **bug** `tests/errors.rs:117` — New test fails on a machine or CI runner with no coding agent on PATH
  `reserve_takes_a_percent_sign` runs `run --dry-run --for 1m --reserve 20%` and asserts exit success. In `src/night.rs` `run()`, the start message is emitted, then `runnable` is built from agents with a path on PATH. If it is empty, the code bails with `no coding agent found on PATH (looked for claude, codex, ...)` and exits 1, even in dry-run. The test sets only SLEEPYTOKEN_HOME, HOME and NO_COLOR; it does not set PATH. The workflow `.github/workflows/ci.yml` runs `cargo test --locked` on a stock runner that has no claude or codex, so the first assertion fails in CI. Other tests in the repo (tests/agents_flag.rs) control PATH for this reason. Fix: put a stand-in executable named `claude` (or whichever agent the test needs) in a temp dir and set PATH to it, or drop the success assertion and only check that stderr does not contain `is not a percent`, and that the summary line in stdout has `reserve 20%` once the agent check is satisfied.
- **missed_case** `tests/errors.rs:124` — The `reserve 20%` check depends on the dry-run summary being on stdout
  The test asserts `stdout.contains("reserve 20%")`. That text comes from `Schedule::summary_line` and is written through `log.emit` in `night::run`. The test does not check which stream `log.emit` writes to. This may be right, but it is not verified here. If the start line goes to stderr, the assertion fails. Check where `Log::emit` prints in dry-run mode before relying on stdout.

<details><summary>Brug's club</summary>

```text
brug: 2 problems, 2 bonks, +2 gold
  (^‿^)(●)     _(x_x)_  _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 8 calls, 10 tool calls, $0.0091, 19s</sub>
