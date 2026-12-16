<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-0.gif" alt="Brug bonks 0 villager(s)" width="720">

**brug** — The change moves the init reserve parsing into `reserve_answer`, which strips one trailing `%` before parsing. I traced `20`, `20%`, ` 12.5 % `, `0%`, `150%`, `lots`, and `%`, and the results and error messages match the new test and the old behaviour. `bail` and `Context` are already imported, and the function has no name clash. I found no bugs.

No problems found.

<details><summary>Brug's club</summary>

```text
brug: nothing to bonk today
  (ò_ó)/#
```
</details>

<sub>brug · claude-haiku-5-5 · 2 calls, 1 tool calls, $0.0019, 6s</sub>
