**brug** (claude-haiku-5-5) — The change extends secret.doppler-token to match after an escaped \n, \r or \t by using the same pattern shape as secret.age-key, and adds a unit case and a fixture line. I checked the capture-group handling in src/rules.rs (Secret family takes the last capture group as the secret value) and the fixture line numbering and fake generator. I found no problems.</summary>
<parameter name="findings">[]

No problems found.

<sub>6 calls, 7 tool calls, $0.0052, 11s</sub>
