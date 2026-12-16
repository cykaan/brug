<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-1.gif" alt="Brug bonks 1 villager(s)" width="720">

**brug** — The `%` suffix is now accepted for `--reserve` through a clap value parser, and the range check still runs. One new test would fail in CI: it runs a dry run without putting a controlled PATH in place, so it depends on which coding agents are installed on the runner.

- **bug** `tests/errors.rs:108` — New test fails in CI when no coding agent is on PATH
  `reserve_takes_a_percent_sign` runs `run --dry-run --for 1m --reserve 20%` with only SLEEPYTOKEN_HOME, HOME and NO_COLOR set. `night::run` builds its agent list from PATH before it checks for dry run (src/night.rs:213-233), and bails with `no coding agent found on PATH (looked for claude, codex, ...)` when none is found. The CI matrix in .github/workflows/ci.yml runs `cargo test --locked` on several OSes and installs no coding agent. So `out.status.success()` is false there, and the test fails on every runner. Other tests in this repo avoid this by setting PATH: tests/agents_flag.rs:80 uses `.env("PATH", root.path())` and tests/obsidian.rs:13 uses `.env("PATH", home.join("no-programs"))`. Fix: add `.env("PATH", tmp.path().join("no-programs"))` to the closure, or pass a fake agent on PATH and `--agents` as tests/night.rs does. Note that the `20%` success path only reaches the `reserve 20%` text if an agent is found, so the fake agent is needed for the assertion on stdout too.

<details><summary>Brug's club</summary>

```text
brug: 1 problem, 1 bonk, +1 gold
  (^‿^)(●)     _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 6 calls, 8 tool calls, $0.0075, 15s</sub>
