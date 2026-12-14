**brug** (claude-haiku-5-5) — The accent-word rule now runs its matching on `lowerHtmlNames(raw, file)`, so all-caps HTML tag and attribute names like <H1>, <SPAN CLASS=...> are read the same as lowercase ones. I checked the helper: it only lowercases all-caps ASCII names outside quoted values, so offsets and lengths are preserved, and the rule's own offsets stay valid. The other rules already use the same pattern. I found no correctness problems.

No problems found.

<sub>4 calls, 4 tool calls, $0.0031, 14s</sub>
