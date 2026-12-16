<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-0.gif" alt="Brug bonks 0 villager(s)" width="720">

**brug** — The Doppler rule now accepts an optional escaped \n, \r or \t before the token, the same way the other provider rules do, and captures only the token as group 1. I found no problems: the new regex matches the intended escaped input, the snippet keeps the escape out of the masked value, and the unit test loop and fixture line cover the new case.

No problems found.

<details><summary>Brug's club</summary>

```text
brug: nothing to bonk today
  (ò_ó)/#
```
</details>

<sub>brug · claude-haiku-5-5 · 3 calls, 4 tool calls, $0.0027, 11s</sub>
