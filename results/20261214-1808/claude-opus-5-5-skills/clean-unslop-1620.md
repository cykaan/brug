**brug** (claude-opus-5-5) — I found no problems in this change. Before it, the rule's heading check `<(?:h[2-6]|…)` only knew lowercase names, so it missed `<H3>`. Now `lowerHtmlNames` lowercases names written in capitals, keeps every offset, and leaves text between tags and quoted values as they were. The other checks in the rule already ignore case: the closing-tag filter has `/i`, and so does `SEQUENCE_SIGN`. The new test fails on the old code, because uppercase input gave `[]` there, and passes with the fix.

No problems found.

<sub>4 calls, 4 tool calls, $0.0960, 17s</sub>
