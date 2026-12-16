<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-1.gif" alt="Brug bonks 1 villager(s)" width="720">

**brug** — The home-folder change is right for the real home path and its round trip with expand. One regression: a relative path named `~` now gets printed unquoted by shell_path, and a shell would expand it to the home folder.

- **bug** `src/util.rs:36` — shell_path returns a bare `~` for a relative folder named `~`, which the shell then expands to home
  `shell_path` now returns early when `tilde(path) == "~"`. But `tilde` also returns `"~"` for any path that does not start with the home folder, including a relative path whose name is `~`, because `path.display()` prints it unchanged. Example: `shell_path(Path::new("~"))`. Before this PR, `tilde` gave `~`, the rest `~` was not plain, so the result was `'~'`, which a shell does not expand. Now the early return gives a bare `~`, which a shell pastes as the home folder. The Keep/Discard commands in report.rs (lines 280-281) would then act on the wrong folder. The same ambiguity already existed for `~/x` in `tilde`, but the new early return is what turns the literal `~` into a live expansion. Fix: check whether the path is actually the home folder (for example `path == home()` or `path.strip_prefix(&home)` succeeds with an empty rest) rather than testing the string, and only return a bare `~` in that case. Add an assertion such as `assert_eq!(shell_path(Path::new("~")), "'~'")` to the test.

<details><summary>Brug's club</summary>

```text
brug: 1 problem, 1 bonk, +1 gold
  (^‿^)(●)     _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 2 calls, 1 tool calls, $0.0020, 8s</sub>
