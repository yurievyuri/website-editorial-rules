---
name: localize-text
description: Prepare language and country versions of a website text using the editorial rules. Use when the user asks to translate, localize or release an article or page in several languages.
---

# Localize a website text

The rules live in `${CLAUDE_PLUGIN_ROOT}/rules`. If this skill and the rules differ, the rules win.

1. Read `${CLAUDE_PLUGIN_ROOT}/rules/LOCALIZATION.md`, and `CORE.md` in the same folder if you haven't yet.
2. Check that the main version has no critical remarks. If it has, fix them first.
3. Take the languages from the project card. If there is none, use the site's own languages.
4. For each language, collect the query, title, description, questions, story, names, examples, prices and laws again. Follow "Names in stories and examples", grammar included, and "Public services and emergency numbers". Write from the plan and the claim register, not sentence by sentence. Address the reader politely, as the "Form of address" table shows, unless the project card says otherwise. Translate alt text and captions, and replace screenshots as `IMAGES.md` says.
5. Compare numbers with the main version: `python3 "${CLAUDE_PLUGIN_ROOT}/tools/content_metrics.py" numbers LOCAL MAIN --decimal , .` where the two marks are the decimal signs of the first and second file.
6. Record for each version what is local, who checked the language and its status. Without a native speaker, write "not checked by a native speaker".

A version with a critical error stays back and doesn't hold up the others.
