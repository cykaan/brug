<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-2.gif" alt="Brug bonks 2 villager(s)" width="720">

**brug** — The change lowers HTML tag and attribute names before the static-badge rule runs, so <SPAN CLASS="badge"> is now found. But the rule's component-name check is still case-sensitive, so all-caps component names are still missed. The new test also compares two results without checking that either one reports anything.

- **missed_case** `skills/unslop-anything/scripts/detect.js:9274` — All-caps badge tag names are still missed in HTML
  The rule now runs on lowerHtmlNames output, so `<BADGE>` becomes `<badge>`. The name check `badgeName` is case-sensitive and needs `Badge`, `Chip`, `Pill` or `Tag` with a capital letter. So `badgeName.test("badge")` is false. The same applies to `<CHIP>`, `<PILL>` and `<TAG>`. A mixed-case `<Badge>New</Badge>` in an .html file is still reported, so the two spellings of one HTML name now give different results. That goes against the PR's goal of reading names in any case. Example: `<BADGE>New</BADGE>` in index.html gives no finding, while `<Badge>New</Badge>` gives one. Fix: test `badgeName` against the lowercased name, or match the names case-insensitively for the HTML case.
- **test** `test/detect.test.js:13870` — Custom-element case test compares two results and never checks for a finding
  The assertion `assert.deepStrictEqual(lines('<ION-BADGE>Beta</ION-BADGE>\n', "page.htm"), lines("<ion-badge>Beta</ion-badge>\n", "page.htm"))` only checks that both spellings give the same answer. If both return [] (for example, because the rule is broken for this input), the test still passes. Add an expected value, `[1]`, as the other assertions in this test do, so the test fails on the old code.

<details><summary>Brug's club</summary>

```text
brug: 2 problems, 2 bonks, +2 gold
  (^‿^)(●)     _(x_x)_  _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 4 calls, 4 tool calls, $0.0038, 20s</sub>
