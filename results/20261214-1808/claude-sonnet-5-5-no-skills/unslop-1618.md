**brug** (claude-sonnet-5-5) — The change lowercases all-caps HTML tag and attribute names in `nested-cards` by calling the existing `lowerHtmlNames` helper, as other rules already do. I found no problems. The helper keeps offsets unchanged and leaves mixed-case names alone. `file` is passed to every rule's `find`, and the new test covers the upper-case and lower-case forms.

No problems found.

<sub>4 calls, 5 tool calls, $0.0609, 9s</sub>
