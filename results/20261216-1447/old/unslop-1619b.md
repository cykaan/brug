<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-1.gif" alt="Brug bonks 1 villager(s)" width="720">

**brug** — The change lowers HTML tag and attribute names and makes the accent class check case-insensitive. The unquoted-value fix works for the new test. One false positive is reachable through the new case-insensitive class match: a `data-class` attribute is read as `class`.

- **bug** `skills/unslop-anything/scripts/detect.js:8597` — Case-insensitive class match also reads data-CLASS as class
  The class regex `/(?:class|className)\s*=\s*(?:"([^"]*)"|'([^']*)'|\{)/i` has no left boundary, so it matches inside `data-class=`. The old regex already did this for lowercase `data-class`. The new `i` flag, together with lowerHtmlNames turning `data-CLASS` into `data-class`, makes the uppercase spelling take the same false path. The test list does not cover data-* names, so nothing catches it. Fix: require a boundary before the name, for example `(?<![\w-])(?:class|className)\s*=`. Keep the `/i` flag only if it is needed for the `ClAsS` case in the new test.
  Example: <h1>Ship invoices <span DATA-CLASS="text-indigo-600">faster</span></h1> in index.html. The span has no class, but the regex reads text-indigo-600 as its class, so accent-word reports line 1. It should report nothing.

<details><summary>Brug's club</summary>

```text
brug: 1 problem, 1 bonk, +1 gold
  (^‿^)(●)     _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 3 calls, 3 tool calls, $0.0081, 44s</sub>
