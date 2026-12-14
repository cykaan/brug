**brug** (claude-haiku-5-5) — The change makes `tilde` return `~` for the home folder itself, and `shell_path` returns that unquoted, so the morning report no longer prints `~/''`. I checked the callers of `tilde` and `shell_path` (init, agents, report, notes, repos, sessions, tasks, usage) and found no code that depends on the old `~/` output for the home folder. `expand("~")` maps back to home, so the round trip in the new test holds.</summary>
<parameter name="findings">[]

No problems found.

<sub>3 calls, 3 tool calls, $0.0024, 8s</sub>
