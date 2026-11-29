# Thesis outline: the parts still to write

Drafted 2026-11-29 to plan the rest of the paper. The combined draft is `40_DOCS/Thesis Draft.docx`, built by
`25_TESTS/thesis_doc.js` from the four chunks sent to Karl. Everything below is a proposal for Thomas to accept, change or
cut; nothing in it is written into the draft yet. Deadline: end of December, with Karl's review, the changes and his
sign-off inside it.

## Where the draft stands

| Part | State | Words now |
|---|---|---|
| Cover page | Built, with a working title and four blanks (degree, department, university, supervisor) | |
| Abstract | Placeholder | |
| Contents | Built (Word asks to update fields when the file opens: say yes) | |
| 1. Introduction | Placeholder, with the flow diagram as Figure 1.1 | |
| 2. Valuing Players | The chunk as sent | 10,000 |
| 3. Valuing Draft Picks | The chunk as sent | 4,300 |
| 4. Valuing Prospects | The chunk as sent, less its Section 9 | 3,900 |
| 5. The Trade on One Scale | Valuing Prospects Section 9, moved here as its own chapter (your note of 2026-11-27) | 650 |
| 6. Findings | The chunk as sent, less its Discussion | 4,400 |
| 7. Discussion | The findings' two discussion subsections, then a placeholder | 340 |
| 8. Conclusion | Placeholder | |
| References | Valuing Players' five; the rest to add | |
| Appendices A to D | The four chunks' appendices | |
| Appendix E | The six regressions in full from "Figures and Regression Results" (Tables E1 to E6) | 900 |

Word counts include tables and captions. Every table and figure is renumbered by chapter (Table 2.3, Figure 4.1) and each
chunk's "Section 3" or "Valuing Players" now reads "Section 6.3" or "Chapter 2". The builder logs each of those rewrites
in `30_OUTPUT/thesis_doc/rewrites.txt`; nothing else in the chunks' text was changed.

## Decide first

1. **Decide: which file you edit from now on.** The draft is rebuilt from the chunk builders, so an edit you make in
   `Thesis Draft.docx` is lost at the next rebuild unless it is carried into the builder by hand. Two options:
   - Keep editing the four chunks until Karl's notes on them are in, and treat the draft as a view (recommended for now:
     his notes will come back against the chunks he has).
   - Switch to the draft as the one file you edit once his notes are in. From then the new parts and the integration
     edits below are written straight into it, and the chunks are frozen.
2. **Decide: the spine.** The five take-aways below run through the abstract, the introduction, the discussion and the
   conclusion. Agree them (or change them) before any of those is written.
3. **Decide: where the literature goes.** Either Section 1.2 of the introduction (about 1,200 words), or its own
   chapter between the introduction and Chapter 2 (about 2,500 words, and every chapter renumbers). An economics
   committee usually expects the second for a thesis; ask Karl which he wants.
4. **Decide: the title.** The cover carries a working title, "Pricing NHL Trades: Players, Draft Picks, and Prospects on
   One Scale". The research brief's title was "NHL Trade Market Efficiency Model: Identifying Systematic Biases in Asset
   Valuation".
5. **Bring: the program's thesis requirements.** Font, spacing, margins, citation style, a word or page limit, and
   whether the front matter needs a declaration, acknowledgements or a list of tables. The draft uses the chunks' layout
   (Calibri 10.5, letter paper) and author-date references, which may not be the program's.
6. **Bring: the four cover-page blanks** (degree, department, university, supervisor's full name).

## The spine: five take-aways (proposed)

1. **One currency.** A player under contract, a draft pick and a prospect are each valued as expected net present value
   (xNPV), as a share of the salary cap, priced on one price line for a win, so the assets of any trade can be added up.
   The Pacioretty trade comes out at +2.71% of the cap for Montreal (Table 5.2).
2. **The models predict how trades turn out.** The club the models favoured on trade day came out ahead in 57.1% of the
   563 trades from July 2017 to March 2022 (p = 0.001), and about three-quarters of the predicted gap showed up in
   realized NPV (slope 0.749; 0.731 on Game Value).
3. **Three things clubs overpay for.** A player with a contract clause (both rules), a player aged 28 to 31, and a
   defenceman (main player rule): the club that received one came out behind on trade day and further behind in realized
   NPV.
4. **Clubs price only about 40% of a contract's value.** A dollar of performance value moves the price by about 40 cents,
   and a dollar of cap cost by about 37 cents (two-stage least squares). This explains why clubs that sold players for
   picks and prospects came out ahead, and why clubs paid to take on contracts came out behind.
5. **Most of the market is not detectably mispriced.** No type of trade turned out better or worse than its price
   predicted (smallest p = 0.063 over 18 groups), and the gap between price and value did not change from 2017-18 to
   2021-22. The former top-10 pick is an exploratory result, not a finding.

## Abstract (about 250 words; write last)

One paragraph, in this order: the question (do NHL clubs misprice trades, and which kinds); why it is hard (a trade
exchanges three kinds of asset with no common price); the method in two sentences (one currency, each asset valued on
the trade date from what was known then; a back-test against realized outcomes with its rules declared before the run);
the five take-aways with their numbers; the contribution in one sentence.

## 1. Introduction (about 2,500 to 3,000 words with the literature in it)

Proposed sections:

- **1.1 The question.** A trade is a price set between two clubs, so the trade market is a test of whether a market with
  public data and expert buyers prices assets correctly. Why trades are a harder test than free agency: the assets differ
  in kind and in time.
- **1.2 Related literature** (if it stays in the introduction; see decision 3). Grouped as below, from the research
  brief. **Every citation is to be checked against the paper itself before it goes in**: the brief was compiled from web
  search and some of its details (issue numbers, page ranges, one paper described as a working paper) need confirming.
  - Sports labour markets as a laboratory: Rottenberg (1956), Scully (1974), Kahn (2000), Rosen and Sanderson (2001).
  - Market efficiency in sports: Hakes and Sauer (2006) on Moneyball and the market's correction; Romer (2006) on
    fourth downs; Massey and Thaler (2013) on the NFL draft, the closest paper to this one; Brill and Wyner (2024), a
    working paper arguing that Massey and Thaler's result depends on the clubs' objective.
  - NHL salaries and production: Jones and Walsh (1988), Idson and Kahane (2000), Kahane (2005).
  - Draft-pick value in hockey: Schuckers (2011), Schuckers and Argeris (2015), Moreau, Perera and Swartz (2025).
  - Practitioner valuation: Bacon's WAR and NHL equivalency (TopDownHockey, HockeyStats.com), Luszczyszyn's GSVA trade
    values (The Athletic), Evolving-Hockey's contract model.
  - The gap: the brief found no academic paper that back-tests NHL trades across all three kinds of asset. Search once
    more before writing that sentence, since a claim of absence needs a search behind it.
- **1.3 The NHL's trade market in brief.** The salary cap and its floor, the stages of a player's rights (entry-level,
  restricted free agency and arbitration, unrestricted free agency), retained salary, and what a trade can include.
  Chapters 2 to 4 explain each rule where the model uses it; this section gives a reader outside hockey the frame first.
- **1.4 The contribution.** One currency across three kinds of asset; every value dated from what was known on the trade
  date; the back-test's rules declared before it was run.
- **1.5 Identification.** Where the thesis deals with the three concerns an econometrician will look for first: a value
  that sees its own season (look-ahead), a model estimated on the outcomes it is tested on (circularity), and seeing only
  the trades that were made (selection). One paragraph each, pointing to the chapter that handles it and to what is left
  as a limitation.
- **1.6 Roadmap and Figure 1.1.** One paragraph on the chapters, around the flow diagram.

## 7. Discussion (about 3,000 words; the two existing subsections stay first)

- **7.1 Taking on a contract can still be the right move** (written; WORK_QUEUE 1b).
- **7.2 What the findings have in common** (written).
- **7.3 The findings and the literature.** Where the results agree with and differ from Massey and Thaler (overpaying
  for what is visible), Hakes and Sauer (a mispricing the market corrects; here no change was detected from 2017-18 to
  2021-22), and the NHL salary studies.
- **7.4 What the 40% means.** Possible readings of a market that prices only part of a contract's value: uncertainty
  about the forecast that clubs price and the models do not, club-specific value, cap constraints that make cap space
  worth more to some clubs than others, and short decision horizons. Each said as a reading, with what would test it.
- **7.5 Why a mispricing can last in a capped league.** A club cannot scale up a bet on an underpriced asset: the cap,
  roster limits, few trades a season and few counterparties limit what one club can do with what it knows, and a club
  knows more about its own players than its partner does.
- **7.6 What a club could do with the findings.** Hold sellers' prices for veterans with clauses and for players 28 to
  31; be paid more for taking on cap.
- **7.7 What the back-test cannot show.** A short synthesis of the five chapters' limitations at the level of the
  thesis's claims (realized NPV is partly forecast; one price of a win; the league's value, not a club's). The
  limitations lists stay in their chapters; this section does not repeat them item by item.
- **7.8 Further work.** Playoff value of rentals; club-specific valuation; an archived NHL equivalency table; the
  general manager's tenure (no data now).

Left out by your earlier decisions, so not proposed here: the traits tested on 2026-11-18 (handedness, size, playoff
points, born in Europe; "Leave them out", 2026-11-24), realized value stopped at a second trade ("If Karl specifically
asks for it", 2026-11-24), and offer sheets ("offer sheets out", 2026-11-24).

## 8. Conclusion (about 800 words)

The question; the answer in the five take-aways, each in a sentence; the contribution; the one limitation that matters
most for the claims; one closing paragraph on what the one-currency method makes possible.

## References

Author-date, as Valuing Players uses (change it if the program requires another style). To add:

- The literature cited in Chapters 1 and 7, once each item is checked.
- The data sources the chapters name in their text but do not list: Bacon's WAR and NHL equivalency methods
  (HockeyStats.com), PuckPedia, CapWages, CapFriendly's records through the Internet Archive, Spotrac's injured-reserve
  pages, Elite Prospects, Hockey-Reference, the NHL's draft records and game data, and the NHL-NHLPA collective
  bargaining agreement (the sections the pick chapter cites).

## Integration edits in Chapters 2 to 6 (after decision 1)

The chunks were written to stand alone, so read together they repeat themselves. Each item is a cut or a move to make
once, in the draft:

1. The Pacioretty trade is introduced in Chapter 2, again at the start of Chapter 4, and again in Chapter 5. Introduce it
   once in Chapter 1 or 2 and refer back.
2. Each chapter opens with "The data and their sources", and Bacon is introduced in Chapter 2 and again in Chapter 4.
   Either one data section (in Chapter 1, or its own chapter) or keep each chapter's sources and cut the repeated
   introductions of the same source.
3. The opening of Chapter 6 restates the share-of-the-cap unit that Chapter 2 sets out.
4. Chapter 5 is two short sections (650 words). Confirm it stands as a chapter, or make it the last section of
   Chapter 4 again, or the first of Chapter 6.
5. Five limitations sections (one a chapter). Keep them, and make 7.7 the synthesis (proposed above).
6. Chapter openings still say "This chapter values a pick in the same currency as a player under contract": with the
   introduction in place, some of each opening can go.
7. Appendix D is titled "Full Regression Results", which reads oddly beside Appendix E. A plainer pair: "Appendix D. The
   Findings Regressions" and "Appendix E. Regressions Reported in the Text".

## Order of work (proposed dates)

| By | Do |
|---|---|
| Dec 1 | Agree the decisions above and the spine |
| Dec 5 | The introduction, with the literature checked source by source |
| Dec 10 | The discussion |
| Dec 12 | The conclusion and the abstract; the integration edits; a full draft to Karl |
| Dec 19 | Karl's notes back (his timing to confirm) |
| Dec 23 | Changes made; the draft to Karl for sign-off |
| Dec 31 | Deadline |
