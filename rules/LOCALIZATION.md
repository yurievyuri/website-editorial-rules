# Localization · 3.1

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

When a claim changes, raise its version, find every row with that ID, mark them "Check needed" and reopen Q14 for those materials. Don't release affected versions with a critical error. In published ones, fix or remove the dangerous fragment at once. After checking each place, record the version, date and checker. Any edit affects every version with that ID, whatever the language. For example, the general es version also depends on the Mexican price if it mentions it. Recalculate all derived values.

## Without a native speaker

Compare terms and typical questions with two independently written local texts. Check the form of address, dates, numbers, currency, units and local availability of the product. Separately, retell the key limitations in your working language and compare them with the register. Record what changed from the main version and why. For Japanese, check the level of politeness and local writing of names. For German, check the variety of the language and the form of address. For Spanish, check the country, vocabulary and form of address. Note that no native speaker was involved. A check of meaning doesn't replace specialist review.

### Priority markets

| Group | Language and market | hreflang code | What to watch |
|---|---|---|---|
| 1 | English, general | `en` | One spelling standard. Separate US and UK versions if prices or laws differ |
| 1 | Spanish, Latin America | `es` | Neutral: ustedes, computadora, celular. Each country has its own prices and laws |
| 1 | Spanish, Spain | `es-ES` | vosotros, ordenador, móvil. A text for Mexico looks foreign here, and the other way round |
| 1 | Portuguese, Brazil | `pt-BR` | A site language of its own: the Spanish version doesn't replace it. Address with você |
| 1 | German | `de` | Choose du or Sie and keep to it. Check Austria and Switzerland |
| 1 | French | `fr` | Choose tu or vous. Check Belgium, Switzerland and Canada |
| 1 | Italian | `it` | Choose tu or Lei |
| 2 | Polish, Dutch, Romanian, Czech, Portuguese for Portugal | `pl`, `nl`, `ro`, `cs`, `pt-PT` | Write together with the rest if the site has the language. If not, add after group 1 |

- An article comes out in all the site's languages at once. For how, see [An article in every language](#an-article-in-every-language). The group shows what to check first and which language to add if it's missing.
- The site's languages include Spanish for Latin America and Brazilian Portuguese. The exception is a service that doesn't work there: record the reason.
- A Latin American country gets its own version (`es-MX`, `es-AR`, `es-CO`) when the price, law, payment or examples differ. Don't multiply the same words for five countries. Argentina uses vos, which the regional version doesn't have.
- Google doesn't support the code `es-419`. Mark the general version `es`.
- Before writing, check that the service is available in the country: interface language, currency, payment method, support. If it isn't, don't promise sign-up.
- Base local conclusions on data from that market. For shared studies, keep the real country and sample. A Mexican example proves nothing about Chile.

### An article in every language

The facts are shared, and each language has its own text.

1. **Once for all:** the need, evidence register, reader criteria and plan. If you correct a fact here, correct it in every version.
2. **Main version.** Complete steps 4–8 in one language, usually the one with more sources. Don't start the others while it has critical remarks.
3. **From scratch for each language:** main query, title, H1, description, address, FAQ questions, story, examples, prices, laws, links to sources and related pages.
4. **Write the text** from the plan and register instead of translating sentence by sentence. Sections may change if the local reader needs something else. Keep the values and strength of shared conclusions. Check regional conditions separately.
5. **A separate pass per language:** the language card, then numbers and limitations against the register. A check by the same model remains a self-check.
6. **A native speaker** first reads risky topics, main pages and languages where errors were found before. Mark the rest "not checked by a native speaker" in the appendix.
7. **Release.** Finished versions come out together. A version with a critical error stays back and doesn't hold up the others. Set hreflang only to existing pages and update it when the next one is added.
8. **The topic doesn't suit a country** (another law, no service): don't make that version, and record the reason. An empty copy is worse than none.

| Language | Query | What is local | Who checked | Status |
|---|---|---|---|---|
| `de` | In the reader's own words | Law, example, price | Self-check or a name | Step 9 |

### New language and market

Once for each pair of language and country. Spanish for Spain and Spanish for Mexico are two pairs.

1. Find three to five good texts of the same genre by native speakers.
2. Record the form of address, whether jokes and calls to action fit, and the format of dates, numbers and prices.
3. Collect queries afresh in local search. Don't translate keywords.
4. List five to ten phrases that give away a literal translation.
5. Take local examples, prices, units and laws. Write in that language from the start instead of translating a finished text.
6. Check which search engines people use there and connect their tools.
7. Find local platforms: enter the reader's question in their language and note the sites with live discussions that keep appearing.
8. Give the text to a native speaker. If there is nobody, write "not checked by a native speaker" and mark doubtful phrases. Don't publish raw machine translation. Check the title, description, alt and markup too.

### Language cards

One card per language on this pattern: what gets in the way, before, after. Two are ready.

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
