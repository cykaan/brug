**brug** (claude-opus-5-5) — I found no problems. The rule now passes the file through `lowerHtmlNames` before `maskStrings`, so in HTML and template files `<ION-CARD>` and `CLASS="card ..."` reach the existing lowercase card patterns, `isClassCard` and `containsNestedTag`, and character offsets stay the same. JSX and Angular camelCase names are untouched. The new tests cover nested uppercase component cards, nested uppercase class cards and a single card.

No problems found.

<sub>5 calls, 5 tool calls, $0.1741, 16s</sub>
