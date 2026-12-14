**brug** (claude-sonnet-5-5) — The fix is sound. `decorative-numbering` now runs `lowerHtmlNames` the same way as the other three rules that call it, and it keeps the original offsets. I found one weak assertion in the new test and nothing wrong in `detect.js`.

- **test** `test/detect.test.js:13872` — The "no heading after the number" assertion stays quiet for a different reason
  The input `<DIV><SPAN>01</SPAN></DIV>` has only one distinct label, `01`. The rule needs at least two different labels before it reports anything (`new Set(...).size >= 2`). So the assertion passes on the old code and on the new code, whatever the case of the tags. It does not show that a missing `<h3>` keeps the rule quiet.
  Example: `lines("<DIV><SPAN>01</SPAN></DIV>\n")` is `[]` because the set holds only `01`, not because no heading follows. A real check would use `<DIV><SPAN>01</SPAN></DIV><DIV><SPAN>02</SPAN></DIV>\n`, which has two labels and no heading.

<sub>5 calls, 5 tool calls, $0.0723, 15s</sub>
