# Changelog

The rules have a version such as 3.1. The plugin adds a third number, which grows with each release: 3.1.2 is the second set of fixes to rules 3.1. Install or update the plugin to get the newest one.

## 3.16.0 · 30 December 2026

- Writing: new section [Writing with an AI model](rules/WRITING.md#writing-with-an-ai-model): meaning first, voice in a separate pass, meaning checked again, a person last. No "humanizer" services.
- Writing: the Emptiness pass now asks what each paragraph gives the reader. New rows in [Living text](rules/WRITING.md#living-text): nouns for verbs, participle tails, things acting like people, formatting and chat leftovers. A row of equally short sentences counts too.
- Writing: new section [Holding attention](rules/WRITING.md#holding-attention). Titles use plain words.
- Tools: `content_metrics.py tells` reports chat leftovers, bold habits and sentence pace.
- Tried on one published English page on 30 December 2026. Two rows were narrowed after it. The research is mostly on English texts.

## 3.15.0 · 30 December 2026

- Localization: new section [Public services and emergency numbers](rules/LOCALIZATION.md#public-services-and-emergency-numbers). Official services, numbers and laws are found again for each country, from its own official source. An unconfirmed number in a safety instruction stops that version.

## 3.14.0 · 30 December 2026

- Localization: new section [Names in stories and examples](rules/LOCALIZATION.md#names-in-stories-and-examples). Invented people get a local name in each language, and the grammar around it is rewritten. Real names stay.

## 3.13.0 · 30 December 2026

- Review: new section [Review rounds](rules/QUALITY-GATE.md#review-rounds). Another round is needed only while the last one found a serious remark. After a third such round the text is rewritten or handed over as a draft. An independent reviewer is optional. Before, the rules only said to hand over after two rounds.

## 3.12.0 · 30 December 2026

- Sources: new section [Primary source](rules/FACT-CHECK.md#primary-source). A news item, a blog, a snippet or an AI answer only helps to find the original. A link now stands next to its claim, and the Sources list at the end repeats it. Before, only some cases required the original, and a list at the end was enough.
- Writing: the first draft is never the result. [Editing](rules/WRITING.md#step-7-editing) now has nine passes, with three new ones for the reader, search and AI systems, and the page itself. Each is noted in the editor's appendix, and until they are done the text stays a draft.
- Q04 and Q10 and the `write-text` and `review-text` skills follow.

## 3.11.0 · 30 December 2026

- Search: new section [AI training in robots.txt](rules/SEO.md#ai-training-in-robotstxt). A ban on Google-Extended can also cost visits from the Gemini app, and the new shared training ban will have the same price. Before, the rules only told the owner to decide.
- Search: new section [Optional formats](rules/SEO.md#optional-formats): a Markdown copy of an article, article cards in Bluesky and the author's name in Mastodon. Each has a condition, and none is required.
- Sources: what logs and experiments say about llms.txt and Markdown copies.

## 3.10.0 · 30 December 2026

- Search: new section [Link previews](rules/SEO.md#link-previews). The site's code sets the tags for messengers and social networks on every public page and in every language. One image of 1200 × 630 px, what private pages show, and how to check the live card. Before, the rules only listed four tags.
- New skill `set-up-site` for work on a site's code, even when no text is written.
- The page check now reports missing or wrong preview tags.
- Sources: what WhatsApp, Facebook, LinkedIn, X and Apple say about previews.

## 3.9.0 · 29 December 2026

After an independent review of 3.6 to 3.8 by GPT.

- Contributions: a project file can no longer switch on `auto` by itself, the owner confirms it. A contribution is one commit on top of the current public `main`, checked in full before each push. Issues need their own permission. `off` and refusals are defined for every step. The templates no longer ask for private evidence.
- Illustrations: a clear first round for choosing a style. Who holds the rights, how to credit CC BY and BY-SA, which sites may be searched by a program, and what may be uploaded to a generator. A check of the mark inside the file and of what the picture says about real things.
- Images: marks on screens that change between steps, and a copy without personal data. The cover is no longer caught by the rule about removing images. The image check now includes the illustration check.
- Sources: corrected wording on the EU law and on two studies.

## 3.8.0 · 29 December 2026

- New module [Illustrations](rules/ILLUSTRATIONS.md): how to agree on one style with the owner and record it, find the idea of a picture in the article, choose between code, ready artwork and an image generator, check how people and objects are drawn, and which source photos may be reworked. Vector drawings are for the interface, images with light and texture are for articles.
- Lists of ready sets with their licenses: eight for the interface and four museum collections for articles.
- New skill `illustrate-article`. The project card has a new field, "Illustrations", with a link to the style file.
- Sources: what the law, photo sites and studies say about reworked photos and AI pictures.

## 3.7.0 · 29 December 2026

- Images: a screenshot now marks the part the text is about. New section [Marks on a screenshot](rules/IMAGES.md#marks-on-a-screenshot): which mark to use, how many, and how the text and the marks work together. Before, the rule only limited a screenshot to one mark.
- Sources: what studies and style guides say about marks.

## 3.6.0 · 29 December 2026

- Contributions: a project that uses the rules can send improvements back automatically. A new or changed rule must first work on a published page. The project card has a new field, "Contributions": `off`, `ask` (the default) or `auto`.
- New skill `improve-rules`, and templates for pull requests and issues.
- The owner raises the version at release, not the contributor.

## 3.5.1 · 29 December 2026

The rules themselves haven't changed.

- README: the first paragraph says what the project is and who it is for. New sections "At a glance" and "Questions and answers".
- Plugin: clearer descriptions and keywords, and an icon.

## 3.5.0 · 29 December 2026

Changes after two rounds of independent review by GPT.

- Social posts: what to do with all copies when a fact changes. The post check accepts "Not applicable" and a post without a link, and now covers community rules, Q14, Q15 and whether the advice is safe to follow as written.
- Free channels: one rule for platform rules that don't open. A post may have no link if the reason is recorded.
- The advice "remind them the day before" is gone: it came too late where free cancellation ends earlier.
- Writing: the rhythm rule no longer counts similar sentences, and its example changes only the rhythm. A joke doesn't reproach the reader.
- New sample posts: the Russian and English versions are written separately.
- Sources: exact measures and audiences in the studies, and the current link limits on Facebook.

## 3.4.0 · 29 December 2026

- New module [Social posts](rules/SOCIAL-POSTS.md): how to write for LinkedIn, Facebook, Threads, X and Reddit, with examples in English and Russian and a check before posting.
- Writing: [humor](rules/WRITING.md#humor) and light cynicism are welcome in posts and articles, with limits on the target, the place and the topic. The rhythm rule now asks you to read the text aloud.
- Quality gate: Q10 also checks jokes.

## 3.3.0 · 29 December 2026

- New module [Images and screenshots](rules/IMAGES.md): when an image is needed, where it goes, how to take a screenshot, what search and AI systems need, rights and AI images.
- Every article has a cover. Images inside the text are added only when they do a job.
- Quality gate: Q12 uses the new image check.

## 3.2.0 · 28 December 2026

- Localization: the reader is addressed politely by default, with the right form and an example for 12 languages and variants. Polish uses Państwo or a sentence with no address, not "wy".
- Quality gate: Q12 also checks that one form of address is used everywhere.

## 3.1.3 · 28 December 2026

- Added this changelog, a [guide for changes](CONTRIBUTING.md) and an automatic run of the tests on every pull request.
- Added the author, repository address and keywords to the plugin description.
- Added licenses: CC BY 4.0 for the texts and skills, MIT for `tools/`.

## 3.1.2 · 28 December 2026

- Fact check: before a step uses another company's product, open that company's own terms.
- Research: don't build a story on a deleted post.
- Writing: a new plan for articles that help the reader choose a way.
- Article check: links to your own site may stay out of the source list with `--own-site`.

## 3.1.1 · 28 December 2026

- Quality gate: how to review a page that is already published, with an order of urgency.
- Fact check: which source to trust when sources about the service disagree.
- New script `check_page.py` for saved HTML pages.

## 3.1.0 · 28 December 2026

- The rules are in English and split into modules. This is the first public version, so earlier drafts aren't included.
- Four Claude skills: write, review, localize and distribute.
- Scripts for checking articles and numbers.
- A comparison of the full and short rules. The full ones stay.
