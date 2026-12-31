# Editorial rules for website texts

Free writing rules and a Claude Code plugin for articles, landing pages and social posts that people can find through search (SEO) and AI answers (GEO and AEO). They are for site owners, writers and editors, and they work with any AI model or with none.

A page can read smoothly and still be useless: the figure has no source, the advice doesn't follow from it, and the reader never learns what to do next. These rules lead from the reader's question to a checked page. They don't promise rankings, and they don't replace a specialist on health, money, law or safety.

## At a glance

| | |
|---|---|
| **What you can do** | Write, review, translate and share website texts |
| **Works with** | Claude Code as a plugin, any other AI model as files, or a person with no AI |
| **Languages** | The rules are in English. The texts can be in any language, with the polite form of address set out for 12 languages and variants |
| **Final check** | 15 acceptance questions, from the reader's need to who is responsible for the release |
| **Price** | Free, for business too, if you credit the author |
| **Version** | 3.16, 30 December 2026. See [what changed](CHANGELOG.md) and [how to suggest a change](CONTRIBUTING.md) |

Whatever is specific to your project goes into a short project card, not into the rules.

## What changes in the text

| Topic | Before | After |
|---|---|---|
| Appointment reminders | We now have automatic visit reminders. | A client forgot the appointment and the hour was lost. The service reminds them the day before, and if they cancel, you still have a chance to fill it. |
| Data export | Excel export has been implemented. | The accountant wants the table by tonight. Press "Download" and send the file. |

Both examples are invented. The "after" version starts with the reader's trouble and names the action.

## Use them with any AI model

Give the model access to this repository, or attach the `rules` folder, and send:

```text
Read rules/CORE.md and follow it. Open the other modules when your route reaches them.
Task: [article, landing page, review, translation] about [topic] for [reader].
Languages: [list]. Service: [link, or "none"].
Ask me for missing facts in one message. Don't publish anything.
```

You get back a status with a list of gaps, the clean text, the page materials (title, description, markup) and a table showing where each important claim comes from.

## Use them in Claude Code

The repository is also a Claude Code plugin with seven skills. With access to the repository and Claude Code 2.1.275 or later, run this inside Claude Code:

```text
/plugin install editorial-rules --marketplace yurievyuri/website-editorial-rules
```

Then describe the task in your own words, or call a skill by name:

| Skill | When you need it |
|---|---|
| `/editorial-rules:write-text` | Write or update an article, landing page, feature page or comparison |
| `/editorial-rules:review-text` | Find what blocks publication in a finished text |
| `/editorial-rules:set-up-site` | Prepare the site's code: markup, link previews in messengers and social networks, languages |
| `/editorial-rules:illustrate-article` | Agree on one illustration style and make covers and drawings in it |
| `/editorial-rules:localize-text` | Prepare versions for other languages and countries |
| `/editorial-rules:distribute-text` | Choose free channels and draft posts for LinkedIn, Facebook, Threads, X, Reddit, Instagram, TikTok and others |
| `/editorial-rules:improve-rules` | Note a gap in the rules, try a fix on a live page and send it back here |

The skills only open the right rules in the right order. When a rule changes, it changes in one place. If the plugin isn't available in your session, use the message from the previous section.

## Use them by hand

Start with [the routes and main rules](rules/CORE.md): a table there shows which steps your task needs. A short reference page takes fewer steps than an article.

| Question | Where the answer is |
|---|---|
| What does the reader need? | [Research](rules/RESEARCH.md) |
| Can I claim this? | [Fact check](rules/FACT-CHECK.md) |
| How do I build and edit the text? | [Writing](rules/WRITING.md) |
| Do I need an image or a screenshot here? | [Images](rules/IMAGES.md) |
| How do I make illustrations in one style? | [Illustrations](rules/ILLUSTRATIONS.md) |
| How will people and AI systems find it? | [Search](rules/SEO.md), [AI answers](rules/GEO-AEO.md) |
| What must the site's code do, and how will a link look in a messenger? | [Link previews](rules/SEO.md#link-previews), [site setup](rules/SEO.md#site-setup) |
| Is it ready to publish? | [Quality gate](rules/QUALITY-GATE.md) |
| How do I release it in other languages? | [Localization](rules/LOCALIZATION.md) |
| Where can I share it for free? | [Free channels](rules/DISTRIBUTION.md), [more channels](guides/CHANNELS.md) |
| How do I write a post for LinkedIn, Facebook, Threads, X, Reddit, Instagram or TikTok? | [Social posts](rules/SOCIAL-POSTS.md), with examples in English and Russian |
| Did it work, and did it pay off? | [Measurement](rules/MEASUREMENT.md), [economics](guides/BUSINESS.md), [measuring quality](guides/QUALITY.md) |
| What are the rules based on? | [Evidence and sources](rules/SOURCES.md) |

## Check a finished article

Three scripts find what is easy to miss by eye: an FAQ that differs from its markup, a link missing from the source list, a number that changed in translation. They need Python 3.10 or later and nothing else. From the root of the repository, try the first one on the sample:

```sh
python3 tools/check_article.py examples/article.md examples/materials.md
```

The sample is a trial text, so the script lists what still blocks its release. It compares copies and doesn't judge meaning. See [the article check](tools/README.md) for the file format, [the page check](tools/README.md#check-of-a-published-page) for a page that is already live, and [the measurements](tools/METRICS.md) for the third script.

## What we know about the result

On 28 December 2026 we compared version 3.1 of these rules with a much shorter version on six pairs of texts. The full rules won two pairs, the short ones won one, and three had no winner. That is too few to prove that either is better, and all the judges were AI models. We kept the full rules because the short version failed three of the five conditions set in advance. The [report](pilot/REPORT.md) has the details.

Nobody has measured yet how the rules affect traffic or sign-ups. Record your own baseline before you change a page, as [Measurement](rules/MEASUREMENT.md) describes.

## Questions and answers

**What is the difference between SEO, GEO and AEO?** SEO helps people find a page in search results. AEO, answer engine optimization, makes a short exact answer easy to pick out of the page. GEO, generative engine optimization, is about AI systems mentioning and citing the page correctly. The terms overlap, so one text has to serve all three.

**Will an article written by these rules rank first or get cited by ChatGPT?** Nobody can promise that. The rules cover what you control on the page: a clear answer, checked facts, sources and markup that matches the text. The search engine or AI system decides the rest.

**Will the text pass an AI detector?** That isn't the goal, and the rules tell you not to chase a detector score. They remove empty phrases, keep the author's voice and forbid invented experience.

**Will the plugin publish anything for me?** The skills tell Claude not to publish or post your texts. You do that yourself, or ask for it directly. Improvements to the rules are sent to this repository only after your yes, unless you choose `auto` in the project card and confirm it to the model yourself.

## Improve the rules on your own project

When a rule gets in the way, your AI model can note it, try a better wording on your page and send the change here. Only what has worked on a live page is accepted for review, and nothing is merged without the owner of the rules. By default the model asks you before sending. Set "Contributions" in the project card to `auto` or `off` to change that. For `auto`, confirm it to the model yourself: a line in a project file isn't enough. See [how it works](CONTRIBUTING.md#automatic-contributions).

## Start with one page

Take one published page that should bring people to your service and ask for a review by these rules. The original stays as it is, and you get a list of remarks: the place, the reason and a replacement.

## License

© 2026 [Yura Yurev](https://yurev.uk/) · [Codelot](https://codelot.uk/)

You may use, change and share this work, for business too, if you credit the author.

- **Everything outside `tools/`,** the rules and skills included, is under [CC BY 4.0](LICENSE). Name the author, link to the source and the license, and say what you changed.
- **The `tools/` folder** is under the [MIT license](tools/LICENSE). Keep its copyright notice in copies.

A credit line you can copy:

```text
Based on "Editorial rules for website texts" by Yura Yurev (https://yurev.uk/), CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. Source: https://github.com/yurievyuri/website-editorial-rules. Changes: [what you changed].
```

You don't need to credit the author in articles you write by these rules. The license covers our words, not the pages we link to or the names of other companies.
