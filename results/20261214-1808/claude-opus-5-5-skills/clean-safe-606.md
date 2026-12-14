**brug** (claude-opus-5-5) — I found no problems. The Postman pattern now uses the same `(?:\\[nrt]|\b)(...)` form as the other provider rules, so a key right after an escaped `\n`, `\r` or `\t` is reported. The key sits in capture group 1, so only the key is masked and the escape is not. The new unit test case (24 and 34 hex characters, a short look-alike, and a trailing hex `a` that blocks the too-long form) and fixture line 177 match the existing `{{fake:postman}}` generator and the EXPECTED numbering.

No problems found.

<sub>6 calls, 5 tool calls, $0.1645, 14s</sub>
