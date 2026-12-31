# Measuring articles

`content_metrics.py` reads plain text or Markdown and prints JSON. It needs Python 3.10 or newer, no network and no packages. The article's language, the site and the model that wrote it don't matter. For why each measure is useful, see [Measuring quality](../guides/QUALITY.md).

```sh
python3 tools/content_metrics.py overlap one.md two.md
python3 tools/content_metrics.py numbers es.md en.md --decimal , .
python3 tools/content_metrics.py tells article.md
python3 tools/content_metrics.py breakeven --cost 240 --conversion 0.02 --value 30 --languages 7
python3 tools/content_metrics.py sample --base 0.02 --target 0.04 --weekly 500
python3 tools/content_metrics.py facts facts.csv
python3 tools/content_metrics.py key --pairs 6 --conditions short full > key.csv
python3 tools/content_metrics.py judge verdicts.csv --key key.csv --quorum 3
python3 -m unittest discover -s tools
```

| Command | What it answers | What it doesn't see |
|---|---|---|
| `overlap` | What share of five-word sequences match, and where the longest matches are | Retelling in other words, and translation |
| `numbers` | Which numbers are in only one of two versions, and where the count of repeats or the precision differs. `--decimal` sets the decimal mark of the first and second | Numbers in words, unit conversion, a correct number in the wrong place |
| `facts` | Whether each listed number stands in its own phrase and with the same unit | Facts not in the list, and the meaning around the number |
| `tells` | Traces of a chat interface with their lines, words that claim more than a source usually says (`strong_words`: *always, never, only, just, the safest* and their Italian equivalents, with their lines; a hint, not a failure), the number of bold spans and bold-label list items, and how long the sentences are, with the longest run of similar length | Phrases and meaning, and who wrote the text. In scripts without spaces, length is counted in characters |
| `breakeven` | How many visits pay for the article | Whether those visits will come |
| `sample` | How many people you need to tell one rate from another | Season and imbalance between groups |
| `key` | A random, balanced assignment of two conditions to texts A and B | Whether the texts themselves give the condition away |
| `judge` | Whose text won a blind comparison with swapped order | The quality of the judges |

**`judge`** needs a CSV with the columns `pair,judge,order,winner`. Write `AB` or `BA` in `order`, and `first`, `second` or `tie` in `winner`. Each judge rates the pair in both orders. A pair is won by the text that more than half of the judges chose stably. A key with the columns `pair,A,B` gives the letters their conditions back.

A repeated pair in the key is an error. `--quorum 3` requires three judges with both orders. A missing order doesn't reduce the number of judges. While any pair is incomplete, p isn't printed.

**`facts`** needs a CSV with the columns `id,file,quote,value,decimal`. In `quote`, write a phrase from the text with `{}` in place of the number: "after alcohol {} seconds". The words around it tie the number to its label and unit, so swapping two numbers or changing seconds to minutes counts as an error. The phrase must occur exactly once in the file. Write derived numbers as separate rows with the same ID.

Exit code 0 means the calculation finished, 1 means bad data, a fact that doesn't match or a chat leftover, 2 means a wrong argument. The script sets no thresholds for "good" or "bad".
