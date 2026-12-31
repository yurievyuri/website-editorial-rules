# Article check and FAQ export

`check_article.py` compares an article with its editor's appendix and tells you what still blocks release. It needs Python 3.10 or newer, no packages and no network. It reads files, prints JSON and publishes nothing. Run it from the repository root:

```sh
python3 tools/check_article.py examples/article.md examples/materials.md
python3 tools/check_article.py examples/article.md examples/materials.md --release
python3 tools/check_article.py examples/article.md examples/materials.md --export-faq
python3 -m unittest discover -s tools -v
```

| Code | Result |
|---|---|
| 0 | The operation finished. An ordinary check may still list blockers |
| 1 | The data couldn't be read, or something doesn't match |
| 2 | In `--release` mode, there are blockers or readiness isn't declared. Also check the arguments if you see a usage message |

For calculations such as text overlap, numbers between languages and break-even, see [Measuring articles](METRICS.md).

### Check of a published page

`check_page.py` reads saved HTML files and never goes online. Save the source of the page, and of its other languages if you have them:

```sh
curl -sS https://example.com/en/article -o en.html
curl -sS https://example.com/es/article -o es.html
python3 tools/check_page.py en.html es.html
```

It reports a missing title, description, canonical or language, a wrong number of H1s, a closed page, unreadable JSON-LD, a headline that differs from the H1, empty Article fields, missing or wrong [link preview](../rules/SEO.md#link-previews) tags, an FAQ that differs from its markup or sits outside `<article>`, and hreflang links that aren't mutual. Code 0 means the files were read, even if there are remarks. Code 1 means a file couldn't be read.

It reads the image size only from the tags. Open the image itself to check its real size, weight and crop.

It doesn't run scripts on the page, open links, judge meaning or replace the Schema.org and Google validators.

### One source for the FAQ

Change the visible text first. `--export-faq` builds the FAQPage object from it and ignores the old content of the appendix. A link in an answer, `[text](address)`, is compared and exported as its text, and `**bold**` as plain words, because the markup holds what a reader sees. A link in an answer still has to be in the source list unless it leads around your own site. Replace the matching node in `@graph` and run the ordinary check again. Carry over other fields of the old node by hand if you need them.

For an article in another language, pass its section headings and code, for example `--faq "Preguntas frecuentes" --sources Fuentes --language es`. The appendix stays in English.

### What format it reads

The [sample pair](../examples) shows the format. The article has one H1, an H2 section "FAQ" with H3 questions and plain-text answers, and an H2 section "Sources" with links as separate numbered lines. Every external link in the text must be in that list. An address may hold balanced parentheses, such as `.../46(2)/oj`. Links that lead the reader around your own site aren't sources: pass `--own-site example.com` to leave them out. A page of your own that supports a claim still belongs in the list.

The appendix has a "Status" section, rows "H1" and "Description", one `json` block with `@graph`, one Article with `citation` and one FAQPage. The Q01–Q15 table has five fields. Vertical bars inside cells aren't supported. Other formats need an adaptation.

### What it doesn't see

The script doesn't analyze meaning. It won't notice 181 changed to 191 in the text, a wrong reading of a study or two links from the list swapped. Compare the wording by hand, and use the [`facts` command](METRICS.md) for numbers.

If advice has no basis, put `[Q04:OPEN]` in its row of the register. Q04 must then block release. Remove the marker after finding a basis or removing the advice from every copy.

### Check before release

The owner keeps a separate trusted card for a specific version of the material. The names here are invented:

```json
{"risk": true, "reviewers": ["Irene Cole", "Ivan Reed"]}
```

Pass its path with `--reviewers /path/to/review.json` together with `--release`. Don't accept the card from the author's unreviewed pull request. The list isn't an electronic signature: confirm separately that the review took place.

- For Q15 with "Yes", the evidence field reads "Reviewed by: Name; Responsible: Name; version and date". Both names must be in the list. The tool doesn't establish identity or competence.
- A placeholder such as "not assigned" or "TBD" in "Reviewed by" or "Responsible" isn't a name. If nobody is assigned yet, set the row to "Not checked": it blocks release.
- With `risk: true`, "Not applicable" is forbidden for Q08 and Q15.
- Every permitted exception needs "Checked: scope of check; Reason: specific explanation".
- Any "No" or "Not checked" blocks release, whatever the last column says.
- Without the card, a declared readiness is blocked. In an ordinary draft with open checks, the card is optional.

### Check of a specific version

After a person has reviewed the text, freeze the final files, status and appendix included. Get the checksums:

```sh
python3 tools/check_article.py examples/article.md examples/materials.md --fingerprints
```

The command doesn't confirm readiness. The owner copies `article_sha256` and `materials_sha256` into the trusted card next to `risk` and `reviewers`, only for the version that was reviewed. Don't recalculate them automatically before release. Even a change of spaces may require another look.

On release, pass the same pair of files and the card. If a checksum differs, study the changes and repeat the review first. With declared readiness, a missing checksum is an error. A checksum doesn't prove who did the review.
