---
name: set-up-site
description: Prepare a website's code for search, AI answers and link previews in messengers and social networks. Use when building or changing a site, a page template, the head tags, Open Graph, structured data, robots.txt, sitemap or language versions, even if no text is being written.
---

# Set up a site

The rules live in `${CLAUDE_PLUGIN_ROOT}/rules`. If this skill and the rules differ, the rules win.

1. Read the sections "Structured data", "Link previews", "Site setup" and "Optional formats" in `${CLAUDE_PLUGIN_ROOT}/rules/SEO.md`. For language versions, also open `LOCALIZATION.md`.
2. Find the place in the code that builds `<head>`. Make the change there, once for all pages, not page by page. Keep the project's own way of working.
3. List the page types: home, article, product, list, private page. Decide where each one takes its title, description and image, and what it shows if one is empty.
4. Save the finished HTML of one page of each type in each language and run `python3 "${CLAUDE_PLUGIN_ROOT}/tools/check_page.py" PAGE.html [OTHER_LANGUAGE.html ...]`. The remark "No Article in the markup" applies only to articles. Fix the rest or explain it.
5. Open each preview image: size, weight, crop, the central square.
6. Report what you checked in the code, what on the live site and what nobody has checked yet. If you can't see the cards in WhatsApp, Telegram and the social networks, give the owner the links and the table from "Link previews".

Add an optional format only if its condition is met. If robots.txt bans `Google-Extended` or `__usage_ai-training`, tell the owner the price from "AI training in robots.txt".

Don't publish the site or change access for crawlers without the owner's decision.
