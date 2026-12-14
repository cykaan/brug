**brug** (claude-opus-5-5) — The fix looks correct to me. static-badge now runs `lowerHtmlNames` on the source before matching, and that helper changes no offsets. It leaves quoted values and the text between tags alone, so badge words like "NEW" are still matched as written. Tag names, `class` and `hidden` (which `renderedConditionally` checks) now get read in any case. I found one small weakness in the new test.

- **test** `test/detect.test.js:13870` — The ION-BADGE assertion passes even if neither case is flagged
  The new test compares the result for `<ION-BADGE>` with the result for `<ion-badge>`, but never checks that the lowercase version is flagged. If a later change stopped static-badge from flagging `ion-badge` in .htm files, both calls would return [] and this assertion would still pass, so it would no longer test the case-insensitive tag-name path, which is what this PR adds. It would be better to check the exact result, `[1]`, as the SPAN assertions above it do.
  Example: If `ion-badge` were dropped from `badgeName`, `lines('<ION-BADGE>Beta</ION-BADGE>\n','page.htm')` and the lowercase call would both return [] and the test would still pass.

<sub>7 calls, 7 tool calls, $0.2432, 26s</sub>
