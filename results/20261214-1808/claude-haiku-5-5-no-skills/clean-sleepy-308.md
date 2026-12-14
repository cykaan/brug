**brug** (claude-haiku-5-5) — The change makes reserve percentages print as set (12.5 stays 12.5, 20.0 stays 20) instead of being rounded with {:.0}, through a new util::set_percent helper used in the night log, the summary line and usage_line. I found no remaining {:.0} reserve formatting, the imports are present in every touched module, and the new tests cover the fractional case.</summary>
<parameter name="findings">[]

No problems found.

<sub>5 calls, 7 tool calls, $0.0050, 11s</sub>
