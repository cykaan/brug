<img src="https://raw.githubusercontent.com/cykaan/brug/main/assets/brug-1.gif" alt="Brug bonks 1 villager(s)" width="720">

**brug** — The change lowers all-caps HTML names before the nested-cards rule runs, so <ION-CARD> and <DIV CLASS=...> now work. But the rule's component-name list is still case-sensitive, so an all-caps <CARD> is lowered to "card" and never matches "Card".

- **missed_case** `skills/unslop-anything/scripts/detect.js:4792` — All-caps <CARD> is lowered to "card" and no longer matches the card names
  The fix lowers all-caps HTML names with lowerHtmlNames before the rule runs (line 4779). The component alternation in cardTags (line 4792) is case-sensitive and lists "Card" and "Card.Root", but not "card". So in an .html file, `<CARD>` becomes `<card>` and is not recognised as a card. The same nesting is still reported when written as `<Card>`, because mixed case is left alone. The PR title says tag names are read in any case, so this is a gap in the stated fix. Example: index.html containing `<CARD><CARD>x</CARD></CARD>`. Currently no finding; `<Card><Card>x</Card></Card>` does report. Fix: make the component-name match case-insensitive for the HTML path (for example add "card" to the alternation, or test cardName with the i flag for names that were lowered), and add `<CARD>` nesting to the new test.

<details><summary>Brug's club</summary>

```text
brug: 1 problem, 1 bonk, +1 gold
  (^‿^)(●)     _(x_x)_
```
</details>

<sub>brug · claude-haiku-5-5 · 6 calls, 7 tool calls, $0.0056, 20s</sub>
