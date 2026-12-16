<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-0.gif" alt="Brug bonks 0 villager(s)" width="720">

**brug** — The change makes secret.postman-api-key accept an escaped \n, \r or \t before the key, matching the other provider rules, and adds a unit case, a fixture line and a changelog entry. I found no problems: the regex follows the same pattern as the neighbouring rules, the {{fake:postman}} placeholder exists in tests/common/mod.rs, and the new EXPECTED line (config.py:177) matches the new fixture line.

No problems found.

<details><summary>Brug's club</summary>

```text
brug: nothing to bonk today
  (ò_ó)/#
```
</details>

<sub>brug · claude-haiku-5-5 · 2 calls, 2 tool calls, $0.0016, 7s</sub>
