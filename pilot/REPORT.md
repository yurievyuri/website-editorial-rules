# Do short rules work as well as the full ones?

Not in our test. The full rules stay: the short version missed three of the five conditions we had written down in advance.

This was a small technical comparison by AI on 28 December 2026: twelve texts, six tasks about one service, Novella. It doesn't show how people understand the texts. The texts themselves are test material, so they aren't published here.

## The conditions

| Condition | Result | Met |
|---|---|---|
| All six pairs rated | 36 of 36 ratings, no incomplete pairs | Yes |
| No critical errors in the short versions | One judge flagged the short text of pair 4 in both orders, and another once, for a different phrase | No |
| At least as many correct answers as the full versions | Short 5 of 6, full 6 of 6 | No |
| The full versions won no more than one pair | They won two: 2 and 4 | No |
| Median time at least 20% lower | 31% lower, but the two authors measured time differently | Yes, with a caveat |

## By pair

| Pair | Task | Author | Winner | Votes short / full | Tie or unstable |
|---|---|---|---|---|---|
| 1 | Which documents are supported | Claude | none | 0 / 1 | 2 |
| 2 | Start monitoring a page | Claude | full | 0 / 2 | 1 |
| 3 | Is checking by hand enough | Claude | short | 3 / 0 | 0 |
| 4 | Choose a frequency | GPT | full | 0 / 2 | 1 |
| 5 | Why an alert came | GPT | none | 1 / 0 | 2 |
| 6 | An old version, then deleting the account | GPT | none | 1 / 0 | 2 |

Two wins against one give an exact p of 1.0. You can't conclude that the full rules are better in general.

## Critical errors read two ways

**By the recorded rule,** any flag counts. Both texts of pair 4 were flagged, so the condition isn't met.

**An additional analysis** requires two of the three judges to name the same place. There are no such places. We introduced this threshold after the ratings but before GPT's key was opened, so the decision doesn't rest on it. The decision doesn't change either: two other conditions fail under any reading.

Part of the cause is our reference answer. It listed "suggesting a check more often than daily" as an error and meant Novella. The texts suggested checking by hand for a one-hour limit and said plainly that the service's schedules don't fit.

## Where the short version lost

Both lost pairs were about time. In pair 2, judges noted that the full text explained what the wait consists of: the gap between checks plus the email setting. In pair 4, the short text gave a correct table, then advised daily checks for a seven-day limit, which blurred the answer. The [editing step](../rules/WRITING.md#step-7-editing) now covers this.

In pair 3 every judge chose the short text: a cost formula and a one-month trial gave a clearer criterion, while the full text spent space on details that didn't affect the choice.

These are observations from one pair per task, not proven properties of the rules.

## Time

| Author | Short, median | Full, median | Difference |
|---|---|---|---|
| Claude, the whole run with edits | 57 s | 105 s | −46% |
| GPT, until the article was first saved | 36 s | 41 s | −12% |
| Together, for reference | 46 s | 66.5 s | −31% |

The six texts took 277 and 426 seconds in total. For GPT alone, the saving is below the 20% threshold.

## Limitations

- All judges were Claude models: Opus, Sonnet and Haiku. A model of the same family wrote pairs 1–3.
- The coordinator of pairs 1–3 knew the key while anonymizing the texts. The edits followed one list: the heading of the facts section and the source list.
- Judges weren't asked which text used the short rules, so blinding wasn't measured.
- One pair per task, one service, one language.

## Which text was which

| Pair | A | B |
|---|---|---|
| 1 | short | full |
| 2 | full | short |
| 3 | full | short |
| 4 | full | short |
| 5 | short | full |
| 6 | short | full |

The SHA-256 of both key files matched the values recorded before the texts were written.

## Before the next test

Rewrite reference answer 4 to separate the service's abilities from checking by hand, and the time of detection from the time of the email. Use another service and one way of measuring time.
