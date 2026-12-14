**brug** (claude-opus-5-5) — I found no problems. `tilde` now returns `~` for the home folder itself, and `shell_path` returns that `~` without quotes, so the shell still expands it. I checked every caller in report, init, night and the sources. None of them expects `tilde` to start with `~/` or adds to its output, so the change only affects how the home folder itself is shown. The new tests cover `tilde`, `shell_path` and passing the result back through `expand`.

No problems found.

<sub>3 calls, 2 tool calls, $0.0709, 10s</sub>
