**brug** (claude-sonnet-5-5) — The new PHP `code.insecure-random` rule works for the fixture lines, but it misses the common `$_SESSION['token'] = ...` form and reports a second entry on the same line.

- **missed_case** `src/rules/code.rs:1221` — Array-key assignment `$_SESSION['token'] = rand()` is not reported
  After the name the pattern allows only `['"]?` and then `\s*(?:=>?|:)`. In PHP the usual way to store a secret is an index assignment, where a `]` sits between the quote and the `=`. The `]` stops the match, so `$_SESSION['csrf_token'] = md5(uniqid());` and `$data['otp'] = mt_rand();` stay quiet. Only the `'otp' => rand()` form and plain `$var =` are covered. The changelog and the fixture mention `'otp' =>`, but the `$arr['key'] =` form is probably more common in real PHP code.
  Example: `$_SESSION['csrf_token'] = md5(uniqid());` — `csrf_token` then `'` then `]`, and `\s*(?:=>?|:)` cannot match `]`, so there is no finding. Allow an optional `\]` after the quote, e.g. `['"]?\]?\s*(?:=>?|:)`.
- **missed_case** `src/rules/code.rs:1221` — `[^\n]*` lets a random call on a different array entry or statement trigger the finding
  Between the name and the call the pattern accepts any text to the end of the line. A safe secret-named entry on the left is reported because of an unrelated `rand()` on the right. The `unless` exemption is only checked at the start of the match, which is the first secret-like name. It does not see a later `retries =>` or `$count =` on the same line. PHP arrays and one-line statements often hold several entries.
  Example: `$opts = ['token' => $given, 'retries' => rand(1, 3)];` is reported as an insecure token although the token is not random. `$token = bin2hex(random_bytes(rand(8, 16)));` is also reported, although the value comes from `random_bytes`. Bound the gap to one entry or statement, for example `[^;,\n]*`, and accept the approximation.
- **nit** `src/rules/code.rs:1221` — PHP function names are case-insensitive but the pattern is not
  PHP function names ignore case, but `(?:mt_rand|rand|uniqid|lcg_value|str_shuffle)` is case-sensitive. `MT_RAND(...)`, `Rand(...)` and `UniqId()` are valid calls and are missed. The name part uses `(?i:...)` only for the secret words. The fix is to wrap the function names in `(?i:...)`. The fixture has no upper-case case.
  Example: `$otp = Mt_Rand(1000, 9999);` has no finding.

<sub>4 calls, 6 tool calls, $0.0926, 30s</sub>
