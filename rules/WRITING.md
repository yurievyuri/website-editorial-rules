# Writing · 3.16

[Routes and priorities](CORE.md)

### Step 4. Plan

The form depends on the task.

| Type of article | Flow |
|---|---|
| Practical guide | Result → preparation → actions → check → common mistakes |
| Research review | Conclusion and confidence → what was measured → disagreements → who it applies to → what is unknown |
| Real case | Task → starting data → method → result → limitations |
| Choosing a way | Which way suits which reader → table: result, what you hand over, risk → steps for each way, including those without our service → next step |
| Claim check | The claim → verdict → basis → boundaries |

Every **article** contains these blocks. Choose their place and size to suit the task.

| Block | What it holds | When |
|---|---|---|
| Heading and intro | The reader's task, then the answer in one or two sentences with the main caveat | Always |
| Author and dates | Only confirmed ones | On publication |
| Key points | Three to five conclusions that aren't in the intro | If the article is longer than two screens |
| Story or example | The [Story](#story) card | Always |
| Main part | Sections by task. In a product text, one step shows the service | Always |
| Images | A cover, and inside the text only [images that do a job](IMAGES.md) | Cover always, the rest if needed |
| Table | A comparison or a choice | If there are three or more cases and grounds to choose between them |
| Facts and figures | The [Facts for AI](GEO-AEO.md#facts-for-ai) card | Always |
| FAQ or another useful block | The [FAQ](#faq) and [Useful block](#useful-block) cards | Always |
| Ending | The [Ending and next step](#ending-and-next-step) card | Always |
| Sources | [Primary sources](FACT-CHECK.md#primary-source) with links | If there are external facts |

A required block may be short but not empty. If it repeats its neighbor, replace the content. If a block can be removed with no loss, it holds the wrong thing: find another example, fact or question. These blocks are optional for reference and landing pages.

**Done when** each criterion from step 2 has a place and each section has its own job.

### Step 5. Draft

1. The answer comes first. If it misleads without a caveat, the caveat sits right there.
2. A subheading names a question or a job, and the text after it answers.
3. Next to a figure stand: what was measured, in whom, compared with what, and the units. Test: someone quotes only this paragraph or table row. Does the meaning survive?
4. The condition sits next to the promise: "free up to 50 bookings", not a footnote.
5. Name the thing, not "this solution". One thing, one word across the site. Explain a new term where it first appears.
6. Put comparisons in a table, steps in a list, reasoning in prose. A table must not create precision that isn't there.
7. First show how to manage alone. Then the same step in the service: action, result, limitation, link.
8. Write important things as text, not only in an image or a PDF.
9. A figure, a quote or a claim taken from elsewhere carries its link right there, on words that name the source, not on "here". The link leads to the [primary source](FACT-CHECK.md#primary-source). The Sources block repeats every such link and doesn't replace them. In a social post, name the source and put the link where the network's rules allow.

For each required block, the editor records one loss if it were removed: the reader misses a condition, chooses wrongly or can't complete a step. If there is no loss, find a richer example or combine functions in one clearly marked fragment. Don't invent material to meet the requirement. If a required function stays open, mark it in Q10.

### Writing with an AI model

Don't ask for a finished, styled article in one go. Split the work.

1. **Meaning.** Give the model the reader's task, the facts, the story and the plan, and ask for a draft that is complete and correct. Keep lists of unwanted phrases out of this request: the [Living text](#living-text) card is for editing. Naming a word can bring it in, and a ban can make the answer shorter and poorer.
2. **Voice.** In a separate pass, give a sample of the voice wanted, from the project card. Ask for its rhythm and choice of words, without its sentences and facts. Expect a likeness, not a copy, above all in informal writing.
3. **Meaning again.** Compare the rewrite with the draft: facts, numbers, conditions, doubts and the author's position. A model can change meaning even when asked only to fix grammar. For numbers, use the [`numbers` command](../tools/METRICS.md).
4. **A person.** Whoever answers for the text reads the result and changes what only they know is off: an image that went too far, a phrase nobody in this trade says.

**Minimum for a voice pass.** Whoever runs the voice pass (point 2) reads in full, not from a summary: [Living text](#living-text), [Humor](#humor), [Story](#story), the [language card](LOCALIZATION.md#language-cards) and the project card's tone and form of address. They record what they read and what they skipped. A pass done from a retelling of the rules is noted as such in Q10.

A service that promises to "humanize" text is not a pass. It rewrites heavily and brings its own habits.

### Step 7. Editing

The first draft is never the result. It is usually much weaker than it looks to its author: a fact nobody opened, a title nobody searches for, pages of smooth filler. Every new text goes through all the passes below before anyone sees it as more than a draft.

Fix one thing per pass. Leave good paragraphs alone. After each pass, note in the editor's appendix what was checked, what was found and what changed. "Nothing found" counts only with the list of what was checked.

1. **Evidence.** Open every source again, don't check from memory. Check that each link leads to the primary source and sits next to its claim. Check numbers, units and conditions against the register. Find leaps from a measurement to a promise and from an observation to advice.
2. **Impression.** Read only the H1, intro, tables and ending. Are they no stronger than the evidence?
3. **Emptiness.** Name in a few words what each paragraph gives the reader: a fact, an example, a step, a choice or a warning. Nothing to name: cut it or find what it lacks. Remove repeats and phrases that would suit any company. Keep repetition that protects safety.
4. **Precision.** Replace "quickly", "conveniently" and "more" with a time, number or action. If a decision depends on a deadline, say from which event to which moment it runs. Show how long each stage takes. If the upper limit is unknown, don't promise that the reader will make it. Check that every piece of advice agrees with the answer. Then find every word that makes a claim stronger than its source: *always, never, only, certainly, the safest, the best, enough, just*, and their equivalents in the page's language. Keep it only if the source says it with the same strength. Otherwise use the source's own degree: "usually", "in most cars", "one of two ways". The [`tells` command](../tools/METRICS.md) lists such words in Italian and English with their lines. Whether one stays is the editor's decision.
5. **Style.** The [Living text](#living-text) card, the language card and the [`tells` command](../tools/METRICS.md). After a rewrite, compare the meaning with the text before it.
6. **Reader.** Read the text as a person who came from search with the task and knows nothing about the service. Is the answer at the top? Can they do or decide what step 2 promised? Where would they give up?
7. **Search and AI systems.** Go through [Search](SEO.md) and the [answer check](GEO-AEO.md): query and title, description, H1, links, markup, link preview, facts that survive being quoted alone.
8. **Page.** Images, the table on a phone, buttons and links, on the page or its preview. If there is no page yet, list this as not checked.
9. **Copies.** Update a corrected claim everywhere: key points, tables, facts, FAQ, description, captions, structured data.

A change made in a late pass can break an earlier one. Run the passes it touches again, on the changed places.

### Story

Take the first one available: a client's case with consent, an anonymized support letter, a public case or forum, an invented scenario.

- One person or one situation, a moment, what went wrong, what it cost. Two to five sentences.
- The story shows the obstacle or choice the article is about. Test: which decision will the reader understand less well without it? No answer: take another story.
- An invented scenario begins with "Imagine". Its figures are called hypothetical. It is not a testimonial.
- An invented person has a name natural for the page's language. Other languages get [their own names](LOCALIZATION.md#names-in-stories-and-examples).
- Keep a site-wide list of invented names and jokes already used, by language. A new story takes a name and a joke that aren't on it. A character may come back in another article only on purpose, and the text says it is the same invented person.
- Return to the character at the end only if their decision has changed.
- In a research review, two or three sentences about real contradictory cases are enough.

> **Opening.** Imagine a hairdresser who works alone. At ten on Saturday morning she is waiting for a client who isn't there. At half past ten a reply arrives: "Oh, was that today?" The hour is gone, although other people wanted that Saturday.
>
> **Ending.** Now the service writes to the client the day before and asks them to confirm. Some will still cancel, but the hairdresser will know on Friday.

### Holding attention

1. Early on, say what the reader stands to lose or gain, if it is true and the sources support it. Worry, hope and excitement about something real keep people reading. Don't invent urgency, and don't frighten in a [risky topic](FACT-CHECK.md#risky-topic).
2. Use familiar, concrete words: the thing, the person, the action.
3. Keep the answer at the top. Hold interest with the story, the next obstacle and the choice, not by hiding the answer.

### FAQ

1. Take questions from support, site search, search suggestions and open discussions. Record the source of each.
2. A question of your own is fine if it changes a decision. Mark it "editorial" in the appendix and don't call it frequent in the text.
3. Keep three to seven. Remove anything a section already answers.
4. The question uses the reader's words and names the topic. The answer takes one to four sentences: the point, the condition, the basis.
5. Move a long answer into a section.

| Weak | Good |
|---|---|
| Why choose our service? It offers a wide range of features. | Can reminders be sent automatically? Yes. Enter the time of the visit and the service sends a message [period] before it. Works in [channels]. |

If you don't have three questions, use another useful block.

### Useful block

| Block | When it fits | How it leads to the service, if the feature exists |
|---|---|---|
| FAQ | Special cases remain | One answer shows the solution in the service |
| Checklist | Nothing must be forgotten | The same items can be kept in the service |
| Template | Something has to be written or filled in | Opens already filled in |
| Calculator | The reader needs their own figure | The result can be saved |
| Choice table | They are comparing options | It says who the service suits |
| Mistake review | They tried and it failed | It shows which mistake the service prevents |

### Ending and next step

Apply the points about buttons and sign-up in product mode. In an editorial or trial text, an action the reader can take alone is enough.

1. What the person can already do, what is left, and an action with its result.
2. Next to the button: how long it takes, whether a card is needed, how to cancel.
3. A fallback step without sign-up, clearly quieter than the button.
4. Signing up gives something new: save, get a reminder, continue. The answer promised in the heading is not hidden behind it.
5. The page after the button continues the same task.
6. No false timers, no "two places left", no pop-ups before the benefit.

If the service isn't confirmed, the ending leads to an action the reader can take alone, and the place for the future step is described in the editor's appendix.

| Weak | Good |
|---|---|
| Try our innovative service today! | Your reminder text is ready. What's left is sending it to every client on time. [Turn on reminders] Takes [time], card [needed or not needed]. |
| Sign up | Save my template |

### Living text

For any language. Change only what gets in the way of reading.

| What you found | What to do |
|---|---|
| A run-up: "in today's world", "it is important to note" | Start with the thought |
| "It's not just X, it's Y" | Say directly what it is |
| "Plays a key role", "opens up opportunities" | Write what changes |
| "Studies show" | Who, how many, what was measured, a link |
| Three words for effect: "fast, easy, reliable" | One property that can be checked |
| The conclusion retells the opening | The next step, or nothing |
| "Sending is carried out" | "The service sends" |
| A sentence inside a sentence | Two sentences |
| A rare word | The word people say |
| A striking image instead of a number: "you'll pay the full price" | A number or a direct description |
| An action turned into a noun: "the implementation of reminders allows" | A verb: "the service reminds" |
| A tail that says what it all means: "..., highlighting its value" | A full stop. A fact in the next sentence, if there is one |
| A thing that acts like a person: "the solution understands your needs" | Who does what. A program that really acts, such as an assistant that reads your data, may be its subject |
| "Serves as", "represents", "boasts" | "Is", "has" |
| "Not only... but also", "key", "essential", "especially", "in short", again and again | Keep the one that carries meaning |
| A closing paragraph about importance, challenges and prospects | The next step, or nothing |
| Bold everywhere, each list item opening with a bold label | Bold only what must not be missed, and the names of buttons and menus in instructions |
| Leftovers of the chat: "Certainly, here is", citation codes, `utm_source=chatgpt.com` | Delete, then check the whole text and every link |

These are examples of habits, not a list of banned words. Such habits change from one model generation to the next, and most of them were measured in English. In another language, look for the same habit in its own words.

**Rhythm.** Read the text aloud. If sentences of the same shape bury the point, change the pace. A row of equally short sentences reads as machine-made too. Keep a repeat that works, as in a comparison: "Same file. Same branch. Different result." There is no length limit: a long sentence is fine if it is clear the first time. It usually helps to start with the known and end with the new, but lead with the result when the reader needs it first.

> **Flat.** Clients forget appointments. This is normal. A week holds a hundred other things. A reminder can help. It doesn't help if their plans have changed.
>
> **Alive.** Clients forget appointments, and that's normal: a week holds a hundred other things. A reminder can help, unless their plans have changed.

Both versions say the same. Only the rhythm differs.

Join thoughts with ordinary words: "but", "so", "because". A row of separate statements sounds like a manual.

Keep the author's voice. Don't add mistakes, slang or personal experience to seem human. Don't aim for a score in an AI detector.

### Humor

Articles and posts may be funny, and now and then a little cynical, if that makes them livelier and more human. A text without a joke is fine too.

**No jokes** where the reader needs a strictly professional tone: contracts and terms, medicine, law, finance, safety instructions, news of a failure. The same goes for replies to complaints, for other people's debts, dismissals and tragedies, and for politics.

1. **The target** is the situation, habits, advertising promises, the way the trade works, or ourselves. Never the reader, a client, a competitor, a nation, a profession or a person in trouble.
2. **The joke grows out of the topic.** An unrelated meme leads away from the thought.
3. **Facts are said straight:** a figure, price, condition or promise carries no irony. An exaggeration is obvious at once.
4. **Usefulness follows cynicism.** A text that only grumbles isn't published. Check that the joke doesn't reproach the reader you are helping: "if you'd also like the client to turn up" does.
5. **Take the joke out.** If the meaning went with it, the text isn't ready. If you doubt that it's funny, leave it out.
6. **How much:** one joke per post, one or two per article.
7. **Another language** gets the joke rewritten so it's funny there, a new one or none. Don't translate it word for word.
8. **Near a warning.** In a guide that carries a safety or money warning, the warning comes first and is said straight. A joke never stands in its place or right before it, and never makes a risky step sound easy or optional. Put the joke after the warning, or leave it out.

In an article, a joke fits the story, an example or a transition. Titles, headings, the description, the first answer, tables, the facts for AI, the FAQ, prices and the call to action stay straight: people and AI systems quote them on their own, and a joke there can pass for a fact.

| Wrong | Right |
|---|---|
| Clients forgot everything again, what can you expect from them 😂 | The chair, at least, was on time. |
| Our competitors still use fax machines, lol | Your reminder says "Delivered". Booking software people, us included, call that a success and go to lunch. "Delivered" isn't "coming", though. |

## Other pages

| Page | Order of blocks |
|---|---|
| Landing page | Situation, result, how it works in two or three steps, proof, terms and price, answers to worries, one action |
| Feature page | Task, fact card, example, limitations, one action |
| Comparison | Who each option suits, table, discussion, how we compared, date, one action |
| Reference page | Exact answer, condition, exception, steps or table, date, next step |

**Landing page.** Before drafting, answer: what the person is tired of now, what will change, what they fear, why it's easier to change nothing. Mention a guarantee or free period only if there is one.

**Feature fact card.** Task · what it does · who it suits · plan, countries, limits · what it doesn't do · date checked.

**Comparison.** The criteria matter to the buyer and are not chosen to favor us. Take facts about competitors from their official pages, with a link and date. Say that one option is ours, and when another is better. Describe your own measurement. Check the comparative advertising rules in the site's country.

**Pages a service needs.** Price, who it won't suit and what can go wrong, comparisons, reviews, options for a specific case. A page of its own is justified if there is something to say. Don't create a page for every wording of a query. Facts match on every page.

## Catching the easy mistake

If a page changes right after a daily check, almost a day will pass before the next one. Even an email sent the instant a change is detected won't tell the reader within an hour. If you suggest checking the page by hand, say plainly that this is a separate action for the reader.

When a number could wrongly be carried over to another situation, pick a specific decision the reader faces. State the plausible wrong conclusion and show which condition of the task has changed. Explain what data an answer would need. Keep the number and its limit in one paragraph. Don't put the false forecast in a heading or metadata.

Example: a study measures how long cyclists last at a fixed power, 203 seconds in one condition and 181 in another. The 22-second gap doesn't say how much slower someone will ride a fixed distance. In a shop, the same mistake is turning an average delivery time into a promised date without checking region and stock.
