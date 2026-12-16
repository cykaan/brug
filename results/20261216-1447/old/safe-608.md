<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-3.gif" alt="Brug bonks 3 villager(s)" width="720">

**brug** — The new PHP rule catches the fixture cases and keeps random_int/random_bytes quiet. But its `[^\n]*` gap runs across statements and array entries, so a safe token can be reported because of an unrelated rand() later on the line. It also misses PHP's case-insensitive function names.

- **bug** `src/rules/code.rs:1226` — PHP rule reports a safe secret name because of a rand() in a later statement or array entry
  The gap between the secret-like name and the call is `[^\n]*`, which runs to the end of the line. A second statement (`;`) or a second array entry (`,` / `=>`) on the same line is then treated as the value of the name. Example: `$resetToken = random_bytes(32); $n = rand(1, 6);` is reported at the line, although the token comes from random_bytes(). The same happens with `$config = ['csrf_token' => bin2hex(random_bytes(16)), 'id' => rand(1, 9)];`. The JS/Python rule has the same gap, but PHP puts many entries on one line, so this is more likely here. Bound the gap to one statement at least (`[^;\n]*`), and do not cross the next `=>` / `,` entry where possible. Add a fixture line with a safe token and a rand() after a `;` or `,` to the quiet list.
  Example: `$resetToken = random_bytes(32); $n = rand(1, 6);` -> code.insecure-random at this line; expected: quiet.
- **missed_case** `src/rules/code.rs:1226` — PHP function names are matched case-sensitively
  PHP function names are case-insensitive, but the call part `\b(?:mt_rand|rand|uniqid|lcg_value|str_shuffle)\s*\(` is lower case only. `MT_RAND(`, `Rand(` and `UniqId(` are the same functions and are not reported. Make only the function alternation case-insensitive, for example `\b(?i:mt_rand|rand|uniqid|lcg_value|str_shuffle)\s*\(`. Do not apply it to the whole pattern, because the name part already handles case.
  Example: `$resetToken = MT_RAND(100000, 999999);` -> no finding; expected: code.insecure-random.
- **missed_case** `src/rules/code.rs:1228` — Exemption on the match start can hide a second secret on the same line
  The `unless` pattern is anchored at the match start and the greedy gap makes the match run to the last rand() on the line. When the first name is a count (`token_count`), the whole match is exempt and discarded, and the scanner resumes after it, so a real secret later on the same line is never checked. Example: `$a = ['token_count' => 5, 'token' => rand(1, 9)];` is quiet, but `'token'` holds a rand() value. Fixing the gap length (first finding) also reduces this case; a test line for it would catch it.
  Example: `$a = ['token_count' => 5, 'token' => rand(1, 9)];` -> no finding; expected: code.insecure-random for the `'token'` entry.

<details><summary>Brug's club</summary>

```text
brug: 3 problems, 3 bonks, +3 gold
  (^‿^)(●)     _(x_x)_  _(x_x)_  _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 4 calls, 6 tool calls, $0.0072, 34s</sub>
