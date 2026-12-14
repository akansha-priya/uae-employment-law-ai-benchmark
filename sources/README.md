# Sources

Version 1 of the benchmark covers mainland private-sector employment under Federal Decree-Law No. (33) of 2021 and
its Implementing Regulation, Cabinet Resolution No. (1) of 2022, as they stood on 4 December 2026. DIFC and ADGM
have their own employment laws, so they're out.

The answers quote two plain-text files, and `scripts/check_questions.py` checks every quote against them.

| File | Instrument |
|---|---|
| `text/decree-law-33-2021.txt` | Federal Decree-Law No. (33) of 2021 Regarding the Regulation of Employment Relationships, with amendments |
| `text/cabinet-resolution-1-2022.txt` | Cabinet Resolution No. (1) of 2022 on the Implementation of Federal Decree-Law No. (33) of 2021 |

## What was read

I downloaded three PDFs from the MOHRE website on 4 December 2026. They are kept outside the repo and not committed.

| No. | Title as printed | Issued by | File date | Pages | SHA-256 |
|---|---|---|---|---|---|
| 1 | Federal Decree-Law No. (33) of 2021 Regarding the Regulation of Employment Relationships and its amendments, bound with Cabinet Resolution No. (1) Of 2022 On The Implementation Of Federal Decree-law No. (33) Of 2021 | Ministry of Human Resources and Emiratisation (MOHRE) | created 16 Oct 2025 | 38 | `db64033dcaefdd8981e7ab2f4e121f22614790ee56edc44f4e1130dda1d833b6` |
| 2 | Federal Decree-Law No. (33) of 2021 Regarding the Regulation of Employment Relationships and its amendments | MOHRE | modified 31 Jan 2024 | 58 | `e31ffb0ee7e09312be26211126ddd79e039468a881f0f883c515b66eef6d8142` |
| 3 | Cabinet Resolution of 2022 regarding the Implementing Regulation of Federal Decree-Law No. (33) of 2021 regarding the Regulation of Employment Relationships | MOHRE | created 28 Feb 2022 | 20 | `c7c0aefb32cafc5ffbf972a3ee24492eb936f8ad264cce1a48bf5228eee50c4a` |

URLs:

1. https://www.mohre.gov.ae/assets/download/e82f7872/Federal%20Decree-Law%20No.%2033%20of%202021%20Regarding%20the%20Regulation%20of%20Employment%20Relationship%20and%20its%20amendments_638990571068264034.pdf.aspx
2. https://mohre.gov.ae/assets/download/8cd7cf08/Federal%20Decree-Law%20No.%2033%20of%202021%20Regarding%20the%20Regulation%20of%20Employment%20Relationship%20and%20its%20amendments.pdf.aspx
3. https://www.mohre.gov.ae/assets/download/5f758771/Cabinet%20Resolution%20_Executive%20Regulations%20Decree-Law%20No.%2033.pdf.aspx
   (the same file is also served from `/assets/download/46bdbfda/`)

Every word in both text files comes from source 1, the October 2025 edition. It is the newest one MOHRE publishes
and the only one that includes Federal Decree-Law No. (9) of 2024.

Source 2 is the January 2024 edition. I used it only as a guide to the reading order of the Decree-Law, because
source 1 doesn't extract in order. Its wording differs from source 1 in about 40 passages, so nothing is quoted from
it.

Source 3 is an older English version of the Resolution, and every page carries the line "THIS is Not an official
translation". I checked it to see which text belongs to which article number in the Resolution. Its wording also
differs from source 1, and nothing is quoted from it.

The official legislation portal could not be read. Its English download for the Decree-Law
(https://uaelegislation.gov.ae/en/legislations/1541/download) and its page
(https://uaelegislation.gov.ae/en/legislations/1540) both returned HTTP 403, a Cloudflare browser check, to scripted
requests on 4 December 2026. See open point 1.

## Amendments in force

Source 1 has footnotes marking these amendments to the Decree-Law.

| Amending law | Articles changed | Relied on by |
|---|---|---|
| Federal Decree-Law No. (14) of 2022 | Article 8, clause 3 (contracts for a specified period) | Q004 |
| Federal Decree-Law No. (20) of 2023 | Article 54 (individual labour disputes), later replaced by No. (9) of 2024 | nothing |
| Federal Decree-Law No. (9) of 2024 | Article 54 (individual labour disputes) and Article 60 (fines) | no question, only the "Complaints and disputes" row of `docs/topic-map.csv` |

Source 1 marks no amendment to the Resolution, and I didn't find one anywhere else.

To look for amendments I read the footnotes in source 1 and compared it with source 2. On 4 December 2026 I also ran
a web search for any later decree-law amending Decree-Law No. (33) of 2021. Nothing newer than No. (9) of 2024 came
up, though the results were law firm and news pages rather than the Official Gazette.

## How the text files were made

Source 1 prints two pages on each sheet, so the extracted text comes out of order and some blocks appear twice. I
extracted it with pypdf 7.2.0, run from a virtual environment outside the repo and the downloads folder, then put
the text back into article order. A script checked it both ways. Every sentence in the text files appears word for
word in the extraction, and every extracted line of source 1 shows up in the text files.

The clean-up was mechanical. Ligatures such as "fi" were expanded and a broken "Th" glyph was repaired. Page
numbers and running heads were dropped and lines were joined into paragraphs. Each article starts on a line of its
own (`Article (N) Heading`), and so does each numbered clause. Amendment footnotes are kept as
`[Note in source: ...]`.

A few things were judgement calls:

- Decree-Law Article 1 lists its definitions in the order source 2 uses. Source 1 has the same definitions in a
  slightly different order.
- In the Resolution, the extraction of source 1 puts the headings of Articles 20 and 21, 25 and 26, 27 and 28, and
  31 and 32 next to each other's text. I matched each heading to its text using source 3 and the Decree-Law article
  the text applies. Article 31 (Individual Labour Disputes) applies Decree-Law Article 54, for example, and Article
  32 (Collective Labour Disputes) applies Article 56.
- The extraction has no "Article (2)" label in the Resolution, so I added it back.
- Typos in source 1 stay as printed. Resolution Article 11, for instance, reads "of Article (9) of the the Ministry
  may".

## Open points

1. Nobody has compared the quotes with the official portal yet. Both texts are MOHRE's English versions of laws
   enacted in Arabic. Before edition 1 goes out, someone should open uaelegislation.gov.ae in a normal browser and
   check the quoted passages. The Resolution matters most here, since MOHRE's 2022 English version of it was marked
   as unofficial. Q005, Q006, Q017 and Q025 quote it.
2. The law doesn't say how to turn a monthly wage into a daily one for gratuity, leave pay or notice pay. Article 67
   counts a month as 30 days and a year as 365, and practice varies, so every calculation question gives the daily
   figure.
3. Article 19 (overtime and rest-day pay) and Article 31 ("full pay" during sick leave) can be read as using either
   the basic or the total wage. The questions on them use a wage that is all basic, which gives the same answer
   either way.
4. Part-time gratuity is left out. Resolution Article 30 multiplies a percentage by "the value of the end of service
   benefit due for the full-time employment contract" without saying which wage that value uses.
5. The part-time annual leave formula in Resolution Article 18 is hard to apply as written. Q025 uses only its plain
   part, a minimum of five working days a year.
6. The 1980 law cut gratuity when a worker resigned with short service. The 2021 Decree-Law has no such cut but never
   says so in words. I've held this back for the outdated-law trap questions, after a second reader has looked at
   it.
7. Law firm pages give 31 August 2024 as the date Decree-Law No. (9) of 2024 took effect. I couldn't confirm that
   from an official source. No question depends on it.
8. Resolution Article 19(1) lets a worker carry forward "not more than half of the annual leave". Decree-Law
   Article 29(5) lets the employer approve carrying forward the balance "or days thereof", and Article 65(4) applies
   an establishment's rules where they are more beneficial to the worker. It isn't clear whether a company policy can
   allow more than half to be carried, so no question asks it.
9. Article 51(4) and Article 33(2) leave unpaid days out of the service term. Neither says whether that can take
   someone below the one year of continuous service that Article 51(2) needs before any gratuity is due. Left out.
10. Resolution Article 15(4)(b) exempts supervisors who hold the employer's authority from "the provisions relating
    to the maximum working hours". It doesn't say whether overtime pay under Decree-Law Article 19 still applies to
    them. Left out.
11. Article 43(2) allows the notice period to be waived or shortened by agreement "while preserving all the rights of
    the worker for the notice period agreed upon". It isn't clear whether that means full notice pay when it is the
    worker who asks to leave early. Left out.
12. Resolution Article 13(1) allows fundamentally different work "as an exception that is considered necessary, or to
    prevent an accident, or to repair damage caused by the worker", which reads wider than Decree-Law Article 12(1).
    Q028 uses a permanent move, which neither text allows without consent, so the difference doesn't decide it.
13. Article 25(1)(a) allows loan repayments "within the maximum limit of the monthly deduction percentage from the
    worker's wage stipulated in this Article", but the Article sets several limits (20% in (b), 5% in (f), a quarter
    in (g), five days in (h) and 50% overall in clause 2) and doesn't say which one applies to loans. Q069 was
    reworded to leave loans out.
