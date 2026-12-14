**brug** (claude-sonnet-5-5) — I found no problems in this change. `lowerHtmlNames` now keeps unquoted attribute values such as `id=SR-ONLY` unchanged, `accent-word` reads the lowered code, and the `class` regex got an `/i` flag. All the new test cases check out by reading the code. I did not run the tests.

No problems found.

<sub>1 calls, 0 tool calls, $0.0333, 14s</sub>
