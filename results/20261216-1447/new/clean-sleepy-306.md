<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-0.gif" alt="Brug bonks 0 villager(s)" width="720">

**brug** — The change makes the `init` reserve prompt accept a trailing `%`, like `20%`, by parsing the value through a new `reserve_answer` helper. I traced the parsing for `20`, `20%`, ` 12.5 % `, `0%`, `%`, `150%`, `lots` and `-5%`, and each gives the intended result or error. The existing `with_context` and `bail` calls already compile in this file, and the new unit test's expected error strings match what anyhow's `to_string` returns. I found no bugs.

No problems found.

<details><summary>Brug's club</summary>

```text
brug: nothing to bonk today
  (ò_ó)/#
```
</details>

<sub>brug · claude-haiku-5-5 · 1 calls, 0 tool calls, $0.0015, 5s</sub>
