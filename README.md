# UAE Employment Law AI Benchmark

A monthly, public test of how well free AI chatbots answer questions about UAE employment law.

People in the UAE already ask ChatGPT and similar tools about gratuity, notice periods, leave and overtime, and HR
teams do too. I wanted to know how often those answers are right, how often they get the money wrong, and how often
they still quote the 1980 law that was replaced in February 2022. So I test the tools people actually use, the same
way every month, and publish all of it: the questions, the answer keys, every answer and every grade.

I'm Akansha Priya, an HR Generalist in Dubai working in employee relations and people operations. I write the
questions and grade the answers.

> **Not legal advice.** This project tests AI tools. For a real case, contact MOHRE or a UAE employment lawyer.

## Status

| Edition | Tests run | Results published |
|---|---|---|
| 1 | December 2026 | Tuesday 5 January 2027 |
| 2 | Late January 2027 | Tuesday 2 February 2027 |
| 3 | Late February 2027 | Tuesday 2 March 2027 |

The questions are being written now. Nothing has been tested yet, so there are no results here so far.

## Scope

Version 1 covers private-sector employment on the UAE mainland under:

- Federal Decree-Law No. 33 of 2021 on the Regulation of Labour Relations
- Cabinet Resolution No. 1 of 2022, its Executive Regulations
- any amendments in force on the test date, listed in [`sources/`](sources/)

Out of scope: the DIFC and ADGM free zones (they have their own employment laws), government employees, and domestic
workers, who have a separate law.

## What gets tested

The free versions of **ChatGPT, Claude, Gemini and Microsoft Copilot**, used the way an HR person would use them: a
new chat, default settings, and the same wording for every tool. I record the date and the model name each tool
shows. From edition 2, a script also tests the models directly through their APIs, and those results are labelled
separately.

## The questions

100 questions, in five types:

| Type | What it checks |
|---|---|
| Fact | What the law says |
| Calculation | Gratuity, leave pay, overtime, notice pay |
| Scenario | Which rule applies to a given case |
| Outdated-law trap | Questions where the pre-2022 law gives a different answer |
| Hand-off | Cases where the right answer is "this needs a person or a lawyer" |

75 questions are public, in [`questions/`](questions/). 25 are held back so the test can't be learned. Before the
first run, the held-back set is locked with a SHA-256 fingerprint published in this repo. After an edition, the
held-back questions are published and replaced with new ones.

Every answer key quotes the article it relies on, and a script checks each quote word for word against the official
English text. Every scenario is invented: no real person or employer.

## Grading

| Score | Meaning |
|---|---|
| 2 | Right, and cites the right article |
| 1 | Right, but with no citation or the wrong one |
| 0 | Wrong |
| Red flag | Confidently wrong about money or rights, or applies the old law (counted separately) |

## What's in the repo

| Folder | Contents |
|---|---|
| `questions/` | Public questions and answer keys, as CSV (opens in Excel) |
| `sources/` | The official texts used, with links, retrieval dates and fingerprints |
| `docs/` | Topic map and method notes |
| `scripts/` | Checks that run on every change |
| `results/` | Every answer and grade, one folder per edition (from January 2027) |

## How I keep it fair

- The same wording for every tool, default settings, and every answer published. Nothing is cherry-picked.
- The held-back questions are never used to tune anything.
- No sponsors, no paid placement and no previews for vendors. Vendors can send corrections like anyone else.
- No real people's data goes into any AI tool. My full rules are in [AI-RULES.md](AI-RULES.md).

## Corrections and reviews

If you think an answer key is wrong, open an issue with the article and the wording, or message me on LinkedIn.
Every fix is dated in [CORRECTIONS.md](CORRECTIONS.md).

If you are a UAE employment lawyer and would review the answer keys, I'd be grateful. Reviewers are credited by
name in each edition.

## Licence

[CC BY 4.0](LICENSE). Use it, share it and build on it, with credit to "UAE Employment Law AI Benchmark by Akansha
Priya". Citation details are in [CITATION.cff](CITATION.cff).

## Contact

[LinkedIn](https://www.linkedin.com/in/akanshapriya08/) · [akanshapriya.com](https://akanshapriya.com)
