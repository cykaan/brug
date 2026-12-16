<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-1.gif" alt="Brug bonks 1 villager(s)" width="720">

**brug** — The PR runs decorative-numbering on a copy of the source with all-caps HTML names lowered, and adds a test for uppercase steps. The test does fail on the old code. One gap: the heading check still matches component names case-sensitively, so an all-caps name that is lowered no longer matches it.

- **missed_case** `skills/unslop-anything/scripts/detect.js:9298` — headingAfter still matches component names case-sensitively, so all-caps names are missed
  headingAfter is /<(?:h[2-6]|CardTitle|Heading|Title|dt)\b/ with no i flag. lowerHtmlNames (line 3120) turns an all-caps name such as HEADING or CARDTITLE into heading or cardtitle, and then the regex no longer matches it. So the title's claim that tag names are read in any case is not true for these alternatives. The fix is to make the heading check case-insensitive (add the i flag), or to lower-case the names it lists. Limited impact: h2–h6 and dt, the common cases, work, and these names are rare in html-ish files, so this is a minor gap.
  Example: index.html: <div><span>01</span><HEADING>Plan</HEADING></div><div><span>02</span><HEADING>Build</HEADING></div><div><span>03</span><HEADING>Ship</HEADING></div>. After lowering, the headings read <heading>, headingAfter finds no match, and no hit is reported. The same markup with <Heading> is reported.

<details><summary>Brug's club</summary>

```text
brug: 1 problem, 1 bonk, +1 gold
  (^‿^)(●)     _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 3 calls, 3 tool calls, $0.0027, 18s</sub>
