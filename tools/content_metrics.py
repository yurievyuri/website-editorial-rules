"""Offline article metrics for any language and any CMS. Python 3.10+, no dependencies.

Every command reads plain text or Markdown and prints JSON.
The numbers support an editor's decision; none of them is a quality score.
"""
import argparse
from collections import Counter
import csv
from decimal import Decimal, InvalidOperation
import json
import math
from pathlib import Path
import random
import re
from statistics import NormalDist
import sys
import unicodedata

# Scripts written without spaces between words are compared by character.
UNSPACED = "\u0e00-\u0eff\u1780-\u17ff\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff"
TOKEN = re.compile(rf"[{UNSPACED}]|[^\W{UNSPACED}]+")
SIGN = r"(?:(?<![^\s(\[«\"])[-\u2212](?=\d))?"  # a hyphen inside a range such as 1-38 is not a minus
NUMBER = re.compile(SIGN + r"(?:\d{1,3}(?:[ \u00a0\u202f'’]\d{3})+(?:[.,]\d+)?(?!\d)|\d+(?:[.,]\d+)*)")


def plain(text, keep_code=False):
    """Drop code blocks, link targets and Markdown marks, keep what a reader sees."""
    if not keep_code:
        text = re.sub(r"^```.*?^```[ \t]*$", " ", text, flags=re.M | re.S)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"^\s*\d+[.)]\s+", "", text, flags=re.M)
    return re.sub(r"[*_`#>|]", " ", text)


def tokens(text):
    return TOKEN.findall(plain(text).casefold())


def overlap(first, second, size=5, examples=5):
    """Shared word sequences: resemblance and containment (Broder, 1997)."""
    if size < 1:
        raise ValueError("shingle size must be at least 1")
    a, b = tokens(first), tokens(second)
    if min(len(a), len(b)) < size:
        raise ValueError(f"both texts need at least {size} words")

    def shingles(words):
        return [tuple(words[i:i + size]) for i in range(len(words) - size + 1)]

    list_a, set_b = shingles(a), set(shingles(b))
    set_a = set(list_a)
    shared = set_a & set_b
    runs, start = [], None
    for i, item in enumerate(list_a + [None]):
        if item in set_b:
            start = i if start is None else start
        elif start is not None:
            runs.append(a[start:i - 1 + size])
            start = None
    runs.sort(key=len, reverse=True)
    return {
        "shingle_size": size,
        "resemblance": round(len(shared) / len(set_a | set_b), 3),
        "first_in_second": round(len(shared) / len(set_a), 3),
        "second_in_first": round(len(shared) / len(set_b), 3),
        "longest_shared": [{"words": len(r), "text": " ".join(r[:40])} for r in runs[:examples]],
    }


def ascii_digits(text, decimal):
    """Write the digits of any script as 0-9 and Arabic separators as this locale's marks."""
    text = "".join(str(unicodedata.decimal(c)) if unicodedata.category(c) == "Nd" else c for c in text)
    return text.replace("\u066b", decimal).replace("\u066c", "," if decimal == "." else ".")


def numbers(text, decimal, keep_code=False):
    """Every number a reader sees as (value, digits after the decimal mark)."""
    if decimal not in (".", ","):
        raise ValueError("decimal mark must be '.' or ','")
    group = "," if decimal == "." else "."
    found = []
    for raw in NUMBER.findall(plain(ascii_digits(text, decimal), keep_code)):
        value = re.sub(r"[ \u00a0\u202f'’]", "", raw).replace("\u2212", "-")
        if re.fullmatch(rf"-?\d{{1,3}}(?:{re.escape(group)}\d{{3}})+(?:{re.escape(decimal)}\d+)?", value):
            value = value.replace(group, "")
        value = value.replace(",", ".")
        try:
            places = len(value.partition(".")[2])
            found.append((format(Decimal(value).normalize(), "f"), places))
        except InvalidOperation:  # a date or a version such as 2.08.2026
            found.append((value, 0))
    return found


def compare_numbers(first, second, decimal_first, decimal_second):
    a, b = numbers(first, decimal_first), numbers(second, decimal_second)
    count_a, count_b = Counter(v for v, _ in a), Counter(v for v, _ in b)
    shared = count_a.keys() & count_b.keys()
    places = {v: ({p for x, p in a if x == v}, {p for x, p in b if x == v}) for v in shared}
    return {
        "only_in_first": sorted(count_a.keys() - count_b.keys()),
        "only_in_second": sorted(count_b.keys() - count_a.keys()),
        "shared": len(shared),
        "count_differs": {v: [count_a[v], count_b[v]] for v in sorted(shared) if count_a[v] != count_b[v]},
        "precision_differs": sorted(v for v in shared if places[v][0] != places[v][1]),
    }


def check_facts(rows, load):
    """Find each fact in its own phrase. Columns: id, file, quote, value, decimal.

    `quote` holds {} where the number stands: "after alcohol {} seconds". The words around
    it bind the number to its label and unit, so a swap or a new unit is a mismatch.
    The phrase must occur exactly once in the file.
    """
    problems, checked = [], 0
    for line, row in enumerate(rows, 2):
        try:
            key, name, quote, value, decimal = (row[c].strip() for c in ("id", "file", "quote", "value", "decimal"))
        except (KeyError, AttributeError):
            raise ValueError(f"line {line}: need id, file, quote, value, decimal") from None
        expected = numbers(value, decimal)
        if not key or quote.count("{}") != 1 or len(expected) != 1 or not re.search(r"\w", quote):
            raise ValueError(f"line {line}: need an id, a quote with one {{}} among words, and one number")
        checked += 1

        def flat(text):
            return " ".join(plain(ascii_digits(text, decimal), keep_code=True).casefold().split())

        before, after = flat(quote).split("{}")
        pattern = re.compile(rf"(?<!\w){re.escape(before)}(?P<number>{NUMBER.pattern}){re.escape(after)}(?!\w)")
        found = [m["number"] for x in load(name).splitlines() for m in pattern.finditer(flat(x))]
        if len(found) != 1:
            problem = f"quote found {len(found)} times"
        elif numbers(found[0], decimal)[0][0] != expected[0][0]:
            problem = f"found {found[0]}"
        else:
            continue
        problems.append({"id": key, "file": name, "quote": quote, "value": value, "problem": problem})
    if not checked:
        raise ValueError("no facts")
    return {"checked": checked, "problems": problems}


# Traces a chat interface leaves in pasted text. They do not depend on the article's language.
LEFTOVERS = re.compile(r"oaicite|contentReference|turn\d+(?:search|view|news|fetch)\d+|utm_source=(?:chatgpt\.com|openai)"
                       r"|\[oai_citation|\[cite(?:_start|:\s*\d)|INSERT_[A-Z_]*(?:URL|HERE)[A-Z_]*|grok_card")
# Words that make a claim stronger than most sources allow. A hint for the editor, never a ban:
# "never" is right when the source says "never". Italian and English only, add a language as needed.
STRONG = re.compile(r"(?<!\w)(?:il modo più sicuro|con certezza|sempre|mai|solo|basta"
                    r"|the safest|always|never|only|just)(?!\w)", re.I)
SENTENCE_END = re.compile(r"(?<=[.!?\u2026])\s+|(?<=[\u3002\uff01\uff1f])")


def tells(text):
    """Chat leftovers, strong words, bold habits and sentence pace. Counts for an editor, not a verdict on authorship."""
    body = re.sub(r"^```.*?^```[ \t]*$", "", text, flags=re.M | re.S)
    problems = [{"line": n, "found": m.group()} for n, line in enumerate(text.splitlines(), 1)
                for m in LEFTOVERS.finditer(line)]
    strong, fenced = [], False
    for n, line in enumerate(text.splitlines(), 1):
        fenced ^= bool(re.match(r"```", line))
        if not fenced and not line.startswith("```"):
            strong += [{"line": n, "found": m.group()} for m in STRONG.finditer(re.sub(r"\]\([^)]*\)", "]", line))]
    lengths = []
    for line in body.splitlines():  # headings, tables and lists have their own pace
        if re.match(r"\s*(?:#|\||[-*+]\s|\d+[.)]\s|$)", line):
            continue
        lengths += [n for n in (len(tokens(s)) for s in SENTENCE_END.split(line)) if n]
    run = longest = 0
    for i, n in enumerate(lengths):
        run = run + 1 if i and abs(n - lengths[i - 1]) <= 2 else 1
        longest = max(longest, run)
    ordered = sorted(lengths)
    return {
        "problems": problems,
        "strong_words": strong,
        "bold_spans": len(re.findall(r"\*\*[^*\n]+\*\*", body)),
        "bold_label_list_items": len(re.findall(r"^\s*(?:[-*+]|\d+[.)])\s+\*\*[^*\n]+\*\*", body, flags=re.M)),
        "sentences": {"count": len(lengths),
                      "shortest": ordered[0] if ordered else 0,
                      "median": ordered[len(ordered) // 2] if ordered else 0,
                      "longest": ordered[-1] if ordered else 0,
                      "longest_run_of_similar_length": longest},
    }


def breakeven(cost, conversion, value, languages=1, months=12):
    """Visits needed to pay back one article. It is a threshold, not a forecast."""
    if cost < 0 or value <= 0 or not 0 < conversion <= 1 or languages < 1 or months <= 0:
        raise ValueError("cost >= 0, value > 0, 0 < conversion <= 1, languages >= 1, months > 0")
    visits = cost / (conversion * value)
    return {"visits_per_language": math.ceil(visits),
            "visits_total": math.ceil(visits * languages),
            "visits_per_language_per_month": math.ceil(visits / months)}


def sample_size(base, target, alpha=0.05, power=0.8, weekly=None):
    """Visitors per variant for a two-sided comparison of two proportions."""
    if not (0 < base < 1 and 0 < target < 1) or base == target:
        raise ValueError("base and target are different shares between 0 and 1")
    if not (0 < alpha < 1 and 0 < power < 1) or (weekly is not None and weekly <= 0):
        raise ValueError("alpha and power are between 0 and 1, weekly is positive")
    z = NormalDist().inv_cdf
    spread = base * (1 - base) + target * (1 - target)
    size = math.ceil((z(1 - alpha / 2) + z(power)) ** 2 * spread / (base - target) ** 2)
    result = {"per_variant": size, "total": 2 * size}
    if weekly:
        result["weeks"] = math.ceil(2 * size / weekly)
    return result


def make_key(pairs, conditions):
    """Randomly hide two conditions behind A and B, each one A in half of the pairs."""
    if pairs < 1 or len(set(conditions)) != 2:
        raise ValueError("need at least one pair and two different conditions")
    rng = random.SystemRandom()
    first, second = rng.sample(list(conditions), 2)
    sides = [(first, second) if i % 2 else (second, first) for i in range(pairs)]
    rng.shuffle(sides)
    return [{"pair": str(i), "A": a, "B": b} for i, (a, b) in enumerate(sides, 1)]


def read_key(rows):
    """Map each pair to its hidden conditions and refuse a key that could change the winner."""
    sides = {}
    for line, row in enumerate(rows, 2):
        try:
            pair, side = row["pair"].strip(), {"A": row["A"].strip(), "B": row["B"].strip()}
        except (KeyError, AttributeError):
            raise ValueError(f"key line {line}: need pair, A, B") from None
        if not pair or not all(side.values()) or side["A"] == side["B"]:
            raise ValueError(f"key line {line}: bad value")
        if pair in sides:
            raise ValueError(f"key line {line}: repeated pair {pair}")
        sides[pair] = side
    if len({frozenset(side.values()) for side in sides.values()}) != 1:
        raise ValueError("the key must name the same two conditions in every pair")
    return sides


def judge(rows, key=None, quorum=1):
    """Tally blind pair comparisons. A win counts only if it survives swapping the order.

    Columns: pair, judge, order (AB or BA), winner (first, second or tie).
    A key with columns pair, A, B turns the letters back into conditions.
    A pair is won by more than half of its judges; a judge with a missing order still counts
    as a judge. Below the quorum of complete judges a pair has no winner.
    """
    if quorum < 1:
        raise ValueError("quorum must be at least 1")
    sides = read_key(key) if key is not None else None
    names = sorted(next(iter(sides.values())).values()) if sides else ["A", "B"]
    votes = {}
    for line, row in enumerate(rows, 2):
        try:
            pair, who = row["pair"].strip(), row["judge"].strip()
            order, winner = row["order"].strip().upper(), row["winner"].strip().lower()
        except (KeyError, AttributeError):
            raise ValueError(f"line {line}: need pair, judge, order, winner") from None
        if not pair or not who or order not in ("AB", "BA") or winner not in ("first", "second", "tie"):
            raise ValueError(f"line {line}: bad value")
        if sides and pair not in sides:
            raise ValueError(f"line {line}: pair {pair} is not in the key")
        if order in votes.setdefault((pair, who), {}):
            raise ValueError(f"line {line}: repeated order for {pair}, {who}")
        votes[pair, who][order] = "tie" if winner == "tie" else order[winner == "second"]
    if not votes:
        raise ValueError("no verdicts")
    details = {pair: {"votes": dict.fromkeys(names, 0), "tie": 0, "unstable": 0, "missing_swap": 0}
               for pair in (sides or dict.fromkeys(pair for pair, _ in votes))}
    for (pair, _), vote in votes.items():
        detail = details[pair]
        if len(vote) < 2:
            detail["missing_swap"] += 1
        elif vote["AB"] != vote["BA"]:
            detail["unstable"] += 1
        elif vote["AB"] == "tie":
            detail["tie"] += 1
        else:
            detail["votes"][sides[pair][vote["AB"]] if sides else vote["AB"]] += 1
    wins, incomplete = dict.fromkeys(names, 0), []
    for pair, detail in details.items():
        complete = sum(detail["votes"].values()) + detail["tie"] + detail["unstable"]
        if complete < quorum or detail["missing_swap"]:
            incomplete.append(pair)
        if complete >= quorum:
            for name in names:
                wins[name] += detail["votes"][name] * 2 > complete + detail["missing_swap"]
    decided = sum(wins.values())
    tail = sum(math.comb(decided, k) for k in range(min(wins.values()) + 1)) / 2 ** decided
    return {"pairs": len(details), "wins": wins, "undecided": len(details) - decided,
            "incomplete_pairs": incomplete,
            "p_value": min(1.0, 2 * tail) if decided and not incomplete else None, "by_pair": details}


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


def table(path):
    return list(csv.DictReader(read(path).splitlines()))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("overlap", help="shared word sequences of two texts in one language")
    p.add_argument("first")
    p.add_argument("second")
    p.add_argument("--size", type=int, default=5)

    p = sub.add_parser("numbers", help="numbers that differ between two versions")
    p.add_argument("first")
    p.add_argument("second")
    p.add_argument("--decimal", nargs=2, default=[".", "."], metavar=("FIRST", "SECOND"))

    p = sub.add_parser("tells", help="chat leftovers, strong words, bold habits and sentence pace of one text")
    p.add_argument("file")

    p = sub.add_parser("breakeven", help="visits that pay back an article")
    p.add_argument("--cost", type=float, required=True, help="cost of one language version")
    p.add_argument("--conversion", type=float, required=True, help="share of visits with the main action")
    p.add_argument("--value", type=float, required=True, help="margin from one main action")
    p.add_argument("--languages", type=int, default=1)
    p.add_argument("--months", type=float, default=12)

    p = sub.add_parser("sample", help="visitors needed to compare two shares")
    p.add_argument("--base", type=float, required=True)
    p.add_argument("--target", type=float, required=True)
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--power", type=float, default=0.8)
    p.add_argument("--weekly", type=float, help="visitors per week for both variants together")

    p = sub.add_parser("facts", help="check that every listed number stands in its phrase")
    p.add_argument("file", help="CSV; file names in it are relative to its folder")

    p = sub.add_parser("key", help="print a random key for a blind comparison as CSV")
    p.add_argument("--pairs", type=int, required=True)
    p.add_argument("--conditions", nargs=2, required=True)

    p = sub.add_parser("judge", help="tally blind pair comparisons from a CSV file")
    p.add_argument("file")
    p.add_argument("--key", help="CSV printed by the key command")
    p.add_argument("--quorum", type=int, default=1, help="judges needed in both orders for every pair")

    args = parser.parse_args(argv)
    try:
        if args.command == "overlap":
            result = overlap(read(args.first), read(args.second), args.size)
        elif args.command == "numbers":
            result = compare_numbers(read(args.first), read(args.second), *args.decimal)
        elif args.command == "tells":
            result = tells(read(args.file))
        elif args.command == "breakeven":
            result = breakeven(args.cost, args.conversion, args.value, args.languages, args.months)
        elif args.command == "sample":
            result = sample_size(args.base, args.target, args.alpha, args.power, args.weekly)
        elif args.command == "facts":
            folder = Path(args.file).parent
            result = check_facts(table(args.file), lambda name: read(folder / name))
        elif args.command == "key":
            writer = csv.DictWriter(sys.stdout, ["pair", "A", "B"], lineterminator="\n")
            writer.writeheader()
            writer.writerows(make_key(args.pairs, args.conditions))
            return 0
        else:
            result = judge(table(args.file), table(args.key) if args.key else None, args.quorum)
    except (OSError, ValueError, KeyError, AttributeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result.get("problems") else 0


if __name__ == "__main__":
    sys.exit(main())
