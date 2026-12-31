# Fact check · 3.16

[Routes and priorities](CORE.md)

### Evidence

The register has one row for each key claim, number, promise and piece of advice. Link repeats with one ID.

| ID and place | Claim | Source and access | What is established | What can't be concluded | Decision |
|---|---|---|---|---|---|
| F1, intro | Exact phrase | Link, year, date checked, full text or abstract | Who, how many, conditions, measure, comparison | The limit | Keep, narrow, remove |

| Type of claim | Rule |
|---|---|
| Experiment | Keep the measure, sample, dose, comparison and period. Don't reduce different measures to one word |
| "Before and after" with no comparison group | Write "became", not "because of" |
| Observation | The language of association, not of cause |
| "No difference found" | This is not "no effect". Give the sample size and, if known, the size of the difference and p |
| Review | Check how many studies entered the calculation and whether their measures match |
| Practical advice | It needs a basis for the action itself. Without one, leave out the risky action. For an everyday suggestion, state the assumption, its reasoning and its limits |
| Service property | Documentation, a checked interface or the owner's words, with a date |
| Your own conclusion | Call it your own |

Choose the source to fit the question: an experiment report for a number, a review for a general conclusion, a professional guideline for treatment and safety, its documentation for a service. A bibliographic record only confirms that a work exists. A "review" label in a catalog doesn't prove a number isn't in the work: open the text. Take from an abstract only what it says. Note who paid for the study if that could affect the conclusion.

### Primary source

Every outside fact rests on the place where it was first established: the study itself, the text of the law, the official statistics, the company's own documentation or terms, the author's own post.

1. A news item, a blog, an encyclopedia, a search snippet or an AI answer only helps to find the original. Don't cite it in its place.
2. Follow the chain of links to its end. Open the original and find the exact figure or statement in it. Record the page, table or paragraph.
3. Check the date and the version. A law, a price or a term of service must be the one in force.
4. An original in another language is still the original. Cite it, and say what language it is in if the reader needs to know.
5. If the original can't be found or opened, mark the row "secondhand" and either drop the claim or say in the text who is retelling whom: "according to a summary by [who]". A main conclusion, a safety limit and anything in a [risky topic](#risky-topic) never rests on a retelling.
6. The link goes [next to the claim](WRITING.md#step-5-draft), and it leads to the original.

### When sources about the service disagree

Trust them in this order:

1. What the service does: a check in the interface, or the code.
2. What its technical description says: tool descriptions, API reference, settings.
3. The terms and the privacy policy.
4. Help pages, articles and the home page.
5. The owner's words. They explain the intent. Confirm the behavior separately.

Write the text from the highest level you could reach, and name that level in the register. If the terms are stricter than the behavior, tell the reader about the restriction. Every lower copy that says otherwise is a Q14 remark. If the behavior looks like a mistake in the service, offer the owner both ways: change the text or change the service.

Check separately every promise with "always", "never", "nothing" or "without your consent". Find what enforces it: the service itself, a setting the user can switch off, or an instruction to an AI model. Only the first supports an unconditional promise.

### When a step depends on someone else's product

Your steps may ask the reader to use another company's account, key, file or platform. Before you write them:

1. Open that company's own terms for this exact thing. A summary on another site only helps you find them.
2. Record in the register who may use it, whether it may be passed to a third party, whether the way in is officially supported, and what the reader can lose.
3. Compare this with how our service uses it. "Official" describes the thing itself, not every use of it.
4. If a step conflicts with the terms, don't recommend it. Say what the terms allow, and tell the owner, because the service may need to change too.
5. If the terms don't open, write "Not checked" and don't call the step safe or official.

Example: a platform lets each user create a personal key but forbids sharing it. "Paste your key into our service" then breaks its terms, even though the key is official.

### Risky topic

For health, money, law and safety.

1. Separate "what was observed" from "what to do".
2. Don't derive a diagnosis, safe dose, time limit or clearance from a single experiment. A reading on a watch is not permission.
3. Give the country and date of a rule. Don't extend one country's procedure to everyone. If the country is unknown, write "your country's emergency number".
4. Keep combinations of symptoms, and the difference between "still going on" and "has passed".
5. A safety limit comes before the instruction. There is no advertising next to emergency help.
6. If advice with noticeable risk remains, a qualified specialist is needed. Record who checked what. A disclaimer at the bottom doesn't fix dangerous advice.

### When the basis is weaker than the conclusion

- Keep separate IDs for a measurement and for the advice that follows from it. For the advice, record a source that deals with the action, period and audience themselves. If there is only indirect data, name the gap and update the status of Q04.
- A check that proves something only when it succeeds must say so. "It defrosts, so it is heated" is valid. "It doesn't defrost, so it isn't heated" is not, if the part can be broken. State both outcomes next to each other, and name what the reader should do when the result is negative.
- If the source describes one model, product or case, the text says so and doesn't turn it into a general rule. Write "in the example", "on most cars" or name the model. A scene from the article stays a scene in a post, not a rule.
- "Editorial opinion" explains authorship. It doesn't fill a gap in the evidence. Until a specialist decides, leave out the disputed clearance, threshold or procedure. Don't postpone fixing dangerous text to the next release.
- For each figure, note who saw the original and on which page, in which table or paragraph. If the reviewer couldn't reproduce the check, keep the first checker's result separately.
- Before giving advice, test the worst plausible case. If a dangerous condition is easily mistaken for an ordinary complaint, put the warning signs and a suitable local source before the everyday tips.
- Example: the time until a repeat test, the period of abstinence before a race and clearance after an illness are three different claims. Find a separate basis for each.
