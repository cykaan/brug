<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-0.gif" alt="Brug bonks 0 villager(s)" width="720">

**brug** — The change routes static-badge through lowerHtmlNames, so all-caps tag and attribute names such as <SPAN CLASS="badge"> are now read. One case the title promises is still missed: names with mixed case, such as <Span class="badge">New</Span>. The new test also has one assertion that would pass even if both sides returned nothing.</summary>
<parameter name="findings">[{"file":"skills/unslop-anything/scripts/detect.js","line":3120,"severity":"missed_case","title":"Mixed-case HTML tag names are still missed by static-badge","body":"lowerHtmlNames only lowers a name when it has no lowercase letter (`/[a-z]/.test(name) ? name : name.toLowerCase()`). That rule exists so Angular names like ngSrc keep their case. For static-badge it means `<Span class=\"badge\">New</Span>` in an .html file keeps the tag name `Span`. The rule then compares it with the lowercase list `span|div|small|sup|p|mark` and the closing-tag match, and finds no badge. HTML tag names are case-insensitive, so this is the same badge as `<span class=\"badge\">New</span>`, which the rule does report. The PR title says 'in any case', and the test only covers all-caps names. Fix: lower tag names in this rule (for example the element name only, in the `<name` position) and keep the attribute and the Angular exemption as they are, or add a test with `<Span class=\"badge\">New</Span>` that expects [1].","example":"<Span class=\"badge\">New</Span> in index.html: lowerHtmlNames leaves 'Span' as it is, the regex sees no span tag, and the result is [] where <span class=\"badge\">New</span> gives [1].","}"},{"file":"test/detect.test.js","line":13870,"severity":"test","title":"Tag-name assertion compares two results and would pass if both were empty","body":"The line `assert.deepStrictEqual(lines('<ION-BADGE>Beta</ION-BADGE>\\n', \"page.htm\"), lines(\"<ion-badge>Beta</ion-badge>\\n\", \"page.htm\"));` only checks that the two sides agree. If both produce [] (a regression that breaks ion-badge), the test still passes. Add an explicit `[1]` expectation, as the lines above it do."}]

No problems found.

<details><summary>Brug's club</summary>

```text
brug: nothing to bonk today
  (ò_ó)/#
```
</details>

<sub>brug · claude-haiku-5-5 · 4 calls, 5 tool calls, $0.0039, 23s</sub>
