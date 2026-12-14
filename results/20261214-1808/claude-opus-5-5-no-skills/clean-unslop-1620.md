**brug** (claude-opus-5-5) — I found no problems in the code. Before this change, only `headingAfter` was case-sensitive: the closing-tag filter already used `/i`, and so did `SEQUENCE_SIGN`. Running the rule on `lowerHtmlNames(raw, file)` fixes it, and offsets stay the same, so line numbers do not move. One test assertion does not check what its comment says it checks.

- **test** `test/detect.test.js:13872` — The "no heading" assertion never reaches the heading check
  The comment says this assertion covers numbers with no heading after them. The input has only one literal label, `01`, though. The rule needs at least two different labels (`new Set(...).size >= 2`) before it calls `headingAfter`, so this case returns no findings at that size check. The result would be [] even if a heading followed, and in any letter case. So the test does not cover the part this PR changes. Use two or more labels with no heading after them instead, for example `<DIV><SPAN>01</SPAN><P>A</P></DIV><DIV><SPAN>02</SPAN><P>B</P></DIV>`. Another useful case is uppercase labels followed by a non-heading tag such as `<H1>` or `<P>`.
  Example: lines("<DIV><SPAN>01</SPAN><H3>Plan</H3></DIV>\n") also returns [] because there is only one label. So the assertion passes whether or not the heading check works.

<sub>5 calls, 5 tool calls, $0.1588, 21s</sub>
