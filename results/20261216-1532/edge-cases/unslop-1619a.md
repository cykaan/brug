<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-1.gif" alt="Brug bonks 1 villager(s)" width="720">

**brug** — The change routes accent-word through lowerHtmlNames so uppercase HTML tag and attribute names are read. The uppercase cases in the new test work. Mixed-case names such as `Class` are still missed, because the helper deliberately leaves any name with a lowercase letter alone.

- **missed_case** `skills/unslop-anything/scripts/detect.js:8594` — Mixed-case attribute names such as Class= are still missed in HTML files
  lowerHtmlNames (line 3120) only lowers names written entirely in capitals; a name with any lowercase letter is kept as written, so `Class` stays `Class`. The accent-word span check at line 8594 then matches `(?:class|className)` with no `i` flag, so it does not see `Class=`. The result: in an .html file, `<h1>Ship invoices <Span Class="text-indigo-600">faster</Span></h1>` is not reported. The same heading with `<SPAN CLASS=...>` or `<span class=...>` is reported. HTML attribute names are case-insensitive, so the title's claim of 'any case' is not met for this input. Fix: either lower HTML attribute names in .html files regardless of their case (Angular's camelCase names are a separate concern), or make the class regex on line 8594 case-insensitive for the attribute name only. Add a test with `<Span Class=...>` in index.html to cover it.

<details><summary>Brug's club</summary>

```text
brug: 1 problem, 1 bonk, +1 gold
  (^‿^)(●)     _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 5 calls, 5 tool calls, $0.0050, 24s</sub>
