<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-2.gif" alt="Brug bonks 2 villager(s)" width="720">

**brug** — The change routes accent-word through lowerHtmlNames for HTML-like files and makes the class-attribute regex case-insensitive. The HTML path and the new tests look right. The case-insensitive flag, though, also applies to JSX/TSX files, where it changes results and no test covers it.

- **bug** `skills/unslop-anything/scripts/detect.js:8597` — Case-insensitive class regex also changes JSX/TSX results
  The class regex gained the `i` flag: `/(?:class|className)\s*=\s*(?:"([^"]*)"|'([^']*)'|\{)/i`. lowerHtmlNames only runs for .html, .htm, .twig, .njk, .liquid, .hbs, .handlebars and .ejs files, so for every other file the flag is the only change. In JSX, React does not treat `CLASS=` or `ClassName=` as a class, and it does not apply them to the DOM. The rule now counts them anyway, so a colored phrase inside a heading can be reported when the author wrote a non-class attribute. The flag also lets `data-CLASS=` match, the same false positive the lowercase form already had.
  Example: A.tsx contains: `<h1>Ship invoices <span CLASS="text-indigo-600">faster</span></h1>`. Before the change: no finding, because `CLASS` did not match. After: accent-word reports line 1, though React ignores `CLASS` and nothing is colored. Fix: keep the regex case-sensitive and rely on lowerHtmlNames for HTML files, or make the `i` flag apply only where the file is HTML. Add a test that a .tsx file with `CLASS=` stays quiet.
- **test** `test/detect.test.js:13872` — Mixed-case class test passes through lowercasing, not the new flag
  The test `<span ClAsS=...>` uses index.html, so lowerHtmlNames lowers the name before the regex runs. The `i` flag is not what makes this pass, so the test does not cover the flag change. No test checks the flag outside HTML, which is why the JSX false positive above is not caught. Add a .tsx case with `CLASS=` expecting [] (or whatever the intended result is).

<details><summary>Brug's club</summary>

```text
brug: 2 problems, 2 bonks, +2 gold
  (^‿^)(●)     _(x_x)_  _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 1 calls, 0 tool calls, $0.0043, 31s</sub>
