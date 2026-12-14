**brug** (claude-opus-5-5) — I found no problems. `secret.doppler-token` now uses the same `(?:\\[nrt]|\b)(...)` pattern with a capture group as the other provider rules, so a Doppler token right after an escaped `\n`, `\r` or `\t` is now reported. The new unit test case and the new fixture line at config.py:177 both match the existing test helpers, and the shared escape test checks what this rule needs.

No problems found.

<sub>3 calls, 2 tool calls, $0.0602, 12s</sub>
