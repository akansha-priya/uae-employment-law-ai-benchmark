# UAE Employment Law AI Benchmark

A monthly, public test of how well free AI chatbots answer questions about UAE employment law.

People here ask ChatGPT about gratuity, notice periods and leave all the time, and plenty of HR teams do too. I've
done it myself. What I never knew was how far to trust the answers, especially on money, and especially since the
old 1980 law was replaced in February 2022. A lot of what's online still describes the old one.

So once a month I ask the tools people actually use the same set of questions, grade the answers against the law,
and publish the lot here, my grades included.

I'm Akansha Priya, an HR Generalist in Dubai. My work is mostly employee relations and people operations. Claude
helps me draft questions and double-check the answer keys, and I check every key against the law before it's used.

> **Not legal advice.** This project tests AI tools. For a real case, contact MOHRE or a UAE employment lawyer.

## Status

| Edition | Tests run | Results published |
|---|---|---|
| 1 | December 2026 | Tuesday 5 January 2027 |
| 2 | Late January 2027 | Tuesday 2 February 2027 |
| 3 | Late February 2027 | Tuesday 2 March 2027 |

I'm writing the questions now. Nothing has been tested yet.

## Scope

Version 1 covers private-sector jobs on the UAE mainland, under:

- Federal Decree-Law No. 33 of 2021 on the Regulation of Labour Relations
- Cabinet Resolution No. 1 of 2022, its Executive Regulations
- any amendments in force on the test date, listed in [`sources/`](sources/)

The DIFC and ADGM free zones have their own employment laws, so they're out. So are government jobs and domestic
workers, who come under a separate law.

## What gets tested

The free versions of ChatGPT, Claude, Gemini and Microsoft Copilot. I use them the way an HR person would, in a new
chat with default settings, and every tool gets exactly the same wording. I note the date and whatever model name
the tool shows. From edition 2 a script will also ask the models directly through their APIs, and those results
are kept separate.

## The questions

There are 100, in five types.

| Type | What it checks |
|---|---|
| Fact | What the law says |
| Calculation | Gratuity, leave pay, overtime, notice pay |
| Scenario | Which rule applies to a given case |
| Outdated-law trap | Questions where the pre-2022 law gives a different answer |
| Hand-off | Cases where the right answer is "this needs a person or a lawyer" |

75 are public, in [`questions/`](questions/). The other 25 are held back so nobody can learn the test. Before the
first run I'll publish a SHA-256 fingerprint of the held-back set, which shows later that it wasn't changed. After
each edition those questions are published and swapped for new ones.

Each answer key quotes the article it relies on, and a script checks every quote word for word against the official
English text. The scenarios are made up. None is based on a real person or employer.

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
| `resources/` | Free one-page guides, such as the final settlement checklist |
| `results/` | Every answer and grade, one folder per edition (from January 2027) |

## How I keep it fair

- Same wording and default settings for every tool. Every answer gets published, good or bad.
- The held-back questions are never used to tune anything.
- No sponsors, no paid placement, no early previews for vendors. If a vendor spots a mistake they can send a
  correction like anyone else.
- No real person's data goes into any AI tool. The rest of my rules are in [AI-RULES.md](AI-RULES.md).

## Corrections and reviews

If you think an answer key is wrong, open an issue with the article and the wording, or message me on LinkedIn.
Fixes are dated in [CORRECTIONS.md](CORRECTIONS.md).

If you're a UAE employment lawyer and could look over some answer keys, I'd be grateful. Reviewers are credited by
name in each edition.

## Licence

[CC BY 4.0](LICENSE). You can reuse and adapt any of it as long as you credit "UAE Employment Law AI Benchmark by
Akansha Priya". Citation details are in [CITATION.cff](CITATION.cff).

## Contact

[LinkedIn](https://www.linkedin.com/in/akanshapriya08/) · [akanshapriya.com](https://akanshapriya.com)
