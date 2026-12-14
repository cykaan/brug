**brug** (claude-opus-5-5) — I found no problems. `reserve_answer` strips one trailing `%` and the spaces around it, so `20%`, ` 12.5 % ` and `0%` read as numbers. The error text and the 0 to 100 check stay as before. Odd input like `NaN`, `inf` and `-0` is still refused, or treated as 0 (no reserve), as before the change. The new test covers each case it claims.

No problems found.

<sub>2 calls, 1 tool calls, $0.0589, 7s</sub>
