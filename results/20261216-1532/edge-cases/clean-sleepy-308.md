<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-0.gif" alt="Brug bonks 0 villager(s)" width="720">

**brug** — The change prints a reserve percent as the user set it (12.5 stays 12.5, 20 stays 20) through a new util::set_percent helper, at the four night.rs sites, the schedule summary and the usage line. I found no bugs. Imports are in place in night.rs, schedule.rs and usage.rs, and the range checks in config.rs and main.rs reject NaN, so the helper never sees a value it would print oddly. No remaining reserve format string still rounds with :.0.

No problems found.

<details><summary>Brug's club</summary>

```text
brug: nothing to bonk today
  (ò_ó)/#
```
</details>

<sub>brug · claude-haiku-5-5 · 8 calls, 10 tool calls, $0.0069, 14s</sub>
