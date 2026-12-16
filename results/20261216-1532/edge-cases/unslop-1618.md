<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-1.gif" alt="Brug bonks 1 villager(s)" width="720">

**brug** — The change routes nested-cards through lowerHtmlNames so upper-case tag and attribute names match. The new test fails without the change and the rest of the path checks out. One gap: the shared helper also lowers unquoted attribute values, which the helper's own comment says it should leave alone, and that can create a false nested-card hit.

- **bug** `skills/unslop-anything/scripts/detect.js:3120` — lowerHtmlNames also lowers unquoted attribute values, so a class value in capitals is read as a card class
  The helper's comment says to lower names written in capitals 'outside the quoted values'. The replacement at line 3119-3120 treats every non-quoted run (`[^"']+`) as names, so an unquoted value such as `class=CARD` is lowered to `class=card`. In HTML the class `CARD` is a different class from `card`, and the nested-cards rule now reads it as Bootstrap's card. Example: in an .html file, `<DIV CLASS=CARD><DIV CLASS=CARD>x</DIV></DIV>` now reports nested-cards, but before this change it did not, because `CARD` is not the class `card`. The fix is to lower only the tag name and the attribute-name positions (the words before `=` or standing alone), and leave the text after `=` alone. This helper is shared with img-no-alt and the other two callers, so the same fix covers them. Note that this part of the helper predates this diff; the diff makes it matter for nested-cards.

<details><summary>Brug's club</summary>

```text
brug: 1 problem, 1 bonk, +1 gold
  (^‿^)(●)     _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 5 calls, 8 tool calls, $0.0056, 26s</sub>
