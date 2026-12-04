# Questions

`questions.csv` holds the public questions and their answer keys. It opens in Excel or Google Sheets.

| Column | Meaning |
|---|---|
| `id` | Q001, Q002 and so on |
| `type` | Fact, Calculation, Scenario, Outdated-law trap or Hand-off |
| `topic` | The area of the law, such as leave or gratuity |
| `question` | The question, worded the way an HR person or employee would ask it |
| `answer` | The answer key; calculations show the working and the final figure in AED |
| `articles` | The articles the key relies on |
| `quote` | The exact words of those articles, from the official English text |
| `source` | The text file in `sources/text/` the quote comes from |
| `status` | `draft`, `checked` (by me against the text) or `reviewed` (by a lawyer) |
| `old_law_differs` | `yes` if the 1980 law gave a different answer, with a short note |

Every quote is checked word for word against the official text by `scripts/check_questions.py`. All names,
employers and figures in the questions are invented.

The 25 held-back questions are not here. Their SHA-256 fingerprint is published before edition 1 is run.
