---
name: illustrate-article
description: Create a cover or illustration for an article in the project's approved visual style, or agree on that style with the owner first. Use when the user asks to illustrate an article, make a cover, choose an illustration style or keep pictures in one style.
---

# Illustrate an article

The rules live in `${CLAUDE_PLUGIN_ROOT}/rules`. If this skill and the rules differ, the rules win.

1. Read `${CLAUDE_PLUGIN_ROOT}/rules/ILLUSTRATIONS.md` and `IMAGES.md` in the same folder. Read the article in full.
2. Look for `illustration-style.md` in the user's project. If there is an approved style, use it. If not, choose the scene and check your tools first (steps 3 and 4), then show three styles of that scene, one picture each, recommend one and wait for the choice. Never mark a style as approved yourself.
3. Propose the idea of the picture in one sentence and choose how to make it. Go on without asking, unless the user wants to approve each idea.
4. See which image tools you really have. For an article, look for a photo with a license that allows rework, or use an image generator. Draw in vector only what the rules allow. If neither way is open, hand over the request, the references, the size and the file name. Never say that an image exists if you haven't opened it.
5. Record the license of each source photo before you rework it. If the license is unknown, use the photo only to learn facts.
6. Save the request, make the versions, then open each picture and look at it next to the references. Go through the "Illustration check".
7. Add the row to the list of images in `illustration-style.md`. Give the user the picture, its alt text and caption, and the credit or label it needs.
8. If a rule failed or was missing, name it once at handover. The `improve-rules` skill notes it.

Don't publish the picture without the user's yes. Don't upload their private photos, artwork or screenshots to an outside service without it either.
