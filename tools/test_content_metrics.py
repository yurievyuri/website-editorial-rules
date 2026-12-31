import unittest

from content_metrics import (breakeven, check_facts, compare_numbers, judge, make_key, numbers, overlap,
                             sample_size, tells)


def verdict(pair, order, winner, who="r1"):
    return {"pair": pair, "judge": who, "order": order, "winner": winner}


def values(text, decimal):
    return {v for v, _ in numbers(text, decimal)}


class TellsTests(unittest.TestCase):
    def test_leftovers_have_lines(self):
        result = tells("Clean line.\nSee https://a.example/?utm_source=chatgpt.com here. turn0search3")
        self.assertEqual([(p["line"], p["found"]) for p in result["problems"]],
                         [(2, "utm_source=chatgpt.com"), (2, "turn0search3")])

    def test_clean_text(self):
        result = tells("# Title\n\nShort one. This second sentence is quite a lot longer than the first.\n")
        self.assertEqual(result["problems"], [])
        self.assertEqual(result["sentences"], {"count": 2, "shortest": 2, "median": 11, "longest": 11,
                                               "longest_run_of_similar_length": 1})

    def test_bold_labels_and_even_pace(self):
        result = tells("- **Speed:** fast\n- **Price:** low\n\nOne two three. Four five six. Seven eight nine.\n")
        self.assertEqual((result["bold_spans"], result["bold_label_list_items"]), (2, 2))
        self.assertEqual(result["sentences"]["longest_run_of_similar_length"], 3)


    def test_strong_words_have_lines(self):
        text = ("# Il modo più sicuro\n\nSempre e solo qui. Lo capisci con certezza.\n"
                "It is the safest way. Just try; never always.\n")
        result = tells(text)
        self.assertEqual([(w["line"], w["found"]) for w in result["strong_words"]],
                         [(1, "Il modo più sicuro"), (3, "Sempre"), (3, "solo"), (3, "con certezza"),
                          (4, "the safest"), (4, "Just"), (4, "never"), (4, "always")])
        self.assertEqual(result["problems"], [])  # a hint for the editor, not a failure

    def test_strong_words_whole_words_only_and_no_code_or_links(self):
        text = ("Il maiale è isolato, lonely and justice.\n[a](https://a.example/just-never)\n"
                "```\nalways never\n```\nOnly after the code.\n")
        self.assertEqual([(w["line"], w["found"]) for w in tells(text)["strong_words"]], [(6, "Only")])


class OverlapTests(unittest.TestCase):
    def test_same_text(self):
        text = "one two three four five six seven"
        self.assertEqual(overlap(text, text)["resemblance"], 1)

    def test_fragment_is_contained(self):
        short = "one two three four five six"
        result = overlap(short, "zero " + short + " seven eight nine")
        self.assertEqual(result["first_in_second"], 1)
        self.assertLess(result["second_in_first"], 1)
        self.assertEqual(result["longest_shared"][0]["words"], 6)

    def test_different_texts(self):
        result = overlap("a b c d e f", "g h i j k l")
        self.assertEqual((result["resemblance"], result["longest_shared"]), (0, []))

    def test_links_and_code_do_not_count(self):
        a = "one two [three](https://a.example/x) four five\n```json\n{\"k\": 1}\n```\n"
        self.assertEqual(overlap(a, "One two three four five.")["resemblance"], 1)

    def test_text_without_spaces(self):
        self.assertEqual(overlap("今日は天気がいい", "今日は天気がいい")["resemblance"], 1)
        self.assertGreater(overlap("今日は天気がいい", "明日は天気がいい")["resemblance"], 0)

    def test_short_text(self):
        with self.assertRaises(ValueError):
            overlap("one two", "one two three four five")


class NumberTests(unittest.TestCase):
    def test_locales(self):
        self.assertEqual(values("20 968 Pers., 1,09 g", ","), {"20968", "1.09"})
        self.assertEqual(values("20,968 people, 1.09 g", "."), {"20968", "1.09"})
        self.assertEqual(values("20.968 Personen, 1,09 g", ","), {"20968", "1.09"})

    def test_missed_correction(self):
        result = compare_numbers("190 segundos, 13 menos", "181 segundos, 22 menos", ",", ",")
        self.assertEqual(result["only_in_first"], ["13", "190"])
        self.assertEqual(result["only_in_second"], ["181", "22"])

    def test_list_numbers_and_urls_are_ignored(self):
        self.assertEqual(values("1. Text [link](https://e.example/2024) 7", "."), {"7"})

    def test_sign(self):
        self.assertEqual(values("-3,5% y \u22123,3 ms", ","), {"-3.5", "-3.3"})
        self.assertEqual(values("1-38, 11–19 and UTF-8", "."), {"1", "38", "11", "19", "8"})

    def test_same_value_written_differently(self):
        result = compare_numbers("3,50", "3.5", ",", ".")
        self.assertEqual((result["only_in_first"], result["only_in_second"]), ([], []))
        self.assertEqual(result["precision_differs"], ["3.5"])

    def test_repeats(self):
        self.assertEqual(compare_numbers("30 and 30", "30", ".", ".")["count_differs"], {"30": [2, 1]})

    def test_other_digits(self):
        self.assertEqual(values("١٢٫٥", "."), {"12.5"})

    def test_grouping(self):
        self.assertEqual(values("1.234,50", ","), values("1,234.50", "."))


class FactTests(unittest.TestCase):
    text = "After water 203 s, after alcohol **181** s.\n\nThe gap is 22 seconds, about 11%.\n"

    def check(self, quote, value, text=None, decimal="."):
        row = {"id": "F1", "file": "a.md", "quote": quote, "value": value, "decimal": decimal}
        return [p["problem"] for p in check_facts([row], lambda _: text or self.text)["problems"]]

    def test_right_place(self):
        self.assertEqual(self.check("after alcohol {} s", "181"), [])
        self.assertEqual(self.check("about {}%", "11"), [])

    def test_changed_number(self):
        self.assertEqual(self.check("after alcohol {} s", "181", self.text.replace("181", "191")), ["found 191"])

    def test_numbers_swapped_inside_a_line(self):
        swapped = "After water 181 s, after alcohol 203 s."
        self.assertEqual(self.check("after alcohol {} s", "181", swapped), ["found 203"])

    def test_changed_unit(self):
        for unit in ("min", "sm"):
            text = f"After alcohol 181 {unit}"
            self.assertEqual(self.check("after alcohol {} s", "181", text), ["quote found 0 times"])

    def test_quote_is_not_unique(self):
        self.assertEqual(self.check("after alcohol {} s", "181", self.text * 2), ["quote found 2 times"])

    def test_locale_sign_and_code(self):
        self.assertEqual(self.check("change {}%", "-3.5", "Change \u22123,50%".replace(",", ".")), [])
        self.assertEqual(self.check("peso {} kg", "1,5", "Peso ١٫٥ kg", ","), [])
        self.assertEqual(self.check('"text": "{} days"', "7", '```json\n{"text": "7 days"}\n```\n'), [])

    def test_bad_rows(self):
        for quote, value in (("no slot", "1"), ("{} and {}", "1"), ("{}", "1"), ("about {}", "one")):
            with self.assertRaises(ValueError):
                self.check(quote, value)


class PlanTests(unittest.TestCase):
    def test_breakeven(self):
        self.assertEqual(breakeven(240, 0.02, 30, languages=7),
                         {"visits_per_language": 400, "visits_total": 2800,
                          "visits_per_language_per_month": 34})

    def test_breakeven_needs_conversion(self):
        with self.assertRaises(ValueError):
            breakeven(240, 0, 30)

    def test_sample_size(self):
        # Textbook case: 50% against 60%, 5% error, 80% power, unpooled formula.
        self.assertEqual(sample_size(0.5, 0.6)["per_variant"], 385)

    def test_weeks(self):
        self.assertEqual(sample_size(0.5, 0.6, weekly=100)["weeks"], 8)


class JudgeTests(unittest.TestCase):
    def test_stable_win(self):
        result = judge([verdict("1", "AB", "first"), verdict("1", "BA", "second")])
        self.assertEqual(result["wins"], {"A": 1, "B": 0})

    def test_position_bias_is_not_a_win(self):
        result = judge([verdict("1", "AB", "first"), verdict("1", "BA", "first")])
        self.assertEqual((result["undecided"], result["by_pair"]["1"]["unstable"]), (1, 1))
        self.assertIsNone(result["p_value"])

    def test_one_stable_judge_does_not_decide_for_unstable_ones(self):
        rows = [verdict("1", "AB", "first"), verdict("1", "BA", "second")]
        rows += [verdict("1", o, "first", who) for who in ("r2", "r3") for o in ("AB", "BA")]
        self.assertEqual(judge(rows)["wins"], {"A": 0, "B": 0})

    def test_missing_swap(self):
        result = judge([verdict("1", "AB", "first")])
        self.assertEqual((result["by_pair"]["1"]["missing_swap"], result["undecided"]), (1, 1))
        self.assertEqual(result["incomplete_pairs"], ["1"])

    def test_missing_swap_stays_in_the_denominator(self):
        rows = [verdict("1", "AB", "first"), verdict("1", "BA", "second"), verdict("1", "AB", "first", "r2")]
        self.assertEqual(judge(rows)["wins"], {"A": 0, "B": 0})

    def test_p_value_is_exact(self):
        for wins, losses, expected in ((5, 0, 0.0625), (6, 0, 0.03125), (12, 0, 0.00048828125), (5, 1, 0.21875)):
            rows = []
            for i in range(wins + losses):
                ab, ba = ("first", "second") if i < wins else ("second", "first")
                rows += [verdict(str(i), "AB", ab), verdict(str(i), "BA", ba)]
            self.assertEqual(judge(rows)["p_value"], expected)

    def test_key_restores_conditions(self):
        key = [{"pair": "1", "A": "short", "B": "full"}, {"pair": "2", "A": "full", "B": "short"}]
        rows = [verdict("1", "AB", "first"), verdict("1", "BA", "second"),
                verdict("2", "AB", "second"), verdict("2", "BA", "first")]
        self.assertEqual(judge(rows, key)["wins"], {"full": 0, "short": 2})
        with self.assertRaises(ValueError):
            judge([verdict("3", "AB", "first")], key)

    def test_repeated_pair_in_key(self):
        key = [{"pair": "1", "A": "short", "B": "full"}, {"pair": "1", "A": "full", "B": "short"}]
        with self.assertRaises(ValueError):
            judge([verdict("1", "AB", "first"), verdict("1", "BA", "second")], key)

    def test_pair_without_verdicts_is_reported(self):
        key = [{"pair": p, "A": "short", "B": "full"} for p in "12"]
        result = judge([verdict("1", "AB", "first"), verdict("1", "BA", "second")], key)
        self.assertEqual((result["pairs"], result["incomplete_pairs"], result["p_value"]), (2, ["2"], None))

    def test_quorum(self):
        rows = [verdict("1", o, w, who) for who in ("r1", "r2", "r3")
                for o, w in (("AB", "first"), ("BA", "second"))]
        self.assertEqual(judge(rows[:4], quorum=3)["wins"], {"A": 0, "B": 0})
        self.assertEqual(judge(rows, quorum=3)["wins"], {"A": 1, "B": 0})

    def test_condition_may_be_called_tie(self):
        key = [{"pair": "1", "A": "tie", "B": "unstable"}]
        result = judge([verdict("1", "AB", "first"), verdict("1", "BA", "second")], key)
        self.assertEqual(result["wins"], {"tie": 1, "unstable": 0})

    def test_random_key_is_balanced(self):
        key = make_key(6, ["short", "full"])
        self.assertEqual(sum(row["A"] == "short" for row in key), 3)
        self.assertTrue(all({row["A"], row["B"]} == {"short", "full"} for row in key))

    def test_bad_rows(self):
        for rows in ([], [verdict("1", "XX", "first")], [{"pair": "1"}],
                     [verdict("1", "AB", "first")] * 2):
            with self.assertRaises(ValueError):
                judge(rows)


if __name__ == "__main__":
    unittest.main()
