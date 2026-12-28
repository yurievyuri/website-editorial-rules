import json
import unittest

from check_page import check, check_languages


def page(headline="How to remind", answer="Yes, the day before.", faq_inside=True, langs=("en", "es"), lang="en"):
    graph = [{"@type": "Article", "headline": headline, "author": {"name": "A"}, "datePublished": "2026-01-01",
              "dateModified": "2026-01-02", "image": "https://a.example/i.png", "inLanguage": lang},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "Can I remind clients?",
                                                  "acceptedAnswer": {"@type": "Answer", "text": answer}}]}]
    links = "".join(f'<link rel="alternate" hreflang="{x}" href="https://a.example/{x}">' for x in langs)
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
