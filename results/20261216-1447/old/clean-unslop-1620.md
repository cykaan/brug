<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-0.gif" alt="Brug bonks 0 villager(s)" width="720">

**brug** — The change routes decorative-numbering through lowerHtmlNames so that all-caps HTML tags such as <SPAN> and </SPAN> are read in lower case. One gap remains: headingAfter still matches the mixed-case names CardTitle, Heading and Title, so an all-caps heading element in an HTML file is no longer seen as a heading.</summary>
<parameter name="findings">[{"file":"skills/unslop-anything/scripts/detect.js","line":9298,"severity":"missed_case","title":"All-caps Heading/Title/CardTitle tags in HTML files are not recognised as headings","body":"headingAfter is `/<(?:h[2-6]|CardTitle|Heading|Title|dt)\\b/`, which is case-sensitive. The change lowers all-caps tag names in .html/.twig/etc. files before the rule runs (lowerHtmlNames only leaves a name alone if it contains a lowercase letter). So `<HEADING>` becomes `<heading>` and `<CARDTITLE>` becomes `<cardtitle>`, and neither matches the pattern. The lowercase names h2-h6 and dt work, but the mixed-case alternatives never match once lowered. The rule's own label check (01, 02, 03 over headings) therefore stays quiet for these headings, even though the PR title says tag names are read in any case. The new test only uses <H3>, so it does not catch this. Fix: match the heading names case-insensitively (for example, lowercase the alternatives `heading|title|cardtitle` and test with the `i` flag on that regex only) and add a test case with an all-caps non-h tag.","example":"Input in index.html: `<div><span>01</span><HEADING>Plan</HEADING></div><div><span>02</span><HEADING>Build</HEADING></div>`. lowerHtmlNames gives `<heading>Plan</heading>`; headingAfter finds no match for `Heading`, so no hit is reported. The same markup with `<h3>` is reported."}]

No problems found.

<details><summary>Brug's club</summary>

```text
brug: nothing to bonk today
  (ò_ó)/#
```
</details>

<sub>brug · claude-haiku-5-5 · 3 calls, 3 tool calls, $0.0032, 22s</sub>
