**brug** (claude-sonnet-5-5) — The change calls the existing `lowerHtmlNames` helper at the top of `accent-word.find`, in the same way as the other rules that already use it. The helper keeps offsets unchanged, so hit positions and line numbers stay correct. Quoted values keep their case. Mixed-case names such as Angular's `ngSrc` and JSX components are left alone. I found no problems, but I only read the code and did not run the tests.

No problems found.

<sub>3 calls, 4 tool calls, $0.0465, 11s</sub>
