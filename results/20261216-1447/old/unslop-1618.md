<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-2.gif" alt="Brug bonks 2 villager(s)" width="720">

**brug** — The change lowers all-caps HTML tag and attribute names before the nested-cards rule runs, and adds a test for it. The main path works for .html files. One helper detail lowers unquoted attribute values, which gives a false positive. Vue, Svelte and Astro files also get no lowering, though they use the same web stack.

- **bug** `skills/unslop-anything/scripts/detect.js:3119` — lowerHtmlNames also lowers all-caps unquoted attribute values
  The helper's inner replace lowers every name-shaped run in the unquoted parts of a tag, including values. The comment says only names are lowered, and the review rule is that values keep their case. In `<div class=CARD><div class="x">y</div></div>` the unquoted value `CARD` becomes `card`. TAG_ATTRIBUTE then reads class=card, isClassCard returns true, and nested-cards reports a card inside a card. In HTML, `CARD` is not the class `card`, so this is a false positive. Fix: lower only the attribute name, i.e. the word before `=` or the bare word that is not after `=`, and leave the text after `=` unchanged. This is a pre-existing helper behaviour that this PR now routes nested-cards through. Its effect on the other three callers should be checked too.
  Example: <DIV CLASS=CARD><DIV CLASS="x">y</DIV></DIV> is lowered to <div class=card>..., and the rule reports line 1 as a nested card.
- **missed_case** `skills/unslop-anything/scripts/detect.js:4779` — Vue, Svelte and Astro templates use the web stack but are not lowered
  nested-cards runs on stack "web", which covers .vue, .svelte and .astro (line 35 maps .vue to web). lowerHtmlNames only accepts .html, .htm, .twig, .njk, .liquid, .hbs, .handlebars and .ejs. So `<ION-CARD>` inside a .vue template still misses the card, while the same markup in index.html is found. The new test only covers index.html, so this gap is not tested. Whether Vue SFC templates should be case-insensitive is not verified here; if they should, add the extensions to the regex in lowerHtmlNames and a test with a .vue file. If not, say so in the comment.
  Example: A Vue template `<template><ION-CARD><ION-CARD-CONTENT><ION-CARD>...` in Order.vue is not reported, but the same markup in order.html is.

<details><summary>Brug's club</summary>

```text
brug: 2 problems, 2 bonks, +2 gold
  (^‿^)(●)     _(x_x)_  _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 4 calls, 6 tool calls, $0.0055, 29s</sub>
