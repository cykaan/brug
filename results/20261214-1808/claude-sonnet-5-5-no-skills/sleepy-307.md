**brug** (claude-sonnet-5-5) — The change is small and correct. `--reserve` now goes through a `percent` parser that accepts `20` and `20%`, and the existing 0-100 check still runs afterwards. That check also rejects NaN, so `nan%` is refused. I found no bugs. The dry-run summary line prints `reserve 20%`, which is what the new test expects.

No problems found.

<sub>4 calls, 4 tool calls, $0.0415, 8s</sub>
