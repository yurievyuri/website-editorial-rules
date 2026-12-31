# Quality gate · 3.16

[Routes and priorities](CORE.md)

### Step 8. Acceptance

Fill in a row for each question: **ID | Yes, No, Not checked or Not applicable | Place and evidence | What remains | Does it block release**. "Yes" without evidence means "Not checked". A blanket "yes to the rest" is not accepted. Don't hide the unknown behind "Not applicable".

| ID | What to check | For what |
|---|---|---|
| Q01 | Where is each reader criterion met? | everything |
| Q02 | What does the person get without signing up? | articles |
| Q03 | What justifies the format, the absence of a duplicate and your own contribution? | articles |
| Q04 | Are figures, promises and advice tied to checked [primary sources](FACT-CHECK.md#primary-source), with the link next to the claim? | everything |
| Q05 | Do the audience, measure, period and strength of conclusion match the evidence? | everything |
| Q06 | Are contradictions, uncertainty and the risk of misuse shown? | articles |
| Q07 | Are the origin of stories and questions, rights and anonymity confirmed? | articles |
| Q08 | Are risky advice, the country and the required review checked? | risky topics |
| Q09 | Does the meaning survive when the intro, table or facts are taken separately? | everything |
| Q10 | Have all the [editing passes](WRITING.md#step-7-editing) been made and noted? What does each block add? Are repeats and clichés gone? Do jokes follow the [humor rules](WRITING.md#humor)? | articles |
| Q11 | Are the feature, limitations, action address, starting conditions and the price, or a way to learn it, confirmed? Give a response time only if confirmed. | product texts |
| Q12 | Are metadata, [link previews](SEO.md#link-previews), links, [images](IMAGES.md#image-check) and language versions ready? Is the reader addressed in one form, polite unless the owner chose otherwise? | everything |
| Q13 | Does the markup match the text, and which checks passed? | everything with markup |
| Q14 | Do all copies agree, including other languages, [published and scheduled posts](SOCIAL-POSTS.md#when-a-fact-changes) and the product description on the home page, in the terms, help and sign-up page? | everything |
| Q15 | What consequences are possible, who reviewed the text and who is responsible for release? | everything is screened |

A check by the same model remains a **self-check**, however many passes there are.

### Review rounds

An independent reviewer, a person or another model in a fresh session that hasn't seen the drafting, is required for a [risky topic](FACT-CHECK.md#risky-topic) and for any text whose advice a reader can follow step by step. For other texts it is optional. The [editing passes](WRITING.md#step-7-editing) are never optional. The reviewer opens the sources before reading the author's verification tables. Until a required review is done, the status stays "For review". Where [Q15](#q15-responsibility) or Q08 asks for a person, that still holds.

If you can choose a person, take one who often writes with AI: such readers notice machine text far better than others.

A round is one check of the whole text and the fixes after it. Without an independent reviewer, run it in a fresh session that hasn't seen the drafting, if you can. It is still a self-check.

1. Give the reviewer the text, sources and criteria without your own ratings. Ask them to find the strongest unsupported claim and a case where the advice does harm.
2. A remark is serious if it changes the meaning, misleads, can do harm or stops the reader. A matter of taste is not serious.
3. No serious remarks: stop. Fix the small ones without another round.
4. Serious remarks: fix them and run another round with a fresh reviewer or session.
5. If the third round still finds serious remarks, the trouble is in the topic or the sources. Rewrite the text, or hand it over as a draft with a list of open questions. Don't keep patching.

### Step 9. Handover

| Status | When |
|---|---|
| Draft | The [editing passes](WRITING.md#step-7-editing) aren't done, or there are errors or gaps that change the answer |
| For review | The text is complete and awaits review, confirmation of the service or the owner's data |
| Ready to publish | No critical remarks or placeholders. What can only be checked after publication is listed separately |

These stop publication: dangerous advice, a wrong main conclusion, an invented source, disclosure of personal data, an unconfirmed promise, a product text with no step into the service.

Hand over in this order:

1. Status, mode, list of gaps and questions to the owner.
2. Clean text for the reader.
3. Title, H1, description, address, links, images, markup.
4. Editor's appendix: need, pages viewed, sources of questions, register, Q01–Q15, who checked.
5. For a planned publication, a distribution plan based on [Free channels](DISTRIBUTION.md): one or two platforms and the permitted format for each. If AI text is banned, leave only the platform's rules.
6. If the owner doesn't read the page's language, add a retelling in their language that keeps the conditions, the jokes and the rhythm, marked as a retelling. The claim register goes as its own file: claim, place, source, quote, date opened.

The owner publishes, or someone they have directly instructed.

If a rule failed or was missing along the way, note it once, here, as [Automatic contributions](../CONTRIBUTING.md#automatic-contributions) describes. This doesn't delay the text.

### Setting statuses

- For a short reference page, Q01, Q04, Q05, Q09, Q12, Q14 and every relevant conditional check are required. Risk brings in Q08 whatever the length. For a product add Q11, for markup Q13. For a story or an external quote, check Q07 in any format.
- Q04. "Yes" is possible if every significant claim and piece of advice has a suitable basis. One piece of advice without a basis is enough for "No". If a source can't be reached yet, set "Not checked".
- Q05. Compare the strength of the conclusion with each source. A link and numbers in a table don't by themselves give "Yes".
- Q11. In an agreed trial text without a product, set "Not applicable". A change of mode requires a new check. Trial material never receives the ready status.
- Q13. Separate the syntax check, the match with visible text and external validation. Q14 requires a check of meaning in all copies, other languages included. The same mistake in every version is still a mistake.
- For each "No" or "Not checked", name who will fix it and how it affects release. The ban on publication lasts until every critical remark is cleared.

### Repeatable check

For articles in the supported format, run the [check of the file pair](../tools/README.md). Put the marker `[Q04:OPEN]` in row F of any unsupported advice. When you find a basis, record it and check again that it applies before removing the marker. When you edit the FAQ, rebuild the markup from the visible answers. The ordinary check compares copies. The `--release` mode also reads the release status.

### Q15. Responsibility

Check promises, examples, buttons, default settings and default actions. Ask what a person could lose by following the instruction literally. Consider health, money, law, the environment, public issues, safety, privacy, access to data and irreversible operations.

If there is a risk, record "Reviewed by: Name; Responsible: Name; date, version, scope of review". Release is blocked until a person has really reviewed the text. For a safe case, "Not applicable" with an explanation is allowed. The owner may be the person responsible for release. If nobody is assigned yet, write "Reviewed by: not assigned; Responsible: not assigned; who will assign: [name]". The row is "Not checked" and blocks release. Check the Q08 requirement for a specialist separately. Q15 is an editorial check. Whether a law applies is established separately for the country and purpose of publication.

### Release conditions

Any "No" or "Not checked" in an applicable row stops release, whatever the last column says. Move observations available only after publication into a separate plan. Pass the [review card](../tools/README.md#check-before-release) from a trusted source. For exceptions to Q08 and Q15 with risk=false, record "Checked: scope of check; Reason: specific explanation". With risk=true both are required.

### The version the editor checked

"Not applicable" can't be chosen for Q01, Q04, Q05, Q09, Q12 and Q14. If there is markup, Q13 is required too. For any permitted exception, write "Checked: subject; Reason: basis". Q08 and Q15 also need risk=false from the trusted card.

Before release, tie the card to the article and appendix with [--fingerprints](../tools/README.md#check-of-a-specific-version). A change to either file requires a new review. Don't put the checksums inside the files being checked.

### Review of a published page

**1. Capture the page.** Work from the source HTML, not a retelling or a search snippet. Save it with the date and collect:

- the visible text, title, description, H1, canonical, hreflang, preview tags and JSON-LD
- every language version, or a list of those you didn't open
- the service pages that repeat the same claims: setup, safety, price, terms, home page
- the external sources behind the main claims, and the terms of [other companies the steps depend on](FACT-CHECK.md#when-a-step-depends-on-someone-elses-product)

Run the [page check](../tools/README.md#check-of-a-published-page). If the site doesn't open, say so and stop at what you could read.

**2. Compare.** Start with promises about consent, price, access to data and risk. Check them against the other service pages and the behavior of the service, in the order from [When sources about the service disagree](FACT-CHECK.md#when-sources-about-the-service-disagree).

**3. Set the urgency.** The page is already live, so the owner needs an order of work. This doesn't change the release rule: a corrected version still passes every applicable question.

| Urgency | When |
|---|---|
| Take down or fix today | Dangerous advice, personal data, an invented source |
| Fix first | A wrong main conclusion, an unconfirmed promise, a hidden risk or price condition |
| Improve later | Structure, repeats, missing blocks, markup and links that don't mislead |

**4. Report** in the owner's language, with replacements in the language of the page:

1. The verdict and the main reason in one or two sentences. The address, date and version checked.
2. Urgent remarks. Each has a place, the current words, the reason with a source, and a finished replacement.
3. Improvements in a table: place, problem, action.
4. What works and should stay.
5. Q01–Q15: answer and basis.
6. What wasn't checked and why.
