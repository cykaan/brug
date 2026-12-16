<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-1.gif" alt="Brug bonks 1 villager(s)" width="720">

**brug** — The home-folder fix works for absolute paths: `tilde` returns `~` and `shell_path` returns it unquoted, and `expand` reads it back. One edge case from the new `shell_path` early return looks wrong for a relative path literally named `~`. Reachability is low because callers mostly pass absolute paths.

- **missed_case** `src/util.rs:36` — A relative folder named `~` is now left unquoted and expands to the home folder
  `tilde` only shortens paths that start with the home folder, so a relative path whose text is `~` is returned as `~` unchanged. The new early return in `shell_path` (`if short == "~" { return short; }`) then leaves it unquoted. A shell expands an unquoted `~` to the home folder, so a command built for `./~` (or `Path::new("~")`) would act on the home folder. Before this change the same input gave `'~'`, which is correct. The check should use the real path, not the string: only quote-free `~` when `path` equals the home folder. Otherwise fall through to quoting. Callers (`report.rs` `shell_path(repo)` and `shell_path(&t.dir)`) are mostly fed absolute paths from `canonicalize` or `current_dir().join`, so this is unlikely in practice. The new test also does not cover it.
  Example: shell_path(Path::new("~")) returns `~` now, and `git -C ~ worktree remove ...` in the morning report runs against $HOME. Before the change it returned `'~'`.

<details><summary>Brug's club</summary>

```text
brug: 1 problem, 1 bonk, +1 gold
  (^‿^)(●)     _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 3 calls, 3 tool calls, $0.0029, 13s</sub>
