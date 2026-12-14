**brug** (claude-haiku-5-5) — The change wraps the Postman API key pattern in the same `(?:\\[nrt]|\b)(...)\b` form the other provider rules use, so a key right after an escaped \n, \r or \t is now reported. I found no bugs in the regex, the unit test, the fixture or the EXPECTED line.

No problems found.

<sub>6 calls, 7 tool calls, $0.0057, 11s</sub>
