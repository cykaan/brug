**brug** (claude-sonnet-5-5) — The change applies the existing `lowerHtmlNames` helper to `static-badge`, the same way the other rules already do. I found no functional problems. One test assertion is weaker than it looks.

- **nit** `test/detect.test.js:13871` — ION-BADGE test compares two results instead of checking a value
  The `<ION-BADGE>` assertion only checks that the uppercase and lowercase inputs give the same lines. If both returned `[]`, for example after `ion-badge` was dropped from `badgeName`, it would still pass. It does not show that the uppercase form is detected.
  Example: `lines('<ION-BADGE>Beta</ION-BADGE>\n', "page.htm")` is only compared with `lines("<ion-badge>Beta</ion-badge>\n", "page.htm")`. Asserting `[1]` directly would catch a regression in both forms.

<sub>3 calls, 3 tool calls, $0.0353, 10s</sub>
