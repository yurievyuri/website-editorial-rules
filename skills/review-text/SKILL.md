---
name: review-text
description: Review or audit an existing website text against the editorial rules and report what blocks publication. Use when the user asks to check, review, fact-check or approve an article, landing page or other site copy.
---

# Review a website text

The rules live in `${CLAUDE_PLUGIN_ROOT}/rules`. If this skill and the rules differ, the rules win.

1. Read `${CLAUDE_PLUGIN_ROOT}/rules/CORE.md`, `FACT-CHECK.md` and `QUALITY-GATE.md` in the same folder. Open `WRITING.md`, `IMAGES.md`, `SEO.md` or `LOCALIZATION.md` when a remark concerns them.
2. Leave the original unchanged unless the user asked for edits. For a live page, follow "Review of a published page" in `QUALITY-GATE.md`: capture the HTML, the language versions and the related service pages first, then run `python3 "${CLAUDE_PLUGIN_ROOT}/tools/check_page.py" PAGE.html [OTHER_LANGUAGE.html ...]`.
3. Open the sources behind the main claims. A search snippet isn't a source. Trace each claim to its primary source and check that the link stands next to the claim. If a page doesn't open, write "Not checked".
4. Look for the strongest unsupported claim and for a case where following the text literally does harm.
5. Answer every applicable question from Q01 to Q15 with a place in the text and evidence.
6. If the text and its appendix use the format in `${CLAUDE_PLUGIN_ROOT}/examples`, run `python3 "${CLAUDE_PLUGIN_ROOT}/tools/check_article.py" ARTICLE MATERIALS`. The script compares copies and doesn't judge meaning.
7. Report blockers first, then other remarks. Each remark has a place, a reason and a replacement. For a live page, use the urgency table and the report order from the same section.
8. If the mistake came from a missing or unclear rule, use the `improve-rules` skill to note it.

Say plainly that a review by a model doesn't replace the human review Q15 may require.
