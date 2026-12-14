**brug** (claude-sonnet-5-5) — The Doppler rule now uses the same `(?:\\[nrt]|\b)(…)\b` shape as the other provider rules, with the token in capture group 1. I found no problems. The unit-test case and the fixture line (`{{fake:doppler}}` exists in `tests/common/mod.rs`) are consistent with the existing harness.

No problems found.

<sub>4 calls, 5 tool calls, $0.0364, 7s</sub>
