"""Offline checks for paired editorial Markdown files. Python 3.10+."""
import argparse
import hashlib
from collections import Counter
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit


# A stand-in where a person's name belongs. Such a row is "Not checked", not "Yes".
PLACEHOLDER = re.compile(r"not assigned|unassigned|to be assigned|tbd|tba|nobody|none|n/a|не назначен[аы]?")


def normalize(text):
    return " ".join(text.split())


def address_end(text, start):
    """End of a link address that begins at `start`: balanced parentheses, no spaces.

    Returns (end, closed). `end` is just after the closing parenthesis of the link.
    """
    depth, i = 1, start
    while i < len(text) and text[i] not in " \t\r\n":
        depth += (text[i] == "(") - (text[i] == ")")
        i += 1
        if depth == 0:
            return i, True
    return i, False


def link_addresses(text):
    """Addresses of the Markdown links `[label](https://...)`; parentheses inside an address are kept."""
    found = []
    for match in re.finditer(r"\]\((?=https?://)", text):
        end, closed = address_end(text, match.end())
        found.append(text[match.end():end - 1 if closed else end])
    return found


def plain_text(text):
    """What a reader sees: `[label](address)` becomes `label`, `**bold**` becomes `bold`."""
    out, pos = [], 0
    for match in re.finditer(r"\[([^\]]*)\]\((?=https?://)", text):
        if match.start() < pos:
            continue
        end, closed = address_end(text, match.end())
        if closed:
            out += [text[pos:match.start()], match.group(1)]
            pos = end
    return re.sub(r"\*\*([^*]+)\*\*", r"\1", "".join(out) + text[pos:])


def section(text, name):
    parts = re.split(r"^## +", text, flags=re.M)
    matches = [s.partition("\n")[2] for s in parts[1:]
               if s.partition("\n")[0].strip() == name]
    if len(matches) > 1:
        raise ValueError(f"Repeated section {name}")
    return matches[0] if matches else ""


def visible_faq(article, faq_title):
    pairs = []
    for item in re.split(r"^### +", section(article, faq_title), flags=re.M)[1:]:
        question, _, answer = item.partition("\n")
        pairs.append((normalize(plain_text(question)), normalize(plain_text(answer))))
    return pairs


def faq_node(article, title, language="en"):
    pairs = visible_faq(article, title)
    if not pairs or len(set(q for q, _ in pairs)) != len(pairs) or any(not q or not a for q, a in pairs):
        raise ValueError("The FAQ is empty, repeats a question or has an incomplete answer")
    return {"@type": "FAQPage", "inLanguage": language, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in pairs
    ]}


def fingerprints(article, materials):
    """Bind review to the exact UTF-8 contents, including line endings."""
    return {name: hashlib.sha256(value.encode("utf-8")).hexdigest()
            for name, value in (("article_sha256", article), ("materials_sha256", materials))}


def audit(article, materials, faq_title="FAQ", sources_title="Sources", *, policy=None, own_site=None):
    errors, blockers = [], []
    allowed = set()
    risk = None
    if policy is not None:
        risk = policy["risk"]
        names = policy["reviewers"]
        if type(risk) is not bool or not isinstance(names, list) or not all(
                isinstance(name, str) and name.strip() for name in names):
            raise ValueError("Need risk (true/false) and reviewers (a list of names)")
        allowed = {normalize(name).casefold() for name in names}
    rows = {}
    for line in materials.splitlines():
        if not line.startswith("|"):
            continue
        cells = [x.strip() for x in line.strip("|").split("|")]
        key = cells[0]
        if key in ("H1", "Description") or re.fullmatch(r"Q\d+", key):
            if key in rows:
                errors.append(f"Repeated row {key}")
            rows[key] = cells[1:]
    for i in range(1, 16 if "Q15" in rows else 15):
        key = f"Q{i:02}"
        row = rows.get(key, [])
        if len(row) != 4:
            errors.append(f"{key}: need one row with five fields")
            continue
        status, proof, todo, blocks = row
        if status not in ("Yes", "No", "Not checked", "Not applicable") or blocks not in ("Yes", "No"):
            errors.append(f"{key}: invalid status")
        if not proof or (status in ("No", "Not checked") and not todo):
            errors.append(f"{key}: no evidence or next step")
        if key in {"Q04", "Q05", "Q08", "Q15"} and status in {"No", "Not checked"}:
            if blocks != "Yes":
                errors.append(f"{key}: a critical check must block release")
        if status == "Not applicable":
            # This validator requires a JSON-LD graph, so Q13 always applies here.
            if key in {"Q01", "Q04", "Q05", "Q09", "Q12", "Q13", "Q14"}:
                errors.append(f"{key}: required check")
            elif key in ("Q08", "Q15") and risk is not False:
                errors.append(f"{key}: an exception needs risk=false")
            else:
                parts = proof.split(";", 1)
                if len(parts) != 2 or not all(
                        part.strip().startswith(prefix) and part.strip()[len(prefix):].strip()
                        for part, prefix in zip(parts, ("Checked:", "Reason:"))):
                    errors.append(f"{key}: state what was checked and the reason for the exception")
        if key == "Q15" and status == "Yes":
            for label in ("Reviewed by", "Responsible"):
                values = [normalize(piece.partition(":")[2]).casefold()
                          for piece in proof.split(";") if piece.partition(":")[0].strip() == label]
                if len(values) == 1 and PLACEHOLDER.fullmatch(values[0].strip(" ()[].")):
                    errors.append(f"Q15: the field \"{label}\" holds a placeholder; if nobody is assigned yet, "
                                  "set the row to \"Not checked\" and name who will assign")
                elif len(values) != 1 or values[0] not in allowed:
                    errors.append(f"Q15: the field \"{label}\" is not confirmed by the --reviewers list")
        if blocks == "Yes" or status in ("No", "Not checked"):
            blockers.append(key)
        if key == "Q04" and (status in ("Yes", "Not applicable") or blocks != "Yes") and re.search(
                r"^\|.*\[Q04:OPEN\]", materials, re.I | re.M):
            errors.append("Q04: an open gap in the register must block release")
    status_text = section(materials, "Status")
    if not status_text.strip():
        errors.append("No status section")
    if "trial text" in status_text.lower():
        blockers.append("trial mode")
    ready = status_text.strip().startswith("**Ready to publish")
    if "Q15" not in rows:
        blockers.append("Q15 is missing")
    if policy is not None:
        for field, actual in fingerprints(article, materials).items():
            if (ready or field in policy) and policy.get(field) != actual:
                errors.append(f"{field}: this version is not confirmed, a new review is needed")
    if ready and policy is None:
        blockers.append("No independent --reviewers card")
    if ready and blockers:
        errors.append("The ready status contradicts the blockers")

    blocks = re.findall(r"^```json[ \t]*\n(.*?)^```[ \t]*$", materials, re.M | re.S)
    if len(blocks) != 1:
        raise ValueError("Expected one JSON-LD block")
    graph = json.loads(blocks[0])["@graph"]

    def nodes(kind):
        return [obj for obj in graph if obj["@type"] == kind]

    page, = nodes("Article")
    h1s = re.findall(r"^# +(.+)$", article, re.M)
    if h1s != [page["headline"]] or rows.get("H1") != h1s:
        errors.append("H1 differs from the metadata row or headline")
    if rows.get("Description") != [page["description"]] or not page["description"].strip():
        errors.append("The description differs from JSON-LD or is empty")
    urls = [found[0] for line in section(article, sources_title).splitlines()
            if re.match(r"\d+\. +\[", line) and (found := link_addresses(line))]
    cited = [entry["url"] for entry in page["citation"]]
    if not urls or Counter(urls) != Counter(cited):
        errors.append("The source list differs from citation or is empty")

    body = article.split("## " + sources_title + "\n", 1)[0]
    inline = set(link_addresses(body))
    for url in sorted(inline - set(urls)):
        host = urlsplit(url).hostname or ""
        if own_site and (host == own_site or host.endswith("." + own_site)):
            continue
        errors.append(f"Link missing from the source list: {url}")
    pairs = visible_faq(article, faq_title)
    schema = [(normalize(item["name"]), normalize(item["acceptedAnswer"]["text"]))
              for group in nodes("FAQPage") for item in group["mainEntity"]]
    if not pairs or len(nodes("FAQPage")) != 1:
        errors.append("Expected a visible FAQ and one FAQPage")
    if len(set(q for q, _ in pairs)) != len(pairs):
        errors.append("The FAQ repeats a question")
    for q in sorted(set(dict(pairs)) | set(dict(schema))):
        if not dict(pairs).get(q) or dict(pairs).get(q) != dict(schema).get(q):
            errors.append(f"The FAQ differs from the markup: {q}")
    if len(nodes("FAQPage")) == 1 and nodes("FAQPage")[0].get("inLanguage") != page.get("inLanguage"):
        errors.append("The FAQ and article languages differ")
    if len(schema) != len(pairs):
        errors.append("The number of FAQ questions differs")
    return dict(errors=errors, blockers=blockers, faq=len(pairs), sources=len(urls),
                declared_ready=ready)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article", type=Path)
    parser.add_argument("materials", type=Path)
    parser.add_argument("--reviewers", type=Path, help="Trusted JSON review card for this article")
    parser.add_argument("--language", default="en")
    parser.add_argument("--faq", default="FAQ")
    parser.add_argument("--sources", default="Sources")
    parser.add_argument("--own-site", help="Domain whose links may stay out of the source list, such as example.com")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--fingerprints", action="store_true",
                      help="Print the SHA-256 of both files without setting a status")
    mode.add_argument("--release", action="store_true")
    mode.add_argument("--export-faq", action="store_true")
    args = parser.parse_args()
    if args.export_faq:
        try:
            node = faq_node(args.article.read_text(encoding="utf-8"), args.faq, args.language)
        except (ValueError, OSError) as exc:
            print(str(exc), file=sys.stderr)
            return 1
        print(json.dumps(node, ensure_ascii=False, indent=2))
        return 0
    try:
        article = args.article.read_bytes().decode("utf-8")
        materials = args.materials.read_bytes().decode("utf-8")
        if args.fingerprints:
            print(json.dumps(fingerprints(article, materials), indent=2))
            return 0
        policy = None
        if args.reviewers:
            policy = json.loads(args.reviewers.read_text(encoding="utf-8"))
            if not isinstance(policy, dict):
                raise ValueError("The card must be a JSON object")
        result = audit(article, materials, args.faq, args.sources, policy=policy, own_site=args.own_site)
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        print(json.dumps({"errors": [str(exc)]}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result["errors"]:
        return 1
    if args.release and (result["blockers"] or not result["declared_ready"]):
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
