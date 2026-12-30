# Editor's appendix · example

This pair of files shows the format that [`check_article.py`](../tools/README.md) reads. The article is a trial text and must not be published.

## Status

**For review.** Mode: trial text. Do not publish.

## Metadata

| Field | Value |
|---|---|
| H1 | How often should you check a web page for changes? |
| Title | How often to check a web page for changes |
| Description | Choose daily, weekly or monthly checks by counting how long you can wait and how long you need to act. |

## Claim register

| ID and place | Claim | Source and access | What is established | What can't be concluded | Decision |
|---|---|---|---|---|---|
| F1, service | Checks daily, weekly or monthly | Home page, 28 December 2026 | The available intervals | When exactly a check runs | Keep |
| F2, service | Pages behind a login aren't supported | Home page, 28 December 2026 | The current limitation | That it will stay | Keep |
| F3, facts | A new date counts as a change, an image doesn't | Home page, 28 December 2026 | How text is compared | How often false alerts occur | Keep |
| F4, facts | AI translations don't replace the official text | Terms, section 4, 28 December 2026 | The service's own warning | How often errors occur | Keep |
| F5, table | Longest gap: 24 hours, 7 days, 31 days | Our calculation from F1 | The gap if checks run on time | When the email arrives | Keep |
| F6, table | Ask the publisher about alerts | None [Q04:OPEN] | Nothing | That publishers offer alerts | Find a source or remove |

## Structured data

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Article",
      "headline": "How often should you check a web page for changes?",
      "description": "Choose daily, weekly or monthly checks by counting how long you can wait and how long you need to act.",
      "inLanguage": "en",
      "citation": [
        {
          "@type": "CreativeWork",
          "name": "Novella, home page",
          "url": "https://novella.observer/en"
        },
        {
          "@type": "CreativeWork",
          "name": "Novella, terms of service",
          "url": "https://novella.observer/en/terms"
        }
      ]
    },
    {
      "@type": "FAQPage",
      "inLanguage": "en",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "Will an instant email tell me about a change at once?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "No. The email is sent after the change is detected, and detection happens at the next check. With daily checks, that can be almost a day later."
          }
        },
        {
          "@type": "Question",
          "name": "Can I find out what the page said before I started?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Don't count on it. Novella keeps versions saved since monitoring began. Save your own copy today."
          }
        },
        {
          "@type": "Question",
          "name": "Does a monthly check work for a 30-day limit?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Not always. From 1 July to 1 August is 31 days. For a strict 30-day limit, check weekly."
          }
        }
      ]
    }
  ]
}
```

## Acceptance

| ID | Status | Place and evidence | What remains | Blocks release |
|---|---|---|---|---|
| Q01 | Yes | The table and Marta's calculation let the reader choose an interval |  | No |
| Q02 | Yes | The manual method works without a service |  | No |
| Q03 | Not checked | The format follows a "how often" question | Look at pages that already answer it | Yes |
| Q04 | No | The advice to ask the publisher about alerts has no source, see F6 | Find a source or remove the advice | Yes |
| Q05 | Yes | Gaps are called the longest wait between checks, not a delivery time |  | No |
| Q06 | Yes | The gap excludes reading and acting, and an hour is ruled out |  | No |
| Q07 | Yes | The story is marked as invented. FAQ questions are editorial |  | No |
| Q08 | Not checked | No health, money or safety advice found | A person confirms the risk level in the review card | Yes |
| Q09 | Yes | Each fact names Novella, the source and the date |  | No |
| Q10 | Not checked | Each block adds a choice, a method, a limitation or an answer, but the editing passes weren't recorded | Make the passes of step 7 and note each | Yes |
| Q11 | Not checked | The feature and limitations come from the site, the price isn't listed | The owner confirms the terms | Yes |
| Q12 | No | Title, H1 and description are ready | Address, image, author and dates | Yes |
| Q13 | Not checked | JSON syntax and the match with the text | Run the external validators | Yes |
| Q14 | Not checked | Numbers in the text and the FAQ agree | Compare with the terms and help pages | Yes |
| Q15 | Not checked | A model wrote the text | A person reviews it and a responsible person is named | Yes |
