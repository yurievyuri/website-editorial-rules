"""Offline checks for saved HTML pages of one article. Python 3.10+."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import sys

SKIPPED = {"script", "style", "template", "noscript"}
ARTICLES = {"Article", "BlogPosting", "NewsArticle", "TechArticle"}
PREVIEW = ("og:title", "og:description", "og:url", "og:image", "og:image:width", "og:image:height",
           "og:image:alt", "og:locale", "twitter:card")
HEAD_LIMIT = 300 * 1024  # WhatsApp reads the head only within the first 300 KB.


def normalize(text):
    return " ".join(text.split())


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = self.canonical = None
        self.meta, self.alternates = {}, {}
        self.preview, self.in_body = {}, False
        self.blocks, self.h1 = [], []
        self.text, self.article = [], []
        self.title = ""
        self.skip = self.in_article = 0
        self.in_title = self.in_h1 = self.in_json = False

    def handle_starttag(self, tag, attrs):
        attrs = {k: v or "" for k, v in attrs}
        if tag in SKIPPED:
            self.skip += 1
            self.in_json = attrs.get("type", "").lower() == "application/ld+json"
            if self.in_json:
                self.blocks.append("")
        elif tag == "body":
            self.in_body = True
        elif tag == "html":
            self.lang = attrs.get("lang")
        elif tag == "title":
            # An SVG may hold its own title; only the first one names the page.
            self.in_title = not self.title
        elif tag == "h1":
            self.in_h1 = True
            self.h1.append("")
        elif tag == "article":
            self.in_article += 1
        elif tag == "meta":
            self.meta[attrs.get("name") or attrs.get("property")] = attrs.get("content", "")
            key = (attrs.get("property") or attrs.get("name") or "").lower()
            if key.startswith(("og:", "twitter:")) and not self.in_body:
                # With several values, Open Graph prefers the first one.
                self.preview.setdefault(key, attrs.get("content", "").strip())
        elif tag == "link":
            rel = attrs.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonical = attrs.get("href")
            if "alternate" in rel and attrs.get("hreflang"):
                self.alternates[attrs["hreflang"]] = attrs.get("href")

    def handle_endtag(self, tag):
        if tag in SKIPPED:
            self.skip = max(0, self.skip - 1)
            self.in_json = False
        elif tag == "title":
            self.in_title = False
        elif tag == "h1":
            self.in_h1 = False
        elif tag == "article":
            self.in_article = max(0, self.in_article - 1)

    def handle_data(self, data):
        if self.in_json:
            self.blocks[-1] += data
        if self.skip:
            return
        if self.in_title:
            self.title += data
            return
        if self.in_h1:
            self.h1[-1] += data
        self.text.append(data)
        if self.in_article:
            self.article.append(data)


def nodes(value):
    """Yield every object in the markup, however deep it sits."""
    if isinstance(value, list):
        for item in value:
            yield from nodes(item)
    elif isinstance(value, dict):
        yield value
        for item in value.values():
            yield from nodes(item)


def has_type(node, names):
    kinds = node.get("@type", [])
    return bool(names & set(kinds if isinstance(kinds, list) else [kinds]))


def plain(value):
    parser = Page()
    parser.feed(str(value or ""))
    parser.close()
    return normalize(" ".join(parser.text))


def check_preview(page, html):
    """Tags that messengers and social networks use to build a card."""
    tags = page.preview
    found = [f"No {name} in <head>" for name in PREVIEW if not tags.get(name)]
    for name in ("og:url", "og:image"):
        if tags.get(name) and not tags[name].lower().startswith("https://"):
            found.append(f"{name} isn't a full https address")
    if tags.get("og:url") and page.canonical and tags["og:url"].rstrip("/") != page.canonical.rstrip("/"):
        found.append("og:url differs from the canonical")
    if tags.get("og:image", "").lower().split("?")[0].endswith(".svg"):
        found.append("og:image is an SVG")
    if tags.get("twitter:card") and tags["twitter:card"] != "summary_large_image":
        found.append("twitter:card isn't summary_large_image")
    width, height = tags.get("og:image:width", ""), tags.get("og:image:height", "")
    if width.isdigit() and height.isdigit() and (int(width) < 1200 or int(height) < 627):
        found.append(f"og:image is declared as {width} x {height}, smaller than 1200 x 630")
    language = tags.get("og:locale", "").replace("-", "_").split("_")[0].lower()
    if language and page.lang and language != page.lang.split("-")[0].lower():
        found.append("og:locale differs from the page language")
    end = html.lower().find("</head>")
    if end >= 0 and len(html[:end].encode("utf-8")) > HEAD_LIMIT:
        found.append("<head> ends after the first 300 KB")
    return found


def check(html):
    page = Page()
    page.feed(html)
    page.close()
    found, graph = [], []
    for number, block in enumerate(page.blocks, 1):
        try:
            graph += nodes(json.loads(block))
        except json.JSONDecodeError as error:
            found.append(f"JSON-LD block {number} can't be read: {error}")

    # Tags can split a phrase, so compare without spaces.
    squeeze = lambda text: "".join(text.split())
    visible, inside = squeeze("".join(page.text)), squeeze("".join(page.article))
    h1 = [normalize(h) for h in page.h1]
    if len(h1) != 1:
        found.append(f"H1 count is {len(h1)}, expected 1")
    for name, value in (("title", normalize(page.title)), ("description", page.meta.get("description")),
                        ("canonical", page.canonical), ("html lang", page.lang)):
        if not value:
            found.append(f"No {name}")
    if "noindex" in page.meta.get("robots", "").lower():
        found.append("The page is closed to indexing")

    found += check_preview(page, html)

    articles = [n for n in graph if has_type(n, ARTICLES)]
    if not articles:
        found.append("No Article in the markup")
    for node in articles:
        if h1 and normalize(str(node.get("headline", ""))) != h1[0]:
            found.append("headline differs from the H1")
        for field in ("author", "datePublished", "dateModified", "image", "inLanguage"):
            if not node.get(field):
                found.append(f"Article has no {field}")

    questions = 0
    for faq in (n for n in graph if has_type(n, {"FAQPage"})):
        items = faq.get("mainEntity") or []
        for item in items if isinstance(items, list) else [items]:
            questions += 1
            name = plain(item.get("name"))
            answer = plain((item.get("acceptedAnswer") or {}).get("text"))
            if not name or not answer:
                found.append(f"FAQ item {questions} has no question or answer")
                continue
            for label, text in (("question", name), ("answer", answer)):
                if squeeze(text) not in visible:
                    found.append(f"FAQ {label} isn't on the page: {name}")
                elif page.article and squeeze(text) not in inside:
                    found.append(f"FAQ {label} is outside <article>: {name}")
    return {"title": normalize(page.title), "h1": h1, "lang": page.lang, "canonical": page.canonical,
            "alternates": page.alternates, "faq": questions, "found": found}


def check_languages(pages):
    """Compare hreflang links between the pages that were given."""
    found = []
    by_address = {p["canonical"]: name for name, p in pages.items() if p["canonical"]}
    for name, page in pages.items():
        links = set(page["alternates"].values())
        if page["canonical"] not in links:
            found.append(f"{name}: hreflang doesn't list the page itself")
        for address, other in by_address.items():
            if other != name and address not in links:
                found.append(f"{name}: no hreflang link to {other}")
        for address in sorted(filter(None, links - set(by_address))):
            found.append(f"{name}: language version not given for the check: {address}")
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages", nargs="+", type=Path, help="saved HTML files, one per language")
    args = parser.parse_args()
    try:
        pages = {str(path): check(path.read_text(encoding="utf-8")) for path in args.pages}
    except (OSError, UnicodeDecodeError) as error:
        print(f"Can't read a page: {error}", file=sys.stderr)
        return 1
    result = {"pages": pages, "languages": check_languages(pages) if len(pages) > 1 else []}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
