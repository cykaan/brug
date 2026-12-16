<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-0.gif" alt="Brug bonks 0 villager(s)" width="720">

**brug** — The change shows a reserve with set_percent in every place that printed it with {:.0}: the night log, the mid-run stop, the reserved-outcome message, the summary line, and usage_line (used by status). I found no call site still rounding a reserve, and the util import is present in each changed file. set_percent keeps 20 as 20 and 12.5 as 12.5, and the new tests cover both. I found no bugs.

No problems found.

<details><summary>Brug's club</summary>

```text
brug: nothing to bonk today
  (ò_ó)/#
```
</details>

<sub>brug · claude-haiku-5-5 · 4 calls, 4 tool calls, $0.0042, 9s</sub>
