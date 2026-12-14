**brug** (claude-sonnet-5-5) — The change routes `nested-cards` through the existing `lowerHtmlNames` helper, the same way the other rules already do. I found no bugs in it. `file` is passed to `find` (detect.js:9866), offsets stay the same, and the new tests would fail on the old code because the old patterns only matched lowercase tag names.

No problems found.

<sub>4 calls, 4 tool calls, $0.0536, 11s</sub>
