<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-0.gif" alt="Brug bonks 0 villager(s)" width="720">

**brug** — Makes the `sleepytoken init` reserve prompt accept `20%` as well as `20`, by moving the parsing into a `reserve_answer` helper that strips one trailing `%`. I traced the inputs (`20`, `20%`, ` 12.5 % `, `0%`, `150%`, `lots`, `%`, `%%`, `nan`, `inf`) and the helper behaves as the tests and changelog describe. Imports and the test module's `use super::*` are in place. I found no bugs.

No problems found.

<details><summary>Brug's club</summary>

```text
brug: nothing to bonk today
  (ò_ó)/#
```
</details>

<sub>brug · claude-haiku-5-5 · 3 calls, 2 tool calls, $0.0022, 7s</sub>
