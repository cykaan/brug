**brug** (claude-haiku-5-5) — The change routes static-badge through the existing lowerHtmlNames helper, which is the same pattern clickable-div and img-no-alt already use, and offsets are preserved. I found one weak test assertion; the rest of the logic looked sound on the paths I checked.

- **test** `test/detect.test.js:13861` — Uppercase ION-BADGE assertion compares against another result and can pass vacuously
  The line `assert.deepStrictEqual(lines('<ION-BADGE>Beta</ION-BADGE>\n', "page.htm"), lines("<ion-badge>Beta</ion-badge>\n", "page.htm"));` only checks that the uppercase and lowercase inputs agree. If both return [] (for example, if the ion-badge path never fires for a .htm file), the test passes and proves nothing about the fix. Every other assertion in this block pins an expected line number, so this one should too, e.g. `deepStrictEqual(lines(...), [1])`, after confirming the lowercase form actually produces a hit.
  Example: Both `lines('<ION-BADGE>Beta</ION-BADGE>\n', "page.htm")` and the lowercase variant return [] today; the assertion still passes.

<sub>3 calls, 4 tool calls, $0.0028, 15s</sub>
