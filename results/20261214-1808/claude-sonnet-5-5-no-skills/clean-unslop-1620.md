**brug** (claude-sonnet-5-5) — The fix reuses the existing `lowerHtmlNames` helper for `decorative-numbering`, the same way three other rules already do, and it looks correct. I found one weak test assertion and nothing else.

- **test** `test/detect.test.js:13871` — Negative assertion for the no-heading case is vacuous
  `<DIV><SPAN>01</SPAN></DIV>` has only one distinct label. The rule needs at least two different labels (`new Set(...).size >= 2`) before it reports anything, so this returns `[]` whatever `lowerHtmlNames` does. It can't catch a regression in the case it claims to cover. Use three numbered spans with no heading after them (e.g. `<DIV><SPAN>01</SPAN></DIV><DIV><SPAN>02</SPAN></DIV>`) so the heading check is what keeps the rule quiet.
  Example: lines("<DIV><SPAN>01</SPAN></DIV>\n") returns [] because only one distinct label exists, not because of the heading check.

<sub>4 calls, 4 tool calls, $0.0529, 15s</sub>
