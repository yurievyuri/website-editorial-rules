---
name: write-text
description: Write or update a website text such as an article, landing page, feature page, comparison or help page, using the editorial rules. Use when the user asks for new site copy, a blog post, or an update of a published page.
---

# Write a website text

The rules live in `${CLAUDE_PLUGIN_ROOT}/rules`. This skill only sets the order. If the two differ, the rules win.

1. Read `${CLAUDE_PLUGIN_ROOT}/rules/CORE.md`. Choose the route and the mode, and fill in the project card from what the user gave you and from the project's own files.
2. If something essential is missing, such as what the service does, its price or its limits, ask for all of it in one message. Continue with the part that doesn't depend on it. Never fill a gap with a guess.
3. Open the other modules when your route reaches them: `RESEARCH.md`, `FACT-CHECK.md`, `WRITING.md`, `IMAGES.md`, `SEO.md`, `GEO-AEO.md`, `QUALITY-GATE.md`. Don't work from memory of them.
4. For a cover or a drawing, use the `illustrate-article` skill.
5. For more than one language, use the `localize-text` skill after the main version passes acceptance.
6. Don't hand over a first draft. Make every pass of step 7 in `WRITING.md` and note what each found and changed. Repeat by "Review rounds" in `QUALITY-GATE.md`. Then fill in Q01–Q15 with evidence. Your own check is a self-check, so never set Q15 to "Yes" for yourself.
7. Hand over in the order given in step 9 of `QUALITY-GATE.md`: status and gaps first, then the clean text, then the page materials and the editor's appendix.
8. If a rule failed or was missing, use the `improve-rules` skill to note it.

Don't publish. The owner does that, or tells you to directly.
