**brug** (claude-haiku-5-5) — The change routes accent-word through lowerHtmlNames for HTML-like files, keeps unquoted values' case, and makes the class-attribute regex case-insensitive. I found the HTML path consistent with the other rules that use the same helper, and offsets are preserved. One small regression risk is in the newly case-insensitive class regex, which is applied to JS/TSX code too.

- **nit** `skills/unslop-anything/scripts/detect.js:8597` — Case-insensitive class regex also applies to non-HTML (JSX/Vue) attributes
  The `classes` regex gained the `/i` flag. `attrs` is only lowercased by lowerHtmlNames for .html/.twig/etc. files, so in JS/TSX/Vue sources the regex now also matches case variants such as `Class=` or `CLASSNAME=`. Those are different props in JSX (a component prop named `Class` is not the DOM class), so an accent-looking span with such a prop could now be reported where it was not before. The change is small, but no test covers a JSX case, so this behavior is unverified. Consider applying `/i` only when the file is HTML-like, or leaving the regex case-sensitive and relying on the lowering pass.

<sub>3 calls, 3 tool calls, $0.0044, 23s</sub>
