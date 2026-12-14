**brug** (claude-haiku-5-5) — The change routes decorative-numbering through lowerHtmlNames so an all-caps <H3>, <DT> or <SPAN> is read like its lowercase form. I checked the helper: it preserves offsets, and SEQUENCE_SIGN is case-insensitive and does not match the test's step text. The main test assertion (uppercase output equals lowercase output) fails without the fix, so it does guard the change. One test assertion is weaker than it looks.</summary>
<parameter name="findings">[{"file":"test/detect.test.js","severity":"nit","title":"Third assertion does not exercise case handling","body":"`lines(\"<DIV><SPAN>01</SPAN></DIV>\\n\")` contains only one distinct label (01). The rule requires at least two different literal labels before it reports anything, so this returns [] whether or not the lowercasing is applied. It passes trivially and does not test the new behavior. Use two labels with no heading after them, for example `<DIV><SPAN>01</SPAN></DIV><DIV><SPAN>02</SPAN></DIV>` in uppercase, so the assertion would fail if the heading check were wrongly triggered by case."}]

No problems found.

<sub>4 calls, 5 tool calls, $0.0033, 16s</sub>
