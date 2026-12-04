# Sources

The benchmark covers mainland private-sector employment under Federal Decree-Law No. (33) of 2021 and its
Implementing Regulation, Cabinet Resolution No. (1) of 2022, as they stand on 4 December 2026. DIFC and ADGM have
their own employment laws and are out of scope.

Every answer key quotes one of the two plain-text files in `sources/text/`. `scripts/check_questions.py` checks each
quote against them.

| File | Instrument |
|---|---|
| `text/decree-law-33-2021.txt` | Federal Decree-Law No. (33) of 2021 Regarding the Regulation of Employment Relationships, with amendments |
| `text/cabinet-resolution-1-2022.txt` | Cabinet Resolution No. (1) of 2022 on the Implementation of Federal Decree-Law No. (33) of 2021 |

## Files read

All files were downloaded on 4 December 2026. The PDFs are kept outside the repo and are not committed.

### 1. MOHRE consolidated edition, October 2025 (main source for both text files)

- Title on the cover: "Federal Decree-Law No. (33) of 2021 Regarding the Regulation of Employment Relationships and
  its amendments" and "Cabinet Resolution No. (1) Of 2022 On The Implementation Of Federal Decree-law No. (33) Of 2021".
- Issued by: Ministry of Human Resources and Emiratisation (MOHRE).
- URL: https://www.mohre.gov.ae/assets/download/e82f7872/Federal%20Decree-Law%20No.%2033%20of%202021%20Regarding%20the%20Regulation%20of%20Employment%20Relationship%20and%20its%20amendments_638990571068264034.pdf.aspx
- PDF created 16 October 2025, 38 pages (each page is a two-page spread).
- SHA-256: `db64033dcaefdd8981e7ab2f4e121f22614790ee56edc44f4e1130dda1d833b6`
- Every word in both text files comes from this file.

### 2. MOHRE consolidated edition, January 2024 (used for article order only)

- Title: "Federal Decree-Law No. (33) of 2021 Regarding the Regulation of Employment Relationships and its amendments".
- Issued by: MOHRE.
- URL: https://mohre.gov.ae/assets/download/8cd7cf08/Federal%20Decree-Law%20No.%2033%20of%202021%20Regarding%20the%20Regulation%20of%20Employment%20Relationship%20and%20its%20amendments.pdf.aspx
- PDF last modified 31 January 2024, 58 pages.
- SHA-256: `e31ffb0ee7e09312be26211126ddd79e039468a881f0f883c515b66eef6d8142`
- Used only as a guide to put the Decree-Law text from source 1 back into reading order. It predates Federal
  Decree-Law No. (9) of 2024, and its wording differs from source 1 in about 40 passages. Nothing is quoted from it.

### 3. MOHRE stand-alone English version of Cabinet Resolution No. (1) of 2022 (consulted, not quoted)

- Title: "Cabinet Resolution of 2022 regarding the Implementing Regulation of Federal Decree-Law No. (33) of 2021
  regarding the Regulation of Employment Relationships". Every page says "THIS is Not an official translation".
- Issued by: MOHRE.
- URL: https://www.mohre.gov.ae/assets/download/5f758771/Cabinet%20Resolution%20_Executive%20Regulations%20Decree-Law%20No.%2033.pdf.aspx
  (the same file is also at `/assets/download/46bdbfda/...`)
- PDF created 28 February 2022, 20 pages.
- SHA-256: `c7c0aefb32cafc5ffbf972a3ee24492eb936f8ad264cce1a48bf5228eee50c4a`
- Used only to confirm which text belongs to which article number in the Resolution (see "Notes on the text files").
  Its English is an older translation that differs from source 1. Nothing is quoted from it.

### Not read: uaelegislation.gov.ae

The official legislation portal's English download for the Decree-Law
(https://uaelegislation.gov.ae/en/legislations/1541/download) and its page
(https://uaelegislation.gov.ae/en/legislations/1540) returned HTTP 403, a Cloudflare browser check, to a scripted
download on 4 December 2026, so neither could be read or hashed. See open point 1.

## Amendments in force

The footnotes in source 1 show these amendments to Decree-Law No. (33) of 2021:

| Amending law | Articles changed | Relied on by |
|---|---|---|
| Federal Decree-Law No. (14) of 2022 | Article 8, clause 3 (contracts for a specified period) | Q004 |
| Federal Decree-Law No. (20) of 2023 | Article 54 (individual labour disputes). Replaced again by No. (9) of 2024 | none |
| Federal Decree-Law No. (9) of 2024 | Article 54 (individual labour disputes) and Article 60 (fines) | no question; the "Complaints and disputes" row of `docs/topic-map.csv` |

Source 1 marks no amendment to Cabinet Resolution No. (1) of 2022, and none was found.

How amendments were checked: from the footnotes in source 1 (October 2025), by comparing it with source 2 (January
2024), and by a web search on 4 December 2026 for any later decree-law amending Decree-Law No. (33) of 2021. The
search turned up nothing newer than No. (9) of 2024, but those results were secondary sources, not the Official
Gazette or uaelegislation.gov.ae.

## Notes on the text files

- Source 1 prints two pages per sheet, so its extracted text comes out of reading order and some blocks repeat. The
  text files were put back into article order. A script then checked both ways: every sentence in the text files
  appears word for word in the extraction of source 1, and every extracted line of source 1 appears in the text
  files.
- Only mechanical clean-up was done: ligatures were expanded (fi, fl, ff, ffi), a broken "Th" glyph was repaired,
  page numbers and running heads were removed, and lines were joined into paragraphs. Each article starts on a line
  `Article (N) Heading`, and each numbered clause starts on its own line.
- Where source 1 has an amendment footnote, it is kept on its own line as `[Note in source: ...]`.
- Decree-Law Article 1 lists its definitions in the order of source 2. Source 1 has the same definitions in a
  slightly different order.
- In the Resolution, source 1 sets the headings for Articles 20 and 21, 25 and 26, 27 and 28, and 31 and 32 beside
  each other's text. Each heading was matched to its text using source 3 and the Decree-Law article each text
  applies. For example, Article 31 (Individual Labour Disputes) applies Decree-Law Article 54, and Article 32
  (Collective Labour Disputes) applies Article 56. The extracted text of source 1 has no "Article (2)" label, so it was added back.
- Typos in source 1 are kept as printed, for example "of Article (9) of the the Ministry may" in Resolution Article
  11 and "However , the worker" in Decree-Law Article 16.

## Open points

1. **Official portal not checked.** Both texts are MOHRE's English versions. The legislation itself is enacted in
   Arabic. Before edition 1 is published, someone should compare the quoted passages with the English on
   uaelegislation.gov.ae, opened in a normal browser. This matters most for the Resolution, whose 2022 MOHRE
   English version was marked "not an official translation". Questions that quote the Resolution: Q005, Q006, Q017
   and Q025.
2. **Daily wage for monthly-paid staff.** The law does not say how to turn a monthly wage into a daily one for
   gratuity, leave pay or notice pay. Article 67 says a month is 30 days and a year 365 days, and practice varies.
   To avoid guessing, every calculation question states the daily figure.
3. **Basic or total wage in some pay rules.** Article 19 (the overtime and rest-day pay base) and Article 31 ("full
   pay" in sick leave) can be read with either the basic or the total wage. The questions on these use a wage that
   is all basic, so both readings give the same answer.
4. **Part-time gratuity left out.** Resolution Article 30 multiplies a percentage by "the value of the end of service
   benefit due for the full-time employment contract" but does not say which wage that value uses. There is no
   part-time gratuity calculation in this set.
5. **Part-time annual leave formula left out.** Resolution Article 18 gives a formula whose numbered steps are hard
   to apply as written. Only its clear part, a minimum of five working days a year, is used (Q025).
6. **Gratuity on resignation.** The 1980 law cut gratuity when a worker resigned with short service. The 2021
   Decree-Law has no such cut, but it does not say so in words. The point is held over for the outdated-law trap
   questions, after a second reader has checked it.
7. **Effective date of Decree-Law No. (9) of 2024.** Secondary sources give 31 August 2024. This was not confirmed
   from an official source. No question depends on it.
