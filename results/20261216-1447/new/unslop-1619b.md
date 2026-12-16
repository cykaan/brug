<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-1.gif" alt="Brug bonks 1 villager(s)" width="720">

**brug** — The change makes accent-word read class names in any case, which fixes the CLASS/ClAsS cases. But the added /i flag also lets the class check match a data-* attribute whose name is mixed case, which is a new false positive.

- **bug** `skills/unslop-anything/scripts/detect.js:8597` — Case-insensitive class match also matches data-Class= (new false positive)
  The `classes` regex gained the `i` flag, but it still has no left boundary and it is not limited to the tag's own attributes. So `Class=` inside `data-Class=` matches. lowerHtmlNames does not lower `data-Class` because the name contains lowercase letters, so the name reaches the regex as written. Before this change, `data-Class="..."` did not match, because the regex was case-sensitive. Now it does, and the color class in that data attribute is taken as the span's class. The same problem already exists for lowercase `data-class=`, and this change extends it to mixed case. Example: `<h1>Ship invoices <span data-Class="text-indigo-600">faster</span></h1>` in index.html. Now the rule reports line 1. It should be quiet, because data-Class is not the class attribute. The fix is to check the attribute with `ownTagAttributeScanner(attrs, ...)`, as the moduleClass line does two lines below, or to add a left boundary such as `(?<![\w-])` before `(?:class|className)`. A test with `data-Class` or `data-class` on a span, expecting no finding, would catch this. The new test only covers the real `ClAsS` attribute.

<details><summary>Brug's club</summary>

```text
brug: 1 problem, 1 bonk, +1 gold
  (^‿^)(●)     _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 4 calls, 5 tool calls, $0.0116, 53s</sub>
