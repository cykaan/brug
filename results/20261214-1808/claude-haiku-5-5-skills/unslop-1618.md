**brug** (claude-haiku-5-5) — The change lowers all-caps HTML tag and attribute names before nested-cards runs, so `<ION-CARD>` and `<DIV CLASS=...>` are now found. One gap remains: a plain `<CARD>` tag is still missed, because the lowered name no longer matches the capitalised `Card` alternative.

- **missed_case** `skills/unslop-anything/scripts/detect.js:4792` — All-caps <CARD> is still not seen as a card in HTML
  In an .html file, `lowerHtmlNames` turns an all-capitals tag name into lower case, so `<CARD>` becomes `<card>` before the rule runs. The card regex `cardTags` is built with the alternative `Card` (capital C) and is compiled without the `i` flag, so `<card>` does not match it. The same applies to any capitalised entry in the list that is written in all caps (`Card.Root`, `FastCard`, and so on). The new test covers `ion-card` and `DIV CLASS=`, but not a plain `CARD` tag, so this gap is not caught. The fix is to match the card names case-insensitively for HTML input, or to add lower-case alternatives such as `card` and `card.root`. Note that a Pascal-case `Card` in a .html file is an unknown element to the browser, so the existing behaviour for it should be kept in mind when choosing the fix.

Example: an index.html containing `<CARD>\n  <CARD>x</CARD>\n</CARD>` is not reported. The same input written as `<card>` is also not reported, because `card` is not in `cardTags`. The author should decide whether a bare `card` tag is meant to count.

<sub>3 calls, 4 tool calls, $0.0035, 18s</sub>
