**brug** (claude-opus-5-5) — I found no problems. The rule now runs its input through `lowerHtmlNames` first, as three other rules already do. That helper keeps every offset the same, so reported line numbers don't move, and it only touches HTML and template files (`.html`, `.htm`, `.twig`, `.njk`, `.liquid`, `.hbs`, `.handlebars`, `.ejs`). Before this change the heading and span patterns already ignored case, but the class-attribute regex did not, so `<SPAN CLASS="text-indigo-600">` was missed; with the names lowered it is now caught. Mixed-case names such as `Heading`, `Title`, `Text` and `Box` are left alone, so the JSX component branches behave as before.

No problems found.

<sub>3 calls, 4 tool calls, $0.1064, 18s</sub>
