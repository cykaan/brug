---
name: edge-cases
description: Walking the paths and values a change leaves unhandled. For any change to logic, conditions, lists of cases, parsing or calls.
---

# Walking the edge cases

Trace paths, do not hunt by feeling. Start from the changed lines, walk what they can reach, and keep quiet about every case that is handled.

## The rest of the set

When a change treats some members of a fixed set specially (enum values, status codes, file types, spellings, flags, platforms, ranges), the members it does not name are cases too.

- Write down the whole set, from the code that defines it or the rule of the language. Then ask of each member the change leaves out: what happens to it now, and was that meant?
- The set is often wider than the change suggests: two spellings fixed out of three, one of several places that list the same members.

## Branches and values

- For each condition, loop, early return and error path in the change: what happens on the side that is not written (no `else`, no default, an empty list, zero, one, the last item, a missing value, a failed call)?
- A value checked or fetched a second time was checked again because something in between can change it. Find that something, and what is skipped when the second check fails.
- For each call the change adds or edits, in tests too, read the function it calls: number, order, types and defaults of the arguments.

## Who relied on the old behaviour

- Name what is different after the change: a returned value, a spelling, an order, an error, a default. Search for the code that uses it and read whether it still accepts the new form.
- For removed or replaced code: which check or promise did it carry? If nothing carries it now and the change does not say so, that is a finding.

## The title is a claim

Take what the title says the change does ("in any case", "for all files", "same as X") and try to break it with one input. A comment that repeats the claim does not prove it.

## Before reporting

- The input must be able to reach the changed line: follow it from a caller, a file type or a user's action. If a caller or an earlier check already stops it, drop it.
- One finding per cause, with the one input that shows it best, not one per variant.
- Most paths turn out to be handled. Ending with nothing to report is a normal result.
