<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-2.gif" alt="Brug bonks 2 villager(s)" width="720">

**brug** — The new PHP `code.insecure-random` rule catches the five PHP generators on a secret-named line, and the fixture covers them. Two gaps: the rule reports a safe token when a later statement on the same line calls `rand()`, and it misses uppercase PHP function names, which PHP accepts.

- **bug** `src/rules/code.rs:1226` — A safe token is reported when a later statement on the same line calls rand()
  The PHP pattern joins the name and the generator with `[^\n]*`, which runs past a `;`. So a secret name in one statement is paired with an unrelated `rand(` in a second statement on the same line. The exemption is anchored at the name, so it does not help either. The same shape appears in the js_py rule, but this new PHP rule is what introduces it for PHP files.
  Example: `$token = bin2hex(random_bytes(16)); $pick = mt_rand(1, 6);` The token is generated with random_bytes(), which is safe, but the rule reports line 1 because `mt_rand(` appears later on the line. Expected: no finding on this line.
- **missed_case** `src/rules/code.rs:1226` — Uppercase PHP generator names are not matched
  PHP function names are case-insensitive, but the generator alternation `(?:mt_rand|rand|uniqid|lcg_value|str_shuffle)` is case-sensitive. Only the name part uses `(?i:...)`. The fixture has no uppercase case, so this gap is not tested.
  Example: `$resetToken = MT_RAND(100000, 999999);` or `$otp = Rand(1000, 9999);` The rule reports nothing. PHP runs both, so both should be reported.

<details><summary>Brug's club</summary>

```text
brug: 2 problems, 2 bonks, +2 gold
  (^‿^)(●)     _(x_x)_  _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 4 calls, 5 tool calls, $0.0062, 23s</sub>
