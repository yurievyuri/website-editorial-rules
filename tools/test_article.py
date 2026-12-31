import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

from check_article import audit, faq_node, fingerprints

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "examples/article.md"
M = ROOT / "examples/materials.md"
a, m = (p.read_text(encoding="utf-8") for p in (A, M))


POLICY = {"risk": True, "reviewers": ["Irene Cole", "Ivan Reed"]}


class EditorialTests(unittest.TestCase):
    def test_pair(self):
        result = audit(a, m)
        self.assertFalse(result["errors"])
        self.assertEqual((result["faq"], result["sources"]), (3, 2))
        self.assertIn("Q08", result["blockers"])

    def test_missing_and_duplicate(self):
        self.assertTrue(audit(a, m.replace("| Q05 |", "| Q04 |"))["errors"])

    def test_unsupported_advice(self):
        self.assertTrue(audit(a, m.replace("| Q04 | No", "| Q04 | Yes"))["errors"])

    def test_faq_drift(self):
        self.assertTrue(audit(a.replace("Save your own copy today.", "Save a copy."), m)["errors"])

    def test_missing_url(self):
        self.assertTrue(audit(a.replace("1. [Novella, home page](https://novella.observer/en)", "1. [Novella, home page](https://example.com)"), m)["errors"])

    def test_headline(self):
        self.assertTrue(audit(a.replace("# How often", "# How rarely", 1), m)["errors"])

    def test_false_ready(self):
        self.assertTrue(audit(a, m.replace("**For review.", "**Ready to publish."))["errors"])

    def test_faq_export(self):
        graph = json.loads(m.split("```json")[1].split("```")[0])["@graph"]
        self.assertIn(faq_node(a, "FAQ"), graph)

    def test_critical_status_cannot_be_waived(self):
        for key in ("Q04", "Q05", "Q08", "Q15"):
            with self.subTest(key=key):
                altered = re.sub(rf"^\| {key} .*", f"| {key} | No | Gap | Check it | No |",
                                 m.replace("[Q04:OPEN]", ""), flags=re.M)
                self.assertTrue(any(key in e for e in audit(a, altered)["errors"]))

    def test_review_by_model(self):
        proof = "| Q15 | Yes | Reviewed by: GPT; Responsible: nobody | | No |"
        altered = re.sub(r"^\| Q15 .*", proof, m, flags=re.M)
        self.assertTrue(any("Q15" in e for e in audit(a, altered)["errors"]))

    def test_legacy_review_not_releasable(self):
        older = "\n".join(line for line in m.splitlines() if not line.startswith("| Q15 "))
        self.assertIn("Q15 is missing", audit(a, older)["blockers"])

    def test_inline_reference(self):
        changed = a.replace("(https://novella.observer/en)", "(https://example.com)", 1)
        self.assertTrue(any("missing from the source list" in e for e in audit(changed, m)["errors"]))

    def test_own_site_links_are_not_sources(self):
        changed = a.replace("Pick one page", "[Start](https://app.example.com/new). Pick one page")
        self.assertTrue(audit(changed, m)["errors"])
        self.assertFalse(audit(changed, m, own_site="example.com")["errors"])
        self.assertTrue(audit(changed, m, own_site="ample.com")["errors"])

    def test_ready_with_unchecked_risk(self):
        draft = m.replace("**For review.** Mode: trial text. Do not publish.",
                          "**Ready to publish.**").replace("[Q04:OPEN]", "")
        positive = re.sub(r"^\| (Q\d+) .*", r"| \1 | Yes | Reviewed by: Irene Cole; Responsible: Ivan Reed | | No |",
                          draft, flags=re.M)
        self.assertTrue(audit(a, positive, policy=dict(POLICY, **fingerprints(a, positive)))["declared_ready"])
        self.assertFalse(audit(a, positive, policy=dict(POLICY, **fingerprints(a, positive)))["errors"])
        for key in (f"Q{i:02}" for i in range(1, 16)):
            failed = positive.replace(f"| {key} | Yes | Reviewed by: Irene Cole; Responsible: Ivan Reed | | No |",
                                      f"| {key} | No | Gap | Compare | No |")
            self.assertTrue(audit(a, failed, policy=dict(POLICY, **fingerprints(a, failed)))["errors"])

    def test_unlisted_reviewer(self):
        for name in ["Claude Opus 5.6", "GPT-5", "Gemini", "AI", "TBD", "Irene Cole; Reviewed by: Ivan Reed"]:
            row = f"| Q15 | Yes | Reviewed by: {name}; Responsible: Ivan Reed | | No |"
            changed = re.sub(r"^\| Q15 .*", row, m, flags=re.M)
            self.assertTrue(audit(a, changed, policy=POLICY)["errors"], name)

    def test_risk_cannot_be_self_waived(self):
        for q in ("Q08", "Q15"):
            for proof in ("ok", "Checked: text; Reason: no advice"):
                row = f"| {q} | Not applicable | {proof} | | No |"
                changed = re.sub(rf"^\| {q} .*", row, m, flags=re.M)
                self.assertTrue(audit(a, changed, policy=POLICY)["errors"])
                low = dict(POLICY, risk=False)
                self.assertEqual(bool(audit(a, changed, policy=low)["errors"]), proof == "ok")

    def test_unknown_status_blocks_even_if_flag_is_no(self):
        changed = re.sub(r"^\| Q14 .*", "| Q14 | Not checked | Check | Compare | No |", m, flags=re.M)
        self.assertIn("Q14", audit(a, changed)["blockers"])

    def test_stale_approval(self):
        draft = m.replace("**For review.** Mode: trial text. Do not publish.",
                          "**Ready to publish.**").replace("[Q04:OPEN]", "")
        ready = re.sub(r"^\| (Q[0-9]+) .*", r"| \1 | Yes | Reviewed by: Irene Cole; Responsible: Ivan Reed | | No |",
                       draft, flags=re.M)
        policy = dict(POLICY, **fingerprints(a, ready))
        self.assertFalse(audit(a, ready, policy=policy)["errors"])
        self.assertTrue(audit(a, ready, policy=POLICY)["errors"])
        for article, materials, field in (
            (a.replace("14 days", "15 days"), ready, "article_sha256"),
            (a.replace("It doesn't support pages behind a login.", ""), ready, "article_sha256"),
            (a, ready + " ", "materials_sha256"),
        ):
            with self.subTest(field=field):
                issues = audit(article, materials, policy=policy)["errors"]
                self.assertTrue(any(field in x for x in issues))

    def test_required_questions_cannot_be_skipped(self):
        for q in ("Q01", "Q04", "Q05", "Q09", "Q12", "Q13", "Q14"):
            row = f"| {q} | Not applicable | Checked: text; Reason: trial | | No |"
            changed = re.sub(rf"^\| {q} .*", row, m, flags=re.M)
            self.assertTrue(any(q in x for x in audit(a, changed)["errors"]), q)

    def test_optional_needs_reason(self):
        for proof, wrong in (("ok", True), ("Checked: mode and action; Reason: a trial text without a service", False)):
            changed = re.sub(r"^\| Q11 .*", f"| Q11 | Not applicable | {proof} | | No |", m, flags=re.M)
            self.assertEqual(any("Q11" in x for x in audit(a, changed)["errors"]), wrong)

    def test_url_with_parentheses(self):
        url = "https://example.org/eli/reg/2010/46(2)/oj"
        article = a.replace("https://novella.observer/en/terms", url)
        materials = m.replace("https://novella.observer/en/terms", url)
        self.assertEqual(audit(article, materials)["errors"], [])
        self.assertEqual(audit(article, materials)["sources"], 2)
        # An address that the source list doesn't have is still found, whole.
        lost = article.replace("https://novella.observer/en)", "https://example.org/a(1)b)", 1)
        self.assertTrue(any("https://example.org/a(1)b" in e for e in audit(lost, materials)["errors"]))

    def test_faq_answer_with_markdown_link(self):
        linked = "Save [your own copy](https://novella.observer/en) today."
        article = a.replace("Save your own copy today.", linked)
        self.assertEqual(audit(article, m)["errors"], [])
        answer = faq_node(article, "FAQ")["mainEntity"][1]["acceptedAnswer"]["text"]
        self.assertIn("Save your own copy today.", answer)
        self.assertNotIn("](", answer)
        bold = a.replace("Save your own copy today.", "**Save** your own copy today.")
        self.assertEqual(audit(bold, m)["errors"], [])
        self.assertNotIn("**", faq_node(bold, "FAQ")["mainEntity"][1]["acceptedAnswer"]["text"])

    def test_placeholder_in_q15(self):
        for name in ("not assigned", "(не назначен)", "TBD", "Not Assigned"):
            row = f"| Q15 | Yes | Reviewed by: {name}; Responsible: {name} | | No |"
            changed = re.sub(r"^\| Q15 .*", row, m, flags=re.M)
            errors = audit(a, changed, policy=POLICY)["errors"]
            self.assertTrue(any("placeholder" in e for e in errors), name)
        # The honest way to write it passes and blocks release.
        honest = ("| Q15 | Not checked | Reviewed by: not assigned; Responsible: not assigned; "
                  "who will assign: the owner | A person is named | Yes |")
        result = audit(a, re.sub(r"^\| Q15 .*", honest, m, flags=re.M), policy=POLICY)
        self.assertFalse(any("Q15" in e for e in result["errors"]))
        self.assertIn("Q15", result["blockers"])

    def test_cli_hashes_exact_bytes(self):
        run = subprocess.run([sys.executable, str(ROOT / "tools/check_article.py"),
                              str(A), str(M), "--fingerprints"], capture_output=True, check=True)
        result = json.loads(run.stdout)
        for name, path in (("article_sha256", A), ("materials_sha256", M)):
            self.assertEqual(result[name], hashlib.sha256(path.read_bytes()).hexdigest())

    def test_release(self):
        run = subprocess.run([sys.executable, str(ROOT / "tools/check_article.py"),
                              str(A), str(M), "--release"], capture_output=True)
        self.assertEqual(run.returncode, 2)
        self.assertFalse(json.loads(run.stdout)["declared_ready"])


if __name__ == "__main__":
    unittest.main()
