**brug** (claude-haiku-5-5) — The change runs the decorative-numbering rule on a copy of the file with all-caps HTML tag and attribute names lowered (via the existing lowerHtmlNames helper). I found no concrete input where it gives a wrong result. Offsets are preserved, SEQUENCE_SIGN is case-insensitive so lowering cannot hide a sequence word, and the new test fails without the change because <H3> would not match the lowercase heading pattern.

No problems found.

<sub>4 calls, 4 tool calls, $0.0041, 24s</sub>
