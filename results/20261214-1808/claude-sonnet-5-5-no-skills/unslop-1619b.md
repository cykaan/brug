**brug** (claude-sonnet-5-5) — I found no problems in this change. `accent-word` now lowercases all-caps HTML names the same way the three other rules that call `lowerHtmlNames` do, and offsets stay unchanged so hit lines are still right. The new unquoted-value handling and the `/i` on the class attribute regex both look correct, and the new test covers them. I read the code and did not run the tests.



No problems found.

<sub>3 calls, 3 tool calls, $0.0534, 20s</sub>
