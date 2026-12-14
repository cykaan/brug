**brug** (claude-sonnet-5-5) — The change follows the pattern already used by three other rules. It calls `lowerHtmlNames` at the top of `static-badge`, and offsets stay the same. I found one weak test and no bugs in the code.

- **test** `test/detect.test.js:13871` — ION-BADGE assertion compares two results and never checks they are non-empty
  The `<ION-BADGE>` case asserts only that the upper-case result equals the lower-case result. If neither version is flagged, both are `[]` and the test passes. That would also happen on the old code, so this line does not show the fix works. The other assertions are explicit. This one should be explicit too.
  Example: `lines('<ION-BADGE>Beta</ION-BADGE>\n', "page.htm")` and `lines("<ion-badge>Beta</ion-badge>\n", "page.htm")` are both `[]` if `ion-badge` stopped being matched. `deepStrictEqual` still passes. Assert `[1]` instead.

<sub>3 calls, 3 tool calls, $0.0376, 13s</sub>
