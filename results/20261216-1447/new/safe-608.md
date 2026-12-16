<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-2.gif" alt="Brug bonks 2 villager(s)" width="720">

**brug** — The new PHP rule for insecure random reports the right fixture lines and its exemption works for the cases in the fixture. It has one false positive from the unbounded gap between the name and the call, and it misses upper-case PHP function names.

- **bug** `src/rules/code.rs:1226` — PHP rule reports a safe token because an unrelated rand() later on the same line
  The new PHP pattern runs `[^\n]*` between the secret-like name and the call, so the gap crosses `;`. A secret assigned a CSPRNG value, followed on the same line by an unrelated non-secret `rand()`, is reported. The exemption only looks at the name's own suffix (`_count`, `Length`, ...), so it does not help here. The js_py rule has the same gap, but this is a new rule and should not copy it. Bound the gap to one statement, e.g. `[^;\n]*`, so the call must belong to the same assignment.
  Example: <?php $token = random_int(1, 9); $n = rand(1, 6);  -> line 1 is reported as code.insecure-random, but $token is made with random_int() and is safe. With `[^;\n]*` it is quiet.
- **missed_case** `src/rules/code.rs:1226` — Upper-case PHP function names are not matched
  PHP function names are case-insensitive, but the call alternatives `mt_rand|rand|uniqid|lcg_value|str_shuffle` are written in lower case and have no (?i) flag. A call written as MT_RAND or Rand is not reported, although it is the same insecure generator. Make only the function-name part case-insensitive, e.g. `(?i:mt_rand|rand|uniqid|lcg_value|str_shuffle)`, so the name prefix and its exemptions stay as they are.
  Example: <?php $resetToken = MT_RAND(100000, 999999); -> not reported; PHP runs it the same as mt_rand(), so it should be reported like line 2 of the fixture.

<details><summary>Brug's club</summary>

```text
brug: 2 problems, 2 bonks, +2 gold
  (^‿^)(●)     _(x_x)_  _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 3 calls, 4 tool calls, $0.0042, 19s</sub>
