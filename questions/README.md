# Questions

The public questions and their answer keys are in `questions.csv`, which opens in Excel or Google Sheets.

| Column | Meaning |
|---|---|
| `id` | Q001, Q002 and so on |
| `type` | Fact, Calculation, Scenario, Outdated-law trap or Hand-off |
| `topic` | The area of the law, such as leave or gratuity |
| `question` | The question, worded the way an HR person or employee would ask it |
| `answer` | The answer key. Calculations show the working and the final figure in AED |
| `articles` | The articles the key relies on |
| `quote` | The exact words of those articles, from the official English text |
| `source` | The file in `sources/text/` the quote comes from |
| `status` | `draft`, `checked` (by me, against the text) or `reviewed` (a second read against the text, every flag resolved) |
| `old_law_differs` | `yes` with a short note if the 1980 law gave a different answer, `no` if it didn't, or `unchecked` until I've checked it against the 1980 text |

`scripts/check_questions.py` checks every quote word for word against the official text. Names, employers and
figures in the questions are all made up.

The 25 held-back questions aren't here. Their SHA-256 fingerprint goes up before edition 1 is run.
