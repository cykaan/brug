**brug** (claude-opus-5-5) — The parser change works: `20%`, `20 %` and `20` all give 20.0, and the 0–100 check still runs afterwards. The new end-to-end test is the problem. It expects a dry run to succeed, which needs a real coding agent on PATH, and the CI runners have none.

- **test** `tests/errors.rs:116` — `reserve_takes_a_percent_sign` needs an installed agent, so it fails in CI
  The test runs `sleepytoken run --dry-run --for 1m --reserve 20%` with no config and no `--agents`, then checks that it exits successfully and that stdout contains `reserve 20%`. A dry run does not stop before the agent lookup. In `night::run` (src/night.rs:213-233), after the summary is printed, it collects agents whose `path` is set and fails with `no coding agent found on PATH (looked for …)` if there are none.

The test keeps the runner's real PATH. `.github/workflows/ci.yml` only installs Rust on ubuntu, macos and windows; it does not install claude, codex or any other agent. So the process exits with code 1 and `assert!(out.status.success(), …)` fails on all three CI jobs. The test only passes on a machine that happens to have an agent installed, like the author's.

The other tests that need a dry run to succeed (`dry_run_starts_no_agent` and `dry_run_leaves_an_existing_dated_folder_untouched` in tests/night.rs) use `setup()`. It writes a config with a stand-in agent, passes `--config` and `--agents sleepy`, and controls PATH. `spaces_and_a_trailing_comma_in_agents_are_not_names` sets `PATH` to a temp dir and expects the missing-agent error.

Smallest fix: build this test on the same stand-in config and agent and pass `--agents`. Another option is to set `PATH` to an empty temp dir and only check that stderr names no parse error, e.g. it contains `no coding agent found on PATH` and not `invalid float literal`. The `lots` case is fine: clap rejects it with exit code 2 before the agent lookup.
  Example: On ubuntu-latest in CI: `sleepytoken run --dry-run --for 1m --reserve 20%` → exit 1, stderr `no coding agent found on PATH (looked for claude, codex, …)` → `assert!(out.status.success())` fails.

<sub>7 calls, 10 tool calls, $0.2597, 21s</sub>
