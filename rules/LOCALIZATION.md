# Localization · 3.16

[Routes and priorities](CORE.md)

## Shared and local data

| Level | What to keep | Example |
|---|---|---|
| Global | ID, version, measurement, limit of the conclusion, primary source | F1 v1: time to exhaustion in a specific experiment |
| Regional | Country, jurisdiction, date, person responsible, local source | GB-F11: how to contact the NHS, valid in the stated region |
| Language | Query, register, terminology, units and editor | de-CH: the form of address used on the site and local spelling |

Keep a dependency map next to each version. The example below is hypothetical.

| ID | Claim version | Market and language | Where it repeats | Derived values | Check |
|---|---|---|---|---|---|
| F1 | 1 | ES / es-ES | Intro, table, FAQ, JSON-LD | 203 − 181 = 22 s | Needed |
| F1 | 1 | BR / pt-BR | Table, caption, post | 22 / 203 ≈ 10.8% | Needed |

When a claim changes, raise its version, find every row with that ID, mark them "Check needed" and reopen Q14 for those materials. Don't release affected versions with a critical error. In published ones, fix or remove the dangerous fragment at once. After checking each place, record the version, date and checker. Any edit affects every version with that ID, whatever the language or channel, scheduled [posts](SOCIAL-POSTS.md#when-a-fact-changes) included. For example, the general es version also depends on the Mexican price if it mentions it. Recalculate all derived values.

Conditions that repeat across pages, such as the right of withdrawal, return costs and the legal guarantee, get one approved wording per language with its claim ID and source. Pages and posts use it word for word, or shorten it without dropping a condition. When the wording changes, follow [When a fact changes](SOCIAL-POSTS.md#when-a-fact-changes) for every copy.

## Without a native speaker

Compare terms and typical questions with two independently written local texts. Check the form of address, dates, numbers, currency, units and local availability of the product. Separately, retell the key limitations in your working language and compare them with the register. Record what changed from the main version and why. For Japanese, check the level of politeness and local writing of names. For German, check the variety of the language and the form of address. For Spanish, check the country, vocabulary and form of address. Note that no native speaker was involved. A check of meaning doesn't replace specialist review.

### Priority markets

| Group | Language and market | hreflang code | What to watch |
|---|---|---|---|
| 1 | English, general | `en` | One spelling standard. Separate US and UK versions if prices or laws differ |
| 1 | Spanish, Latin America | `es` | Neutral: usted and ustedes, computadora, celular. Each country has its own prices and laws |
| 1 | Spanish, Spain | `es-ES` | ordenador, móvil, and vosotros if the site is informal. A text for Mexico looks foreign here, and the other way round |
| 1 | Portuguese, Brazil | `pt-BR` | A site language of its own: the Spanish version doesn't replace it. Address with você |
| 1 | German | `de` | Sie by default. Check Austria and Switzerland |
| 1 | French | `fr` | vous by default. Check Belgium, Switzerland and Canada |
| 1 | Italian | `it` | Lei by default |
| 2 | Polish, Dutch, Romanian, Czech, Portuguese for Portugal | `pl`, `nl`, `ro`, `cs`, `pt-PT` | Write together with the rest if the site has the language. If not, add after group 1 |

- An article comes out in all the site's languages at once. For how, see [An article in every language](#an-article-in-every-language). The group shows what to check first and which language to add if it's missing.
- The site's languages include Spanish for Latin America and Brazilian Portuguese. The exception is a service that doesn't work there: record the reason.
- A Latin American country gets its own version (`es-MX`, `es-AR`, `es-CO`) when the price, law, payment or examples differ. Don't multiply the same words for five countries. Informal texts in Argentina use vos, which the regional version doesn't have.
- Google doesn't support the code `es-419`. Mark the general version `es`.
- Before writing, check that the service is available in the country: interface language, currency, payment method, support. If it isn't, don't promise sign-up.
- Base local conclusions on data from that market. For shared studies, keep the real country and sample. A Mexican example proves nothing about Chile.

### Form of address

Address the reader politely in every language that has a polite form. English doesn't show the difference, so choose the form before writing and don't take it from the English version. Polite doesn't mean the same pronoun everywhere: a literal copy of the Russian "вы" sounds wrong in Polish.

| Language | Polite form | Example | What to avoid |
|---|---|---|---|
| Russian | вы, lowercase | Выберите время и подтвердите запись. | ты. A capital Вы on a public page |
| Ukrainian | ви, lowercase | Виберіть час і підтвердьте запис. | ти |
| Polish | Państwo with a third-person verb, or a sentence with no address | Mogą Państwo wybrać termin. Wystarczy wybrać termin i potwierdzić wizytę. | wy to one reader, "Pan/Pani" with a slash, past forms that guess the gender: wybrałeś |
| Czech | vy | Vyberte čas a potvrďte rezervaci. | ty |
| German | Sie, Ihr | Wählen Sie eine Uhrzeit und bestätigen Sie den Termin. | du |
| French | vous | Choisissez une heure et confirmez le rendez-vous. | tu |
| Italian | Lei, usually only in the verb | Scelga un orario e confermi l'appuntamento. | tu |
| Spanish | usted, usually only in the verb | Elija una hora y confirme la cita. | tú, vos, vosotros |
| Portuguese, Portugal | Third-person verb without a pronoun | Escolha uma hora e confirme a marcação. | tu, and the word você, which many find rude |
| Portuguese, Brazil | você, the ordinary neutral form | Escolha um horário e confirme o agendamento. | A stiff "o senhor / a senhora" |
| Dutch | u, uw | Kies een tijd en bevestig uw afspraak. | je, jouw |
| Romanian | Second person plural, dumneavoastră | Alegeți o oră și confirmați programarea. | tu |

1. **Another language:** find its usual polite form in local texts and add a row. In Swedish, Danish and Norwegian, websites address readers with du, so don't invent a polite form there.
2. **Informal address** is possible if the owner chose it for this site and language. Many sites in Poland, Italy, Spain and Latin America use it. Record the choice in the project card. If nothing is recorded, write politely.
3. **One form everywhere:** heading, text, FAQ, description, buttons, form hints, emails and the page after the button. Buttons may keep the form usual for the interface, such as Zapisz in Polish.
4. **An invented or quoted dialogue** keeps the form natural for its speakers.
5. **When you update an old page,** don't mix the two forms. Change the whole page or keep its form and tell the owner.

No native speaker has checked the examples. They show the form of address, not finished wording.

### Names in stories and examples

An invented person gets a name that is ordinary in the language and market of the page. This covers the story, examples, sample data, dialogues, screenshots, captions and posts.

1. **Choose, don't carry over.** For each language pick a local name that fits the character's age and place. Don't transliterate the name from the main version. Don't use a well-known person's name or a national cliché.
2. **Keep the character's gender** where you can, so the story stays the same.
3. **Change the grammar with the name.** Reread every sentence about the person: gender of verbs, adjectives and pronouns, case endings, the form used to call someone, articles or honorifics that go with names. Don't swap the name by search and replace.
4. **One name per version.** It is the same in the text, images, alt text and posts of that language. Record the names by language in the appendix, and on the [site-wide list](WRITING.md#story) of names and jokes already used.
5. **Real names stay.** Authors, sources, quoted people, companies and a client's case told with consent keep their names, spelled the way local texts spell them. A name already changed to hide a person can be localized, and the text still says it was changed.

| Main version | Polish | Spanish (Mexico) | What changes around the name |
|---|---|---|---|
| Imagine Marta, who runs a shop. | Wyobraźmy sobie Kasię, która prowadzi sklep. | Imagine a Lupita, que tiene una tienda. | The case ending in Polish, "a" before the name in Spanish |

### Public services and emergency numbers

A translated name of a service sends the reader nowhere. Everything official is found again for each country: emergency numbers and helplines, ambulance, police and fire service, health care and insurance, tax and other government offices, consumer and data protection bodies, laws, forms, official sites, opening hours and deadlines.

1. **Country, not language.** Spanish, Portuguese, English, German and French each serve several countries. Take data for the page's market, and don't carry one country's service or number over to another.
2. **Find the local [primary source](FACT-CHECK.md#primary-source):** the official site of that country. Don't translate the name or keep the number from the main version. Record the link, the date checked and the person responsible.
3. **Use the name people there use.** If there is no counterpart, describe what the reader should do and say there is no such service, or leave the part out. A safety step is never left out: say what to do instead.
4. **A page for several countries** names each number next to its country. If you can't, write "your country's emergency number" and don't guess.
5. **What you couldn't confirm** is marked "Not checked". For a number or a service in a safety instruction, that stops the release of this version.
6. **When updating,** check these again. Add them to the dependency map as regional data.

### An article in every language

The facts are shared, and each language has its own text.

1. **Once for all:** the need, evidence register, reader criteria and plan. If you correct a fact here, correct it in every version.
2. **Main version.** Complete steps 4–8 in one language, usually the one with more sources. Don't start the others while it has critical remarks.
3. **From scratch for each language:** main query, title, H1, description, address, FAQ questions, story, [names](#names-in-stories-and-examples), examples, prices, laws, links to sources and related pages.
4. **Write the text** from the plan and register instead of translating sentence by sentence. Sections may change if the local reader needs something else. Keep the values and strength of shared conclusions. Check regional conditions separately.
5. **A separate pass per language:** the language card, the [form of address](#form-of-address) in every sentence, then numbers and limitations against the register. A check by the same model remains a self-check.
6. **A native speaker** first reads risky topics, main pages and languages where errors were found before. Mark the rest "not checked by a native speaker" in the appendix.
7. **Release.** Finished versions come out together. A version with a critical error stays back and doesn't hold up the others. Set hreflang only to existing pages and update it when the next one is added.
8. **The topic doesn't suit a country** (another law, no service): don't make that version, and record the reason. An empty copy is worse than none.

| Language | Query | What is local | Who checked | Status |
|---|---|---|---|---|
| `de` | In the reader's own words | Law, example, price | Self-check or a name | Step 9 |

### New language and market

Once for each pair of language and country. Spanish for Spain and Spanish for Mexico are two pairs.

1. Find three to five good texts of the same genre by native speakers.
2. Record the [form of address](#form-of-address), whether [jokes](WRITING.md#humor) and calls to action fit, and the format of dates, numbers and prices.
3. Collect queries afresh in local search. Don't translate keywords.
4. List five to ten phrases that give away a literal translation.
5. Take local examples, prices, units and laws. Write in that language from the start instead of translating a finished text.
6. Check which search engines people use there and connect their tools.
7. Find local platforms: enter the reader's question in their language and note the sites with live discussions that keep appearing.
8. Give the text to a native speaker. If there is nobody, write "not checked by a native speaker" and mark doubtful phrases. Don't publish raw machine translation. Check the title, description, alt, captions, [screenshots](IMAGES.md#screenshots) and markup too.

### Language cards

One card per language on this pattern: what gets in the way, before, after. Two are ready, and a short Italian one is started.

**English**

| What gets in the way | Before | After |
|---|---|---|
| Empty run-up | In today's fast-paced world, appointments are easy to forget. | Clients forget appointments. |
| Cliché words | Unlock seamless scheduling with our robust platform. | Clients pick a free slot and get a reminder the day before. |
| An action hidden in a noun | We provide assistance with the reduction of no-shows. | We help you cut no-shows. |
| An -ing tail | The app sends reminders, ensuring a smooth experience. | The app sends reminders. Clients don't have to remember the date. |
| One standard for everyone | Colour and color, 03/04 with no explanation | One standard, British or American. The month in words: 3 April |

**Russian**, for projects that include it. The samples stay in Russian because the card is about its wording.

| What gets in the way | Before | After |
|---|---|---|
| A chain of genitives | Повышение уровня посещаемости клиентов салона | Клиенты салона реже пропускают визиты |
| A calque | Данный подход позволяет достичь экономии времени | Так вы сэкономите время |
| A participle tail | Сервис напоминает о визите, обеспечивая комфорт клиентов | Сервис напоминает о визите. Клиенту не нужно держать дату в голове |
| Foggy caution | Может в определённой степени способствовать снижению неявок | Помогает тем, кто просто забыл. Тех, кто передумал, напоминание не вернёт |
| Nobody is responsible | Сроки обсуждаются индивидуально | Назовём срок, когда увидим задание |

Don't confuse a scientific caveat with fog: "in an experiment with 12 participants" is more exact than "may affect".

**Italian**, short. No native speaker has read it, and it holds only what reviewers flagged in real drafts.

| What gets in the way | Before | After |
|---|---|---|
| Singular where the plural is needed | segui l'istruzione della tua auto | segui le istruzioni della tua auto |

Also flagged as calques or unnatural wording, with no checked replacement yet: "prendi lo stesso riscaldamento che hai", "assistenza al mantenimento della corsia", "sbrina", "Che lo specchietto è riscaldato lo capisci…". Ask a native speaker for the usual wording before adding a row for each.
