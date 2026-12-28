# Measuring quality, originality and effect

Optional guide to [acceptance](../rules/QUALITY-GATE.md) and [measurement](../rules/MEASUREMENT.md). Q01–Q15 check that the editors did everything. They don't check whether the article helped. Below are three separate measures. Don't add them into one score: strong traffic doesn't fix dangerous advice, and an exact text may be needed by nobody.

## 1. Quality: did the reader complete the task

**Task test.** You need five people from the audience who haven't seen the text.

1. Turn the criteria from step 2 into three to five questions with checkable answers. At least one asks what **can't** be concluded from the article.
2. The person answers before reading, reads, then answers again. The text stays open.
3. Record correct answers, time and where they looked.
4. A dangerous mistake by even one person stops the release. An ordinary mistake by two means the section must be rewritten.

The numbers 5 and 2 are an editorial rule. The test finds problems but doesn't measure a share of the audience.

**Blind comparison of two versions.** Useful when two editors or two models disagree.

1. Remove names, version numbers and traces of editing. Call the texts A and B.
2. Give the judge the reader's task and one question: with which text will the reader solve it more correctly?
3. Each judge rates the pair twice, the second time in reverse order. A win counts only if the choice didn't change.
4. The `judge` command in the [script](../tools/METRICS.md) counts the results.

The swap matters. [The MT-Bench study](https://arxiv.org/abs/2306.05685) described how model judges tend to choose by position and prefer longer text. In [a 2026 paper](https://arxiv.org/html/2611.37292v1), four models forced to choose changed their decision after a swap in 24–53% of pairs. A model may also [prefer its own texts](https://arxiv.org/html/2604.23178v2), so no model should be the only judge of its own version. People decide, models help find the weak spot.

Six wins out of six give p = 0.03. Five out of five give 0.06. One pair of texts doesn't prove that one set of rules is better: you need different topics. See [our own comparison](../pilot/REPORT.md).

## 2. Originality: what is new here

The word has two meanings, and confusing them is dangerous.

| Meaning | How to check | What to decide |
|---|---|---|
| The text isn't copied | `overlap` with your own similar pages and with open sources | Open and read long matches. Quotes, names and required wording are allowed |
| The thought doesn't repeat others | The contribution table below | No row that "only we have": don't release the article, or change the topic |

There is no general "90% unique" threshold. Retelling someone's article in other words gives an excellent percentage and no benefit.

**Contribution table.** Open up to five pages that already answer the question.

| What helps to decide | Ours | Others | What confirms it |
|---|---|---|---|
| Your own measurement, calculation or case | | | File, date, method |
| A condition under which the usual advice fails | | | Source |
| A tool: template, calculator | | | Link |
| A local detail | | | Local source |

One test question: what will the reader lose if our page is deleted and the other five remain?

**Language versions.** `overlap` doesn't work between languages. Use `numbers`, which shows numbers present in only one version.

## 3. Effect: did the article do its job

One counter isn't enough. When Google showed an AI answer, people followed an ordinary link in 8% of visits, against 15% without one, according to [Pew](https://pewresearch.org/internet/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears) for March 2025 in the United States. The queries in the groups differed, so AI doesn't account for the whole gap. But part of the benefit now happens without a click.

| Level | What to count | Where |
|---|---|---|
| Saw | Impressions, citations in AI answers, views on the platform | Search and platform tools |
| Came | Visits by language and channel | Analytics and tags |
| Acted | The main action, calls and messages too | Analytics and manual records |
| Stayed | Used the product after 30 days | Product data |
| Earned | Profit minus the cost of the article | The calculation in [Economics](BUSINESS.md) |

**Ask the person.** Add an optional free-text field to the form: "How did you hear about us?" In [a Refine Labs study](https://refinelabs.com/blog/hybrid-attribution-framework) of 620 requests, people's answers credited podcasts with 53% of revenue, and the counter with 0%. This is data from one company that sells the approach. Answers are inexact too: many write just "Google". So keep both sources side by side and don't replace one with the other.

### When a comparison isn't possible

For a small site, there will almost always be "too little data".

| The growth in action we want to notice | People needed per version | With 500 visits a week across both versions |
|---|---|---|
| From 2% to 2.5% | 13,807 | 56 weeks |
| From 2% to 4% | 1,139 | 5 weeks |

Calculated for a two-sided test, 5% error, 80% power. The `sample` command gives your own number.

1. Up to eight weeks needed: run the comparison.
2. Longer: don't change small things for the sake of an experiment. Test a large difference, such as another offer.
3. Compare groups of similar pages or whole channels, not two buttons.
4. Very few people: decide from conversations and the task test. Record "decision without statistics" and a review date.

In search, you usually can't split visitors at random: Google sees one page. Compare groups of pages before and after, and remember the season. One changed page proves nothing.

## What to show the owner once a month

Five lines per project:

1. Hours spent and actions gained, by channel.
2. Which page paid back and which didn't.
3. What we learned from readers that wasn't in the articles.
4. What we close and what we continue.
5. Which mistake reached publication and what we changed in the rules.
