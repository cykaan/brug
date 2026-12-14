**brug** (claude-haiku-5-5) — The new PHP-specific `code.insecure-random` rule looks correct on the fixture: the five secret-named `rand`/`mt_rand`/`uniqid`/`lcg_value`/`str_shuffle` assignments are flagged, `random_int`, `random_bytes`, `array_rand` and the count-style names are quiet, and the exclusion regex and `NOT_A_SECRET_TAIL` behave as intended for PHP. I found one minor false-positive shape, which is shared with the existing JS/Python rule.

- **nit** `src/rules/code.rs:1214` — Same-line match can pair a secret name with an unrelated rand() call
  The PHP pattern allows `[^\n]*` between the secret-like name and the generator call, so any later `rand(`/`mt_rand(` on the same line counts. A line such as `$token = $input; $n = rand(1, 6);` or `'token' => $value, 'n' => rand()` is reported even though the generator does not produce the token. The JS/Python rule has the same shape, so this is consistent with the existing design rather than a regression, and the fixture does not exercise it. Consider a note in the comment, or a fixture line that documents the accepted trade-off.

<sub>6 calls, 10 tool calls, $0.0095, 33s</sub>
