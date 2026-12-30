import json
import unittest

from check_page import check, check_languages


PREVIEW = {"og:title": "How to remind", "og:description": "d", "og:image": "https://a.example/i.png",
           "og:image:width": "1200", "og:image:height": "630", "og:image:alt": "A calendar",
           "twitter:card": "summary_large_image"}


def page(headline="How to remind", answer="Yes, the day before.", faq_inside=True, langs=("en", "es"), lang="en", preview=None):
    graph = [{"@type": "Article", "headline": headline, "author": {"name": "A"}, "datePublished": "2026-01-01",
              "dateModified": "2026-01-02", "image": "https://a.example/i.png", "inLanguage": lang},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "Can I remind clients?",
                                                  "acceptedAnswer": {"@type": "Answer", "text": answer}}]}]
    links = "".join(f'<link rel="alternate" hreflang="{x}" href="https://a.example/{x}">' for x in langs)
    tags = {**PREVIEW, "og:url": f"https://a.example/{lang}", "og:locale": f"{lang}_XX", **(preview or {})}
    links += "".join(f'<meta property="{k}" content="{v}">' for k, v in tags.items() if v is not None)
    faq = "<details><summary>Can I remind clients?</summary><p>Yes, the <b>day</b> before.</p></details>"
    return (f'<html lang="{lang}"><head><title>How to remind</title><meta name="description" content="d">'
            f'<link rel="canonical" href="https://a.example/{lang}">{links}'
            f'<script type="application/ld+json">{json.dumps({"@graph": graph})}</script></head><body>'
            f'<article><h1>How to remind</h1>{faq if faq_inside else ""}</article>'
            f'{"" if faq_inside else faq}</body></html>')


class PageTests(unittest.TestCase):
    def test_clean_page(self):
        result = check(page())
        self.assertEqual((result["found"], result["faq"]), ([], 1))

    def test_headline_differs(self):
        self.assertEqual(check(page(headline="Other"))["found"], ["headline differs from the H1"])

    def test_answer_only_in_markup(self):
        self.assertEqual(check(page(answer="No."))["found"], ["FAQ answer isn't on the page: Can I remind clients?"])

    def test_faq_outside_article(self):
        found = check(page(faq_inside=False))["found"]
        self.assertEqual(len(found), 2)
        self.assertIn("outside <article>", found[0])

    def test_broken_json(self):
        html = '<script type="application/ld+json">{"a": }</script>'
        self.assertTrue(check(html)["found"][0].startswith("JSON-LD block 1"))

    def test_preview_tags(self):
        cases = [({"twitter:card": None}, "No twitter:card in <head>"),
                 ({"og:image": ""}, "No og:image in <head>"),
                 ({"og:image": "/i.png"}, "og:image isn't a full https address"),
                 ({"og:image": "https://a.example/i.svg?v=2"}, "og:image is an SVG"),
                 ({"og:url": "https://a.example/en?utm=1"}, "og:url differs from the canonical"),
                 ({"og:image:width": "500", "og:image:height": "300"},
                  "og:image is declared as 500 x 300, smaller than 1200 x 630"),
                 ({"twitter:card": "summary"}, "twitter:card isn't summary_large_image"),
                 ({"og:locale": "es_ES"}, "og:locale differs from the page language")]
        for preview, expected in cases:
            with self.subTest(expected):
                self.assertEqual(check(page(preview=preview))["found"], [expected])

    def test_preview_tags_in_body_dont_count(self):
        tag = '<meta name="twitter:card" content="summary_large_image">'
        html = page(preview={"twitter:card": None}).replace("<article>", tag + "<article>")
        self.assertEqual(check(html)["found"], ["No twitter:card in <head>"])

    def test_first_image_counts(self):
        html = page().replace("</head>", '<meta property="og:image" content="/second.png"></head>')
        self.assertEqual(check(html)["found"], [])

    def test_heavy_head(self):
        html = page().replace("</head>", f"<style>{'a' * 300 * 1024}</style></head>")
        self.assertEqual(check(html)["found"], ["<head> ends after the first 300 KB"])

    def test_mutual_languages(self):
        pages = {"en": check(page()), "es": check(page(lang="es"))}
        self.assertEqual(check_languages(pages), [])

    def test_one_way_language_link(self):
        pages = {"en": check(page()), "es": check(page(lang="es", langs=("es",)))}
        self.assertEqual(check_languages(pages), ["es: no hreflang link to en"])

    def test_missing_version_is_named(self):
        pages = {"en": check(page(langs=("en", "es", "fr"))), "es": check(page(lang="es"))}
        self.assertEqual(check_languages(pages),
                         ["en: language version not given for the check: https://a.example/fr"])


if __name__ == "__main__":
    unittest.main()
