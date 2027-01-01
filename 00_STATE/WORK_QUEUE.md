# WORK QUEUE — NHL Trade Market Efficiency

<!-- The list of yet-to-do work. Changes almost every session. The live list is the first section;
     audited 2026-12-30; before that 2026-12-23 and 2026-10-14 (session 2026-10-14): each earlier entry was checked against the session logs and
     the state files, and the overtaken ones moved, unchanged, under "Earlier entries" below. The draft and
     prospect specification lives in MODEL_DIRECTIVES.md directive 6 (the old sequence docs were archived
     2026-10-09). -->

## Live (audited 2026-12-30)

Each item was checked against the session logs to 2026-12-30. "Old item N" points at the 2026-12-23 list that follows, kept as written.

**Now, the four chapters (all on the model in force, `30_OUTPUT/_model_2026-12-30`).**
1. Do (Thomas), due 2026-12-31: send `Valuing Players.docx` to Karl (every change accepted 2026-12-31). All four chapters were checked line by line on 2026-12-31; nothing is left open in them.
   Karl (email, 2026-12-29) counts this one as the major rewrite still owed to him.
2. Send (Thomas): the current Valuing Draft Picks and Valuing Prospects, and `40_DOCS/Findings.docx` (six comments in his name). The Draft Picks
   copy Karl has carries older figures.
3. Wait: Karl's replies. He has said he still needs to review Thomas's responses on Draft Picks and Prospects (email, 2026-12-29).
4. Wait for Thomas's go-ahead ("Not yet"), then do: merge the chapters into one document, in the order players, draft picks, prospects, findings. Each is a chapter with
   its sections numbered under it; the appendices, one glossary and one reference list go at the end (Thomas, 2026-12-29). Each term is already defined once, with one
   glossary entry. Build from the Word files, not from the four builders, which are behind them. For the thesis conclusion, cut from Findings: both values price performance
   at the same market value; 9.4% of realized NPV is re-valued; assets are valued at market value, not at their worth to one club; only completed trades are observed.

**Karl's next steps for the one document (his emails of 2026-12-29; Thomas: "Agreed on the structure", and "will do" on the literature review).** Karl: "You need to start
thinking about putting these into one large document." The merge is item 4 and still waits for Thomas's go-ahead; these are the parts Karl asked for around it.
4a. Do: the literature review. Karl's brief: put the thesis "in the context of other similar work": whether other academics have tried to quantify trades in any major
   sport, how they did it, and how this approach fits in. It is not a review of the NHL's rules. **Five pages at most** (Thomas, 2026-12-31).
   **When this session opens, read Thomas the list under "Start here" in `40_DOCS/Literature_Review_Sources.md`** (he asked to be reminded). The search is done; that file has the search terms for EconLit and ProQuest, the sources, what was read of each, how the thesis differs, a proposed shape and what not to cite. Next, in a new session: agree the
   four take-aways in it with Thomas, then draft. Done 2027-01-01: ProQuest searched, Hobbs, Schaupp and Singh (2026) and Chandrakumaran (2022) read in full; the claim stands. EconLit is not available at Lakehead. Pinheiro and Szymanski needs an interlibrary loan (Thomas, only if a detail of it is wanted).
   **Now (2027-01-01):** the revised review is `40_DOCS/Literature Review.docx` (five pages with references), waiting for Thomas to read and sign off. Open: Berri and Brook (1999), which Thomas is getting through people he knows; it closes the two marked [TBD] items. The published Pinheiro and Szymanski is not needed.
4b. Do: the introduction. The literature review may sit inside it or stand alone, "it depends on the length" (Karl), which answers the outline's third "Decide first" item: decide
   once the review is drafted. Karl gave no length; Thomas set five pages at most for the review (2026-12-31).
4c. Do: the overall conclusion (the points kept for it are in item 4).
4d. Do, with the merge: align the chapters "in terms of figure names and such" (Karl): one numbering for tables and figures, and matching titles.

**The model's outputs.**
5. Do, before any run on the laptop: copy `30_OUTPUT/_model_2026-12-30` over by hand, or pull and re-run the chain there (it needs this desktop's `30_OUTPUT/ep_out`). Its outputs are older.
6. Do (Thomas): run the Stata guides' remaining commands; the files are in `30_OUTPUT/_model_2026-12-30/stata`.
7. Small: `chapter_figures_run.py` should also call `prospect_intercept_check.py`; the realized control seasons of traded undrafted prospects are charged the qualifying offer only.

**After the merge.**
8. Decide the outline's "Decide first" items and the parts still to write (`40_DOCS/Thesis_Outline.md`; old list, item 0k). Rebuild what still describes the November chapters: the
   companion (`Figures and Regression Results.docx`), the four-document Stata codebook (`Stata_Codebook.md`) and the flow chart.
9. For the final paper: the cap-floor note in the discussion; the limitations; the trade on one scale as its own section; clubs valuing a win differently (parked until
   Karl's feedback).
10. Decide (Thomas): three rules in the writing-style skill ask for things he removes (raised 2026-12-29): section numbers in the roadmap, the full
   reason-cost-setting-check for every choice, and plain averages before a regression.

## Earlier live list (audited 2026-12-23, items to 2026-12-30), kept as written

Each item below was checked against the session logs to 2026-12-23. "Item N" points at the earlier live list that follows,
which is kept as written. Deadline: end of December, with Thomas's review, the changes and his sign-off inside it.

**Now, the four chapters.**
00. 2026-12-30, Findings signed off (Thomas). Do (Thomas): read the six comments in `40_DOCS/Findings - for Karl 2026-12-30.docx`, edit them, and send it to Karl.
   For the thesis conclusion, cut from the chapter: both values price performance at the same market value; 9.5% of realized NPV is re-valued; assets are valued at market value, not at their worth to one club; only completed
   trades are observed. Behind the chapter: `findings_doc.js` and what only it reads in `numbers.json`. Do before the merge (0b): build from the Word file, not from `findings_doc.js`.
0. 2026-12-29: Picks, Prospects and Findings carry the defenceman re-lock (Findings: three findings). Thomas: send Karl the corrected Draft
   Picks; answer whether to act on his two new comments in Valuing Players.
0a. Do (Thomas), due 2026-12-31: finish cutting Valuing Players (on the laptop; the opening and Section 1 as far as the comparable players are cut), accept the tracked fixes in Section 1, then send it to Karl.
0a-2. Do (Thomas): send Karl the updated Draft Picks and Prospects and `Findings - for Karl 2026-12-30.docx`. All tracked changes in the three chapters are accepted (2026-12-30); all four chapters carry `_model_2026-12-30`.
0b. Wait for Thomas's go-ahead, then do: merge the four chapters into one document, in the order players, draft picks, prospects, findings. Each is a
   chapter with sections numbered under it (Valuing Players is probably chapter 3, so 3.1, 3.2); the appendices, one glossary and one reference list
   go at the very end (Thomas, 2026-12-29). Since that day each term is defined once, in the chapter where it first appears in that order, and has
   one glossary entry there, so the three glossaries can be joined as they stand.
1. Settle, then do (Thomas): send the Findings to Karl. Signed off 2026-12-23, then edited by Thomas (his copy of 11:47). Decide:
   Section 2's new "second source" for the draft picks' shortfall (a pick does not perform itself, its value comes from the
   player): that is how a pick is valued on both measures, so it does not explain a gap between them. Then carry his four edited
   paragraphs into `findings_doc.js`. The clause check was read the same day (`clause_disguise.csv`): with the cap hit, career
   WAR and best season held constant the realized loss remains (-2.27% of the cap, p = 0.010); no sentence needed.
2. Wait: Karl's reply on Valuing Draft Picks (sent 2026-12-21).
3. Send (Thomas): Valuing Prospects back to Karl. The chapter is signed off on his comments (2026-12-28).
   (2026-12-29: that Changes document is archived; its figures predate the rebuilt model. No new one: Thomas, "not needed".)
   `40_DOCS/Valuing Prospects - Changes.docx` tracks this round's changes from Thomas's copy before the round, not from the copy Karl
   commented on, so the lockout figures are already in it and unmarked. Thomas writes the comments himself.
4. Do, together: Valuing Players. The five-section structure, the keep-and-cut list and the take-aways are agreed (Thomas, 2026-12-23);
   the plan is `40_DOCS/Valuing_Players_Rewrite_Plan.md`. The opening and Section 1 are signed
   off (2026-12-28). Section 2 (the market value of a season) and Appendix B are in the file as tracked
   changes for him to read, on the final model since 2026-12-29. The rewrite replaces the text the tracked "market value" changes sit in. Game Value leaves this chapter with the
   rewrite; the flow chart is redrawn last. 2026-12-29: the whole chapter is rewritten and its final edit is in the file as tracked changes.
   Read (Thomas): accept or reject them. The arbitration eligibility paragraph (Section 3) is left to the session that switches the rule.
4a. Done 2026-12-23: 2012-13 counts as 48 games (Thomas: "just use the correct model"); the goaltender pull is 60%. The new figures
   are tracked changes in Picks, Prospects and Findings. Left:
   - Done 2026-12-27: the star value trend's new paragraph in Valuing Draft Picks, end of Section 2, stays (Thomas: "Keep it").
   - Send (Thomas): the corrected Valuing Draft Picks to Karl; the copy he has carries the old figures.
   - Do, on the laptop: pull, then the dashboard chain, `trade_refresh.py`, `findings_refresh.py` and
     `25_TESTS/chapter_figures_run.py`, so its live `30_OUTPUT` is the corrected model. This desktop's live `30_OUTPUT` is still the
     old model; the corrected outputs are in `30_OUTPUT/_lockout_corrected`.
   - Do, with Valuing Players: the goaltender share kept is 40%, not 35%, with its errors; the
     two goaltender tests on the old season lengths (`goalie_play_spec.py`, `goalie_review.py`) re-run if their figures stay.

**Decide (Thomas).**
4b, 4c. Decided and in the code (Thomas, 2026-12-28 and 2026-12-29: "Drop it", "Switch it"): seasons since debut is out of the games share; a defenceman is priced a
   flat amount above a forward. One re-lock, one rebuild into `30_OUTPUT/_model_2026-12-29`. Left, in this order: check the rebuild against the trial;
   `chapter_figures_run.py _model_2026-12-29`; the figures into Picks, Prospects and Findings once, as tracked changes (Findings goes from four findings to three;
   Thomas re-reads the passages that named defencemen); the Stata refresh. The four-document Stata codebook (item 7) still has the old form.
5. Done 2026-12-29 (Thomas: "The pics should have been adjusted"): the pick model and the back-test's drafted players count AHL and ECHL games towards
   arbitration. The model is `30_OUTPUT/_model_2026-12-29c`; its figures are in Picks, Prospects and Findings; Thomas accepted every
   change in all four chapters (2026-12-30). The merge into one document (0b) still waits: "Not yet".
   Later: the full Stata refresh on this model; the laptop needs `ep_out` and this commit. One gap found on the way: the realized seasons of traded undrafted
   prospects are charged the qualifying offer only.

**After the chapters are signed off.**
6. `Thesis Draft.docx`: nothing until then (Thomas, 2026-12-23: "no sense is doing anything with it until these are signed
   off"). Then rebuild it from the final chapters, and decide the outline's "Decide first" items and the parts still to write
   (item 0k).
7. Rebuild what still describes the November chapters: the companion (`Figures and Regression Results.docx`), the four-document
   Stata codebook (`Stata_Codebook.md`; its pick-shape block prints Stata's uncentred R-squared) and the flow chart.
8. For the final paper: the cap-floor note in the discussion (item 1b); the limitations (item 8); the trade on one scale as its
   own section; clubs valuing a win differently (raised 2026-12-04, parked until Karl's feedback).
9. Do (Thomas): run the Stata guide's remaining commands (item 5).

**Small, on this desktop.** `findings_doc.js` needs the `fflate` module in `C:/Users/Thomas/node_docx` before it can build here.

## Earlier live list (audited 2026-11-15, items to 2026-12-23), kept as written

**Parked 2026-12-17 (Thomas): Game Value out of Valuing Players and the flow chart.** Thomas signed off removing Game Value from
the player document and the flow charts, but parked it: Picks, Prospects and Findings go to Karl first, and Valuing Players
after his sign-off. Do then: `25_TESTS/player_doc.js` (8 mentions), `25_TESTS/flow_diagram.py` (the Game Value data box and
"then checked on Game Value"; his copy is `xNPV_All_Files/0 Method Flow.pdf`), and check `companion_doc.js` (1 mention) and the
Stata codebook's Game Value sections. Reason: "it's way too much for this paper to claim that we've created an expected goals
model and have it featured so prominently" (agreed with Karl); an outside measure (Natural Stat Trick or similar) may replace
it later.

**Findings, 2026-12-23: signed off by Thomas** (`40_DOCS/Findings.docx`, clean; `findings_doc.js` v6.16 matches it). Left:
(1) read the clause check with the cap hit, career WAR and best season all held constant (`30_OUTPUT/clause_disguise.csv` on the
laptop, row "+ career, best season and cap hit"; not in numbers.json's values): if the realized loss does not survive it, the
clause passage needs a sentence before Karl reads it; (2) Thomas sends the chapter to Karl. Superseded: the 2026-12-17 note below.

**Findings, 2026-12-17:** v6.0 restructure signed off. `40_DOCS/Findings - suggested edits.docx` holds the merged critique
(Claude's and Gemini's) as tracked changes with a comment each; Thomas accepts and rejects, then works section by section.
Carry his accepted copy into `findings_doc.js` before any rebuild. Laptop runs some edits need: the raw-pattern table (N7),
Table 4's standard errors, the played-out R-squared.

**From the findings meeting of 2026-11-23 (session 2026-11-23 has Karl's words; Thomas's answers 2026-11-24, session
2026-11-24).** Deadline: end of December, with his review, the changes and his sign-off inside it ("sooner is better").
Order (Thomas, 2026-11-24): the items that need Thomas first, then 0g, then the documents.
0a. Do: the write-up in four chunks (2026-11-25: the big document updated, v5.0, and the Findings fully worded, v4.0; to be
   read by Thomas, then split; the player chunk built 2026-11-25, `40_DOCS/Valuing Players.docx`, shortened the same day as v1.1 on Thomas's "Yes, build it"; v1.2 on 2026-11-26 with his edits and an outside review's fixes, for Thomas to read; the pick chunk built 2026-11-26, `40_DOCS/Valuing Draft Picks.docx` (v1.1 2026-11-27 with his edits); the prospect chunk built 2026-11-27, `40_DOCS/Valuing Prospects.docx`, with the Pacioretty trade added up at its end (to be its own final section in the final draft); the findings chunk rebuilt 2026-11-27 as `40_DOCS/Findings.docx` v5.0; all four for Thomas to read), in this order (Thomas, 2026-11-24): the player model, the pick model, the prospect
   model, each from "Valuing Players, Draft Picks, and Prospects" (finish editing it, then split it); then the findings, the
   point-form `40_DOCS/Findings.docx` split up. Thomas: "I don't think there would be anything else?"
0b. [DONE 2026-11-27] Do: a new flow diagram of the finished method (Thomas: "Yep, that needs to be made").
   Built: `40_DOCS/Method_Flow.pdf` and `.png` (`25_TESTS/flow_diagram.py`), on the layout Thomas agreed.
0c. [DONE 2026-11-27] Do: a figures and regression results document beside each chunk (Thomas: "Sure").
   Built: `40_DOCS/Figures and Regression Results.docx` (`25_TESTS/companion_doc.js`, `companion_figures.py`), one file
   for the four chunks (Thomas's choice); the goaltender age slope in "Valuing Players" fixed to the model's (v1.6).
0d. [DONE 2026-11-27: one codebook in the documents' order, Thomas's later choice, `40_DOCS/Stata_Codebook.md`; Findings Tables
   4 and 5 added that day; everything for Karl zipped as `30_OUTPUT/xNPV_for_Karl.zip` by `25_TESTS/karl_bundle.py`] Do: a separate codebook for each document (the three models and the findings), each relevant CSV checked accurate;
   descriptions sparse (Thomas: "Keep the codebook sparse in terms of description"). Decided 2026-11-24: "If we need to send
   him the PuckPedia csvs or a mix of the various sources in a single CSV, that's what we have to do." Thomas has run some of
   the Stata commands (item 5). The Section 2 `regress ... noconstant` standard error: fixed 2026-11-27 (clustered by trade in 40_DOCS/Stata_Codebook.md; 0.086 against 0.033 unclustered).
0e. Count: the share of traded players who appear in more than one trade (Karl: "I'd be interested to see how many players
   appear in multiple ... Like, what proportion are we talking about here?"; Thomas guessed about 5%).
   **Counted 2026-11-23** (`25_TESTS/repeat_traded_players.py` v1.0): 153 of 698 players (21.9%) are in two or more of
   the 556 trades; 342 of 885 player assets (38.6%) were traded again later, to 2026-03-13 (session 2026-11-23).
   **Tested 2026-11-24** (Thomas: "Yes, test it"; "His value at the flip"; "Players and picks"): realized value stopped
   when the club trades the asset on, the model's value at the second trade credited (`backtest.py` v1.9 XNPV_STOP_AT_FLIP,
   `25_TESTS/flip_stop_check.py`). Every finding holds, with the exit value and with nothing after the flip; none changes
   status (session 2026-11-24). Decided 2026-11-24: not in the write-up (Thomas: "If Karl specifically asks for it then
   great but I don't think we need to").
0f. Decided 2026-11-24 (Thomas: "I want them shown as a share of the cap."): dollar figures shown as a share of the salary
   cap. Done 2026-11-25 in both documents ("Both documents"; session 2026-11-25).
0g. Do first (Thomas, 2026-11-24: "We could look at the top 10 picks, sure. Do this first, since this is an easy test."):
   Karl's remark ("Did you try doing like more restrictive, like top 10?"). Declared in the protocol before it runs. Decided:
   "Swap in top-10": the same regression, both rules, the former top-10 pick in place of the top-15, reported beside it.
   **Run 2026-11-24** (`25_TESTS/top10_swap.py`): a finding under both rules (main: trade-day -2.03, p = 0.018; realized
   -2.43, p = 0.013; any: -2.04, p = 0.013; -2.30, p = 0.017); Game Value not met (p = 0.070, 0.075); no other term changes.
   Exploratory (a specification search). **Replicated 2026-11-24** (Thomas: "Yes, replicate it"; `25_TESTS/
   top10_replication.py`): after 2022 the same sign at about half the size; realized WAR p = 0.033 and 0.043, the trade-day
   grade p = 0.100 and 0.119, so "realized value only" by the declared reading (31 trades differ). Decided 2026-11-24
   (Thomas: "As exploratory"): in the findings as an exploratory result, beside the three findings and not counted as one:
   both rules' 2017-22 figures, that it was tried after the top-15 fell short, and the replication after 2022 (realized
   value only). Written 2026-11-25 (Findings v4.0, Section 3 and Table 5). Its commands in the codebook: done 2026-11-27
   (stata_export_findings.py v1.3, `40_DOCS/Stata_Codebook.md`).
0h. Done 2026-11-25 (Thomas, 2026-11-24: "All changes agreed to for now, I can edit myself later anyways"): the four wordings
   flagged on 2026-11-21 carried into the fully worded Findings (findings_doc.js v4.0). Decided: the file keeps the name `40_DOCS/Findings.docx` (Thomas:
   "Just keep it findings"; `findings_doc.js` writes it).
0i. Done 2026-11-24 (Thomas: "update project state"): PROJECT_STATE v3.7, next due 2026-12-01.
0j. Decided 2026-11-25 (Thomas: "Keep the model"): the comparable players' level keeps the league average in it. Re-measuring the forecast's choices
   on today's model (2026-11-25, `25_TESTS/model_choices_current.py` v1.0; Thomas: "All five now") found that the start
   built from 65% his own rate and 35% his comparable players' weighted level ALONE (the league average at weight ten
   taken out of that level only, kept in the year-to-year changes) has a lower error than the model: season WAR 0.8048
   against 0.8054 wins (one-sided p = 0.034), one to five seasons ahead 1.3560 against 1.3569 WAR per 82 (p = 0.043),
   starting level 1.1502 against 1.1506 (p = 0.16). It was found by a search over 231 blends on these same rows, so
   those p-values overstate the evidence. Taking the league average out of the changes as well (comparable players
   alone) is worse one to five ahead (1.3586, p = 0.024). Nothing changed; the model and its locks stand.
   Not tested further; the model, the price line, the pick curve and the prospect model stand as they are.

0k. Do: the parts of the paper still to write: cover page, abstract, introduction, the full-length discussion, conclusion,
   references (Thomas, 2026-11-29). Built that day: `40_DOCS/Thesis Draft.docx` (`25_TESTS/thesis_doc.js` v1.0), the four
   chunks as Chapters 2 to 6 with those parts as placeholders, and `40_DOCS/Thesis_Outline.md`, the proposed plan.
   Decide (Thomas), before any of it is written: which file he edits from now on (the chunks or the draft), the spine
   (five take-aways), where the literature goes, the title; bring the program's thesis requirements and the cover-page
   blanks. Each is in the outline's "Decide first". Every citation from the research brief is checked against its source
   before it goes in.
0l. Do, together, after Thomas's meeting with Karl on 2026-12-15 (Thomas, 2026-12-14: "work together through each section
   and identify, using that rule, where the document falls short. I will then draft fixed versions of the passages and we
   can fine tune them together"): go through "Valuing Players" section by section against the non-negotiable rules N1 to
   N7 of the writing-style skill v2.1 (`40_DOCS/writing-style/SKILL.md`, built 2026-12-14 from Karl's papers and his 45
   comments on v1.5), list each shortfall with its rule; Thomas drafts the fixed passages; then fine-tune them together.
   Karl's commented copy: `C:\Users\thoma\Downloads\Valuing Players.docx` (v1.5). (Corrected 2026-12-23: it is in git,
   `8a56c1c:40_DOCS/Valuing Players - Karls Comments.docx`, with 49 comments of his.) The Stata pack for his number
   questions: `40_DOCS/Stata_Karl_Comments.md`, `30_OUTPUT/stata_karl_comments/` (session 2026-12-14).
0m. Do, together (Thomas, 2026-12-15: "edit the remaining three documents Karl didn't send feedback on"; "start with Picks
   today. Let's use the files we sent to Karl"): the same review as 0l for "Valuing Draft Picks", "Valuing Prospects" and
   the Findings, each the copy sent to Karl, against N1 to N7 and `40_DOCS/1. rewrite stratedy.txt` (full tables for the adopted
   build-up; variables outside the model briefly; Game Value cut back). Picks reviewed 2026-12-15:
   `40_DOCS/Valuing_Draft_Picks_Rewrite_Review.md`; decide its five decisions, then Thomas drafts the fixes.
   Decided 2026-12-15 (the review's "Decided" block): Table 3 on R-squared and adjusted R-squared with F-tests, out-of-sample
   RMSE dropped (laptop run); Table 2 removed, three choices kept as sentences; the round average kept; a glossary appendix
   per document. The lapsed rights cut, Section 2's Rights bullet with them (Thomas: "Cut it").
   Picks done 2026-12-16: "Valuing Draft Picks" v1.38 (pick_doc.js; v1.38 matches the method flow chart's four boxes), every section signed off by Thomas: Gemini's draft
   and its comments carried in; his own flow rewrite (recorded in `40_DOCS/Valuing_Draft_Picks_Feedback.md` and written
   into the writing-style skill as N1, v2.3); his 16 notes answered; Section 3 folded into Section 2 (the trend kept); three
   sections, four figures. Left: Figure 1's axis labels read "Picks 1-10" (model_doc_figures.py, a laptop run). Next:
   "Valuing Prospects", then the Findings, the same way (N1's chain first, then section by section with his sign-off).
   Prospects done 2026-12-16: "Valuing Prospects" v1.23 (prospect_doc.js), every section signed off by Thomas: restructured to
   the flow chart's boxes (1. Remaining NPV; 2. The Prospect Model; 3. Goaltenders and Undrafted Players; 4. Prospect xNPV;
   5. The Trade on One Scale, to become its own section); one symbol standard with the other chunks (beta, Def_i, S_i); the
   age definition on his note (the season dummies group prospects, age separates them by draft age); tables comparing
   regressions show D+2 (Suzuki's season), every season in Tables A4-A6 (prospect_table_coefs.py, run on the laptop), a
   layout he expects Karl may revisit; goaltender and undrafted values in Tables A2-A3. Next: the Findings, the same way.
1. Done 2026-11-18: the writeup revised on Thomas's 35 comments, then on his second round of 14 (`40_DOCS/Trade Back-test
   Findings.docx`, findings_doc.js v2.3; the second round's notes are in the ", revised" file, the first round's in the file
   without it). Earlier: (`40_DOCS/Trade Back-test, What We Found and How, revised.docx`;
   his commented copy is the file without ", revised"). Read (Thomas): the revision. Decided 2026-11-18 (Thomas: "Keep
   it as a check, remove Holm, no re-run"): the played-out trades stay a check beside the main test; Holm's adjustment
   stays out; the Section 3 regression is not re-run on the term signed (the writeup says it was not).
1a. Decided 2026-11-18: both rules reported, each applied to every characteristic and category; under the any player rule
   production, the record above the forecast and the games share are averages over the players received, weighted by cap hit
   (Thomas: "Cap-weighted"). The findings document on the declared window (Thomas: "I would do 2017-22 for both trade day
   and realized value"), Section 4 on all trades with the correction on the seasons played ("All trades, played seasons").
   findings_doc.js v3.3 (2026-11-19): one regression in place of two (Thomas: "Yes, rewrite"); the below-average top-15 term
   dropped ("Drop the below average one"). Findings: the clause (both rules), age 28 to 31 and a former top-15 pick (main
   player rule). The defenceman is not a finding there. v3.4 (2026-11-19): all 556 trades (facts_fill.py); the former
   top-15 pick no longer a finding; the clause reading added (clause_disguise.py). Written to 40_DOCS.
   Open (2026-11-19, an outside review; findings_checks.py): decide whether the document shows the cap hit held (age
   28 to 31 survives it, the defenceman and the clause keep only their realized loss) and adjusted p-values (decided
   out on 2026-11-18 in favour of replication after 2022). Replication run (one_regression_replication.py): age 28 to 31
   replicates in full, the clause on trade day only, the defenceman not. DONE 2026-11-19 (Thomas, after speaking with
   Karl): the findings stand as the document's methods give them (trade-day grade and realized value, both rules); no
   adjustments (Karl: "not to worry about adjustments"); the replication not asked of Karl, Thomas expects the same answer.
   The findings document v3.5 is done; every figure checked against the outputs 2026-11-19.
   v3.14 (2026-11-21): back to one row a trade, robust standard errors (Thomas: "Yes, switch"); no finding changes.
   v3.8 (2026-11-19): clause fill, sellers for just picks and prospects, two rows a trade; every reader of the
   back-test's flags re-run the same day (backtest_cuts, joint_regression, clause_checks, the Stata exports).
1b. For the final paper's discussion section (Thomas, 2026-11-24: "that note will go in the discussion section"), not the
   findings document (Thomas, 2026-11-18, a comment on the cap-dump result): "I would like a
   note in the final paper about why transacting like this is still rational. There is a cap floor to reach, unused cap is
   inefficient, etc. Getting paid to take on money when the alternative was to not spend the cap space at all is still an
   optimal move. It's just that it seems teams do not extract as much value as they possibly should be, but there may be
   negotiating dynamics at play (teams who would otherwise leave that cap space unused have less leverage because either
   their alternative is not necessarily to make a deal with another team, but rather to not spend the money at all, or
   because they are required by the CBA to spend that money)".
1c. Decided 2026-11-24 (Thomas, AskUserQuestion: "Leave them out"): not mentioned in the paper; the record stays here.
   Was: for the final paper (Thomas, 2026-11-18): "Keep note of what we just tested though because the professor who will
   review my paper after Karl and I are done working on it is a puckhead, so I imagine he may wonder about these variables
   too." Tested and not in the findings document (Thomas: "No that's okay"): handedness (right shot; right-shot defenceman),
   size (height, weight per 10 lb), playoff points in the most recent playoffs, born in Europe; `25_TESTS/traits_test.py`
   v1.0, protocol 973c3e8, log 30_OUTPUT/traits_test_log.txt. 2017-22, 431 clubs, both rules: none a finding. Only height
   showed anything: with weight held, +0.36 a club per inch on realized WAR (p = 0.027) but not on the trade-day grade
   (p = 0.15), and not alone (p = 0.17). Also tested and not findings, already in the document or protocol: future picks by
   draft distance, conditional picks, the cap era, change over time. Listed as not testable (no data): GM tenure, injury
   status. The age bands' sensitivity (28 and over against 28 to 31 and 32 and over; Thomas: "Keep the two bands"): see
   the 2026-11-18 session log.
2. Read 2026-11-24 (Thomas): every case "correct" (O'Reilly, Lehtonen "the Lehtonen that played with Jokerit", Foote,
   Puistola, Dugan, Maroon and the rest); JJ Peterka confirmed separately ("Yes, correct"). All twelve lines read. Was: Read (Thomas): `20_CODE/prospect_values.py`, lines 162-177, the eleven spelling cases added to `REVIEWED_DISAGREEMENTS` on 2026-11-11 (Cal Foote,
   Patrik Puistola, Jack Dugan, Pat Maroon twice, Emilio Pettersen, Vasily Ponomarev, J.J. Moser, Ronnie Attard, Tommy
   Novak, JJ Peterka), each marked read by Claude only.
3. Answered 2026-11-24 (Thomas): the retention rule change took effect September 16, 2026. That is after the ledger's last
   trade (2026-03-13), so no trade in the back-test is under the new rule; cut 9's 2025-26 group is before the change
   (protocol amendment of 2026-11-24). No figure moves.
4. Done 2026-11-24 (session 2026-11-24): the four finished prospect tests rebuilt, the defenceman guard and the Stata
   document checks running again (24 PASS). Was: Do (Thomas, 2026-11-24: "Build"; was "Leave for now", 2026-11-11): rebuild the three finished prospect tests and the
   documents' `numbers.json` on today's model, so the defenceman guard and the Stata document check run again.
5. Do (Thomas): run the Stata guide's commands (untested in Stata); the Stata files are on the model of 2026-11-11.
   (2026-11-23: the files in `30_OUTPUT/stata/` were rewritten 2026-11-19, the findings files 2026-11-21; needed before 0d.)
6. Closed 2026-11-24 (Thomas: "Looks fine"): Nick Suzuki's dashboard value.
7. Ask (read back 2026-11-23): the items parked 2026-10-04 "until the model is complete" (the defence premium, the
   nine-season participation window, the long-deal gap, the star under-forecast, the offsetting biases for thin histories;
   the slot-aware future first; the goalie birthdates and exit hazard; the back-test and thesis list), the Arbitration Cost
   Update note's Figure 1 placeholder, and offer sheets: which still apply, now that the model is complete.
   Answered 2026-11-24 (Thomas): the defence premium closed ("Defence is addressed obviously"); offer sheets out
   ("decided: offer sheets out"); goalie birthdates "should be addressed" (Do; its scope asked). The back-test and thesis
   list and the Arbitration Cost Update note were explained to Thomas the same day, with the long-deal gap, the star
   under-forecast, the nine-season window and the thin-history biases (session 2026-11-24).
   Decided 2026-11-24 (Thomas: "Accept the sorting"; "Limitation only" for the goalies):
   - Closed (settled by later work): the in-season split (2026-10-20); the realized-value currency and outcome window
     (2026-10-20; the Game Value check); the qualifying-offer start date and control-year qualification (replaced by the
     arbitration cost, 2026-10-13, and the July method, 2026-10-05); the v3 regression report (superseded by the price
     line); the market holdout (the trades after 2022 as the replication, 2026-11-19); the Arbitration Cost Update note's
     Figure 1 (a point-in-time note); the PuckPedia export refresh (the model frozen for the write-up).
   - Dropped: the league-minimum floor stress test; the nine-season participation window.
   - Checked 2026-11-24 (Claude): the pick curve keeps them apart; the skater forecast gives the b.1988 player's 2013-14
     PHI season to the b.1992 player; no traded valuation reads it. Fixed 2026-11-24 (Thomas: "Fix it"; `war_rows.py`); the
     lock kept ("Keep the lock"); every chain re-run; no finding moves (session 2026-11-24).
   - Stated as limitations in the paper (item 8).
8. For the final paper's limitations (Thomas, 2026-11-24): playoffs not counted (a rental is valued on the regular
   season); a clause's cost, and trades a clause forced, not measured; the forecast low on six-to-eight-year deals (about
   $4M on 41 deals in the 2026-09-30 test; re-measure before quoting); five generational stars under-forecast; players with
   one or two seasons start high and run low after, partly cancelling; results that are not significant are not proof of
   no effect (no power analysis); [CORRECTED 2026-11-25: not a limitation. The goalie exit-risk table is still built
   (contract_npv `self.h_g`) but no value reads it; goaltenders are priced on their own chance of playing, fitted on seasons
   before each valuation, so there is no look-ahead to state. Was:] the goalie exit risk fitted on 2018-2024 for every page, a look-ahead before 2018
   (Thomas: "Limitation only"; the birthdates are not added); conditional picks (2026-11-21). Added 2026-11-24 from
   STANDING_FLAGS' sorted open questions: league-average against team-specific value; in-season production not used
   before a trade; point-in-time data (one current download of WAR and of the NHL-equivalence factors).

## Earlier live list (audited 2026-10-14, items to 2026-11-09), kept as written


**From the supervisor meeting of 2026-10-23 (session 2026-10-23 has the full list in Thomas's words).** Before Tuesday
2026-10-27, when the supervisor prints the document:
1. Do: test the prospect model's age term as age on its own and as age-adjusted production with its square, against
   production x (age - 18); Thomas added "some form of actual discounting (X/y^z)". **Run 2026-10-23**
   (`25_TESTS/prospect_age_discount_look.py` v1.1; session 2026-10-23). **Decided 2026-10-24 (Thomas): "for now I
   will say to keep the model as is"**: production x age stays. The discount forms fit slightly better in sample
   (R-squared 0.2048 against 0.1998) but not by a statistically significant margin on held-out drafts (p = 0.40).
1a. Done 2026-10-24 (Thomas: "you might as well run a test"): whether every term needs its own coefficient in each
   season after the draft (`25_TESTS/prospect_pooled_terms_look.py` v1.0). The adopted model, every term by season, is
   best on R-squared, adjusted R-squared and held-out error; pooling production across seasons is rejected (Wald
   p = 3.2e-07), pooling the age term too (p = 0.018). No change.
2. Not needed (2026-10-24): the age form is unchanged, so nothing downstream moves.
3. Done 2026-10-27 ("Valuing Prospects" v4.0, session 2026-10-27): R-squared (from zero), Wald tests of the added terms
   and dollars on the traded prospects as the fit measures; held-out error a last column in each table.
4. Done 2026-10-27: each regression's equation in full, as Word equations, each time a term is added; the remaining NPV
   formula with its cap restatement in the opening.
4a. Read (Thomas), new in v4.0 under the significance rule: the straight-line fade of the star value is not rejected
   (equal drops D+1 to D+4, p = 0.070; the separate values kept for the two stated reasons); production squared from
   D+5 on is significant alone (p = 0.047) while the pair is not (p = 0.138); one version without linear production
   (age from 18) has a slightly lower held-out error (2.1965 against 2.1970). Each is stated in the document.
5. Do: reword the defencemen test ("a separate regression was run using a defenceman dummy interacted with production").
   Re-run 2026-10-24 on the model as it now stands (Thomas: "i want you to run all those tests"; `25_TESTS/
   defence_terms_look.py` v1.0, which also tests the star chance by position in the pick curve and the prospect model).
   **Done 2026-10-24 (Thomas: "ok go for it"): defenceman x production added** to the prospect model
   (`prospect_values.py` v1.13); the trade chain, the back-test, its Game Value check and the Stata exports re-run on
   the desktop. **Decided 2026-10-24 (Thomas): one star value in the pick curve**; the defenceman result
   (defencemen's star value $11.15M against forwards' $21.04M, p = 0.002) is reported in the document as tested, with
   the reason: a pick traded before its draft has no position. **Decided 2026-10-27 (Thomas), the rule for model
   choices:** "For our testing we should use both, but in the document only when relevant (most of the times we just
   state p value, but if a p test is inconclusive we can bring it up)": every test runs both significance and held-out
   error; a document reports the p-value, and held-out error only where the significance test is inconclusive. The wording, the
   defenceman section (Section 4) and the pick curve's result as tested: done in v4.0, 2026-10-27.
6. Done 2026-10-27 (Thomas): "Valuing Prospects" sent (v4.3 with his 14:11 edit).
6a. Done 2026-10-27: Stata commands for every significance test in "Valuing Prospects" v4.3 (codebook section 8;
   untested in Stata). Done 2026-10-27 (Thomas: "Rewrite that document"): "Valuing Players, Draft Picks, and Prospects"
   v4.3 on the model as of today and the reporting rule. Read (Thomas): v4.3.
After the supervisor's trip and Thomas's two exams: Thomas runs every regression in the document in Stata in front of
the supervisor (the data: `30_OUTPUT/stata/`). Thomas, 2026-11-08: "ensure that all the stata stuff is simple and ready
to go", the guide step by step, every data source pulled in one command at the start, comprehensive across the three
pillars (session 2026-11-08). **Done 2026-11-08:** `python 20_CODE/stata_refresh.py` builds the CSVs and
`xnpv_walkthrough.do` (steps 1 to 31, each with the figure Stata should print); the guide,
`40_DOCS/Stata_Data_Codebook.md`, is the commands alone by pillar, each section importing its CSV (Thomas: "I want to
import csvs"); untested in Stata. Re-run it after the trade chain and the back-test
are next re-run. Loose threads: Nick Suzuki's dashboard value (-$0.03M; Thomas, 2026-11-08: "I'll update
the dashboard and come back to you"); the supervisor wants trade values soon.

**Done 2026-10-21: the round-2 model work (session 2026-10-21).** The forecast audit's decisions, the re-lock, the
whole-term pricing test (not adopted; to be stated as tested in the player document), goalie birthdates from the NHL,
the prospect model without the no-record indicator, the goaltender rebuild (age term, chance of playing by season ahead,
own price line on the track-record forecast, the two Matt Murrays apart), both chains, the back-test and its Game Value
check (11 results hold, 7 not WAR findings, 2 too few trades, 1 not confirmed). Next:
1. Do: rebuild "Valuing Players, Draft Picks, and Prospects" as v4 from Thomas's round-2 notes and his 15 edits
   (`40_DOCS/Valuing_Players_Feedback.md`, Round 2), on the model as it now runs.
2. Done 2026-10-22: "Valuing Prospects" rebuilt on the model as it now runs (v3.0 builder). Thomas sends it to Karl
   after the meeting of 2026-10-23.
3. Do: the PROJECT_STATE refresh (due 2026-10-21).


**Run 2026-10-20: the back-test (session 2026-10-20; protocol `40_DOCS/Backtest_Protocol.md`, `backtest.py` v1.2).**
The forecast's verdicts come true on average (slope 0.919); players delivered less than forecast; the club taking picks
and prospects for players gains in forecast and outcome. Next, in order:
1. Done 2026-10-20: the Game Value check of the outcomes (session 2026-10-20): 9 results hold, 1 not confirmed (the
   futures group below its forecast), 9 were not WAR findings.
2. Done 2026-10-20 (Thomas: "Fix the QO look ahead"): "UFA no QO" read only once the decision is known; 20 traded
   assets +$10.12M, the back-test's slope 0.918 (session 2026-10-20).
2a. Done 2026-10-20: LTIR relief built from Spotrac's pages and adopted ("Label + CBA test"); the back-test's slope
   0.741, the players' shortfall gone (session 2026-10-20). Not done: a third reading (label plus season-ending IR spells
   only) was offered and not chosen.
3. Decided 2026-10-23 (Thomas: "No don't run draftee costs at actual pay"): no actual-pay sensitivity for the
   futures-for-players group.
4. Decided 2026-10-23 (Thomas: "don't include the star line at all in the back test but we can revisit that later"):
   the star group is left out of the back-test's reported results (protocol amendment 5). `backtest.py` v1.6 still
   computes it; the code is unchanged until the back-test is next edited. Dropped 2026-11-08 (Thomas: "don't worry about
   star group in the back tests"): no revisit.

**Done 2026-10-20 (adopted; Thomas: "Adopt both"): the back-test's three accounting rules, built on the contract-table fix (session log 2026-10-18, its 2026-10-20 section).** Details: the season left in days, on value and cap (the last day from the schedule published before the season); prospects keep the full season; the retaining club pays the retained part. Laptop: the join at the 2025-26 cap $-525.63M -> $-357.29M ($-534.21M with the contract fix alone). The 15 retentions recorded only in the ledger's text were added the same day (below). Decided 2026-10-19 (Thomas):
1. "2025-26": every value is added at the 2025-26 cap (`trade_asset_values.csv`'s `value_2025_cap_M`).
2. "Yes, include retained salary": the acquirer pays only the cap hit it carries; the retained part stays a cost to the club
   that retained it. 72 traded assets carry retention (61 in two-team trades, 11 in three-team trades).
3. "Yes, account for in-season trades": a trade during the regular season counts only the part of that season left after
   it (the July conventions already said "Mid-season trades charged prorated cap cost"; the value side was pending).
   897 traded assets moved during a regular season. The forecast still uses no in-season production (STANDING_FLAGS).

**Done 2026-10-20 (adopted; Thomas: "Everywhere, re-lock", "Full term until buyout", "PuckPedia's", "Clause data after year 1"): the contract table fixed (session log 2026-10-18, its 2026-10-20 section).** One dating rule for every script (`contract_source.contract_terms`): a bought-out deal starts at its own first season and counts its full signed term in a valuation dated before its buyout is known; a deal replaced by a later one ends where that one starts; of two deals in a season, the one signed last by the date is played. The model charges PuckPedia's cap hit (`model_cap_hit`), the clause figure on a late signing's later seasons; clause records attach only to the same contract. Price line re-locked (n 2,336; $1.674M a forecast win). Panel: 3,158 of 7,852 pages move by more than $0.01M, 143 by more than $1M.

**Decided 2026-10-19 (Thomas): keep the prospect model's age discount on production alone** ("For the form of the
prospects age discounting I'm content with what we have then"; recorded in MODEL_DIRECTIVES directive 6, prospects,
age). Was: decide whether to extend it to production squared (session 2026-10-19). Asked: why age gets its own term rather than discounting the production terms already in the
model. Tested (`25_TESTS/prospect_age_form_look.py` v1.0): discounting the square as well, the square alone, one
discount on all of production, or age-adjusted points in both terms; none predicts the left-out drafts better than the
adopted form at the 5% level (one-sided p 0.16 to 0.43), and the centre of age moves no verdict. The alternatives move
a year's cost of age from low scorers to high scorers (D+1 at 20 points per 82: 21% of production's value adopted, 27%
to 35% under the others) and the traded drafted prospects' $70.51M by -$0.75M to +$0.12M. Nothing changed.

**Decide (Thomas): what to fix from the bug sweep before the three models are joined (session 2026-10-18).** Asked:
"as a final check before plugging the three models together, do a complete sweep for bugs and other errors". Nothing
was fixed. Every trade-valuation script re-runs to the laptop's files (guards pass). Found, in the order they move values:
1. An unsigned player traded inside the page's window is valued on the contract he signed afterwards: 26 assets,
   -$52.63M (Josh Anderson 2020-10-06 -$17.64M, Matt Murray -$14.65M, Barclay Goodrow -$8.14M). Post-season trades
   already get rights only; decide whether these do too (`rights_values.py`'s rule). **Done 2026-10-18: adopted
   (Thomas: "great, implement").** `traded_player_values.py` v1.1, `rights_values.py` v1.2; the 26 go from -$52.61M to
   +$2.16M (most RFA rights are zero under the arbitration cost); laptop outputs re-run.
2. The draft linkage misses four drafted players spelled differently in WAR (Joshua Brown 2013 #152, Danny O'Regan,
   Tim Gettinger, Alexandre Grenier): "never played" in the pick curve, and one traded asset valued as a prospect
   (Brown 2020; O'Regan, first listed here too, is correctly a prospect). **Built, not adopted (2026-10-18):** branch
   `claude/linkage-spellings`, sixteen verified aliases; star value 18.0400 -> 18.0396, traded picks $401.580M ->
   $401.571M, traded prospects $75.601M -> $75.688M. **Done 2026-10-18: adopted** (Thomas: "Adopt the linkage fix");
   laptop chain re-run.
3. The forecast ages 12 players born September 16-17 a year too old in 49 seasons (Ovechkin, Matthews, Brady
   Tkachuk). **Built, not adopted (2026-10-18):** branch `claude/september-ages`. The price line and floor spread re-fit
   inside their locks' tolerance (no re-lock needed); Tkachuk's 2021 page +$4.54M, Matthews 2021 +$1.82M; star value
   18.0396 -> 18.0144; traded players +$0.80M (Mantha's 2021 trade +$0.82M). **Done 2026-10-18: adopted, both locks
   kept** (Thomas: "Adopt the age fix and keep both locks"); dashboard refresh and trade chain re-run on the laptop.
4. Joining the files: players at their page's cap, picks, prospects and buried contracts at 2025-26 (the open cap
   question below); 17 assets in two files (one value zero in each); 6 traded players valued nowhere (J.T. Miller
   2018-02-26 among them). **Built, not adopted (2026-10-18):** branch `claude/join-files`: `trade_asset_values.py`
   (1,561 assets, one value each, both caps; 1,557 valued), the no-contract label (Borgstrom, Aberg now valued as
   rights), the 2017 page at one cap. **Done 2026-10-18: adopted; pages fetched** (Thomas). J.T. Miller valued
   (-$0.57M at the 2017-18 cap); McKegg's CapWages page lists no contracts even fresh, so 3 stay unvalued (Sislo,
   McKegg, Chapie). Still open (Thomas): the cap at which the back-test adds the sides.
5. Smaller: prospect fits keep 116 rows past club control (star value D+5 on 1.936 against 1.946); September 15
   birthdays one year low in the CBA age (no effect); `contracts_2017.csv` stores the other computer's paths, so
   `page_2017_values.py` stops on this laptop until `contracts_2017.py` re-runs; no runner refreshes the trade chain;
   the NHLe table is a 2026 download (a look-ahead the record does not state for prospects). **2026-10-18:** the plain
   bugs fixed with no value moved (calendar CBA age; the 2017 page's stored paths, pre-page seasons and caps; the
   buried rule's ex-ante caps; `trade_page.py`'s docstring; the NHLe vintage noted in STANDING_FLAGS). Built, not
   adopted: the prospect fits without the 116 rows past club control (traded prospects $75.67M -> $76.15M; **adopted
   2026-10-18**, laptop chain re-run). The 22 "lapsed" picks signed by the drafting club: **counted (Thomas,
   2026-10-19)**, 20 kept and Joseph traded (star value 18.09); Hutchinson joined them with the entry-level date check, **adopted 2026-10-19** (`elc_signing_dates.py` v1.3;
   six dates set aside; Hutchinson kept +$3.34M; star value 18.0975); laptop chain re-run.
   Not a bug, offered: one runner for the trade chain (pick curve to the join), as `dashboard_refresh.py` is for the
   contract chain. **Built 2026-10-18:** `trade_refresh.py` v1.0 (Thomas chose the name), tested on a copy of
   30_OUTPUT; see `sessions/2026-10-18.md`.
Details and figures: `sessions/2026-10-18.md`.

**Do: Thomas's second round of notes on "Valuing Players, Draft Picks, and Prospects" v3 (2026-10-21; 39 comments and 15 text edits, the whole document).** Transcribed with themes and the work they ask for in `40_DOCS/Valuing_Players_Feedback.md` (Round 2). Model work first, then the rebuild: the prospect model without linear production (Thomas: "The model should be a c d and e"); one rule for a contract signed on the trade date in the chance of playing as in the value; the games share (position at p = 0.404, the 0.05 floor, age centred at 27); the chance of playing's age squared (p = 0.111); the starting level's games weighting (p = 0.087 and 0.099); pricing on the forecast over the contract's term ("It's worth considering"); the goaltender model revisited; the 50th pick in place of Brayden Point. "Valuing Prospects" brought up to date before his meeting with Karl.

**Read (Thomas): "Valuing Players, Draft Picks, and Prospects" v3 (rebuilt 2026-10-21, session 2026-10-21, 39 pages).**
His first round of notes on v2 (14 comments on pages 1 to 4, 2026-10-21) is done throughout the document: the sources
introduced with who they are and why credible; Section 1 in general terms; no "Decision:" headings; performance,
forecasted, terminal value; no personified model parts; continuity errors cleared. It also now describes the model as it
runs after 2026-10-20 (the same-day contract left out, retained salary, the season left, LTIR; each club's side as
received less given up: Montreal +$2.70M, Vegas -$2.70M at the 2025-26 cap). His notes and the checks drawn from them:
`40_DOCS/Valuing_Players_Feedback.md`; his annotated v2 is in `90_ARCHIVE/2026-10-21/`. Then decide (Thomas):
- Draft intercepts in the pick curve: an intercept for each draft is jointly statistically significant at 5% (p = 0.020)
  and does not predict left-out drafts better (one-sided p = 0.719 on 2026-10-21 data). The document gives as the reason
  for leaving them out that a pick traded before its draft has no intercept of its own (Claude's wording). **Confirmed
  2026-10-23 (Thomas).**
- Dropped for now 2026-11-08 (Thomas: "don't worry for now about the references"). Was, later (Thomas, 2026-10-23:
  "i'll check later the doc is provisional atp anyways"): check the five references the document cites (Efron and Morris 1975; Nadaraya 1964; Papke and Wooldridge 1996; Tobin
  1958; Watson 1964).
(Done since v2: the same-day extension left out and the 15 text-only retentions charged, both 2026-10-20; the cap at
which a trade's sides are added, 2025-26, 2026-10-19.)

**Held 2026-10-15: the supervisor meeting (session 2026-10-15b has the notes).** What it set:
- Decided: the arbitration cost stands; the remaining gap between value delivered and cost paid is accepted (clubs earn
  from more than wins). Thomas: no more cost changes.
- Do (Thomas, supervisor's direction): finish the prospect model; then a complete, detailed write-up of the whole
  approach, built on the last write-up (the goal, trades as three components taken in turn, every regression shown
  with its formula and results in nested-specification tables; "better to go more detailed"); and start the back-test.
- The supervisor asked for: when drafted players reach the NHL (`25_TESTS/nhl_arrival_timing.py`), and the correlation
  of age with time since the draft (`25_TESTS/prospect_age_correlation.py`). Both run 2026-10-15; for the document.
- The supervisor: regressions are not to be done by AI; Thomas must be able to show the data and run them. Thomas
  (2026-10-15): the scripts are his to run and check, as now; no change to the process.
- Not discussed: the draft regression's form (below), still open.

**Done 2026-10-16 (session 2026-10-16b): "Valuing Prospects" rebuilt on the laptop from Thomas's 10 notes;** every guard
PASS; Table 6's note corrected. Decided: D+5-and-later skater prospects keep the adopted model (MODEL_DIRECTIVES directive
6). Figure 2 and Table 3 say "alternative" (Thomas).

**Decided and built 2026-10-16 (session 2026-10-16b): no intercept and no draft dummies** in the pick curve and the
prospect model (Thomas), settling the draft regression's form below. Star value $18.04M; traded picks $401.6M;
traded prospects $75.60M (drafted $69.82M); "Valuing Prospects" rebuilt (v2.5).

**Dropped 2026-11-08 (Thomas: "don't worry about goalie prospects").** Was, later (Thomas, 2026-10-16): goaltender
prospects. Thomas: "maybe we can return to the goalies another day." What the
record shows: from D+5 on, the pooled star value ($2.01M) is almost all goaltenders' signal; goaltender prospect-seasons
alone give $19.35M (p < 0.001), skaters $0.16M (p = 0.64). Session 2026-10-16b.

**Read (Thomas): the revised "Valuing Prospects" (built 2026-10-15, session 2026-10-15b, 16 pages).** Then decide (Thomas):
whether undrafted players' selection (all on NHL contracts) is a stated limitation or something to investigate, and
whether to test a save-percentage measure for goaltenders (stated as untested in the document). **Decided 2026-11-08
(Thomas): a stated limitation (STANDING_FLAGS); no save-percentage test.** The revision itself: Answered in
session 2026-10-15b. Decided there: age fully adopted, no age-removed version (Thomas's note; code and document not yet
changed); the full curve kept; deceased draftees excluded (built) and to be listed. His note on centring age at 18:
"seems like the simpler solution" (same values; not yet changed). Tests for the document: `prospect_curve_vs_line.py`,
`prospect_fade_rules.py`, `prospect_production_form.py`, `prospect_age_correlation.py`, `nhl_arrival_timing.py`.

**Earlier agenda (2026-10-15 meeting), kept for the open item in it.**
- Bring: `40_DOCS/Supervisor_Drafts/Arbitration Cost Update.docx` (2 pages, built by
  `25_TESTS/control_cost_note_doc.js`): what changed in the control-season cost for picks and players,
  its effect, and the checks (Thomas, 2026-10-14: "a short bullet point document ... Nothing crazy").
  Revised 2026-10-15 from Thomas's own edit and his note (session 2026-10-15); the Word file is now the record.
- **Do (Thomas, on the laptop, before printing the note): put Figure 1 in it.** Close the note in Word, then run
  `python 25_TESTS/control_cost_figure.py` from the repo root (needs matplotlib, as `pick_summary_figures.py`). It
  checks its sums against `pick_curve_log.txt`, draws the bar chart he asked for (value delivered; cost on the
  qualifying-offer chain; cost on the market price rule; cost actually paid) and puts it in place of the placeholder
  line under the 1.61x bullet. Until it runs, the note shows "[Figure 1 is inserted here ...]".
- Decided 2026-10-16 (Thomas): no intercept, no draft dummies (above). Was: decide the draft regression's form. Run
  `python 25_TESTS/pick_lookup.py regression`. On the arbitration cost now adopted: through zero 13.42 (se 1.44);
  a constant plus a dummy for each draft but one 13.53 (se 1.69), constant -$0.02M a pick at an average draft
  (p 0.77). On the old qualifying-offer chain the same pair was 31.66 against 31.04. The held-out comparison of
  the two forms (5.2318 against 5.2328) was run on the chain only.

**Do (with Thomas, step by step): the prospect model, simplest version first.** Session brief: `00_STATE/Prospect_Session_Brief.md`. Thomas, 2026-10-14: "start as simple as
possible and work our way up. I'll decide what the parameters of the model will be then." The outline so far is in
MODEL_DIRECTIVES directive 6, "Prospects": the draft slot as the starting value (the star value x Bacon's star chance),
production adjusted to NHL terms read 50/30/20, age and size as candidates, undrafted players on the same model without
the slot. Data ready: the Elite Prospects pull (2026-10-08) and the bridge (`ep_nhl_bridge.py` v1.1). Every input it will
call reads 50/30/20 (`40_DOCS/Age_and_Weighting_Audit.md`). Its own document; agree the spine first. The star value is
$18.03M since 2026-10-14. **Opened 2026-10-14:** the brief's four questions are decided and step one is specified
(MODEL_DIRECTIVES directive 6, "Prospects, step one"; measured by `25_TESTS/prospect_slot_years_check.py`). Step one is
built (`20_CODE/prospect_values.py` v1.0, 2026-10-14: 197 traded prospects, $60.8M), on the through-zero form; the pick
curve's regression form (below) is still open and step one inherits it. Step two
(production adjusted to NHL terms) and age are built (`prospect_values.py` v1.2: main $72.7M, without age $70.7M,
slot alone $60.8M on 197 traded prospects; MODEL_DIRECTIVES "Prospects, step two" and "age"). Age kept with the
no-age version beside (Thomas, 2026-10-14: "keep both for now"); revisit at the back-test. Undrafted players built
(v1.3: those on NHL contracts, the same model with the slot at zero; 54 assets, $5.95M). **Open, found 2026-10-14:**
veterans on NHL contracts with no recent NHL season are valued by neither model (Clarkson's $5.25M long-term-injury
contract; McKenna, Hammond): player model / back-test. **In progress 2026-10-14 (session log "traded players neither
model values"):** name crosswalk built (34 players joined); ids fixed; price line re-locked on the corrected sample; buried
veterans valued (`buried_contract_values.py`); 2017-18 contracts read (`contracts_2017.py`, 129 of 135). 2017 page built
(`page_2017_values.py`: 132 of 135); 917 of 927 traded player assets valued. Post-season trades go to the next
page (Thomas, 2026-10-14; `trade_page.py`; `traded_player_values.py` values traded players at their page). Rights traded
after the regular season are valued (adopted 2026-10-14, `rights_values.py`). 916 of 927 traded player assets valued.
**Open for Thomas:** retained salary in the back-test.

**Look into (Thomas, 2026-10-14): are offer sheets under-used?** Thomas: "I just want to look to see if offer sheets
are under utilized. We can model that somehow." How to model it is not yet decided. As of today nothing in `20_CODE/`
models an offer sheet (one comment in `page_2017_values.py`). The supervisor (2026-10-15): about 12-14 offer sheets in the cap era, too few
for statistics; put it aside until the paper is done ("you're having creep here"). Thomas: "at a minimum this is
like a later thing". Thomas, 2026-11-08: "I would like to see the offer sheet stuff investigated but not at this time." The what-if run as
the back-test's cut 16 (2026-11-15) was dropped from the writeup (Thomas, 2026-11-18: "we can remove offer sheet analysis
from the paper. I think this way of looking at offer sheets isn't intuitive and is too different from how we're determining
other stuff and there isn't even a result").

**Done 2026-10-14 (Thomas's decisions on the audit).**
- 60/40 checks retired (commit 35cbb62): `skater_value_engine.py` v2.0 (a library), `goalie_value_engine.py` v1.3,
  `xnpv1_price_line.py` v2.1 (sample proven by fingerprint 282f608a7ac9), `contract_npv.py` v2.6, the dashboard chain.
  0 of 7,817 contract values and 0 of 1,730 goalie seasons moved; the lock guard passed (gap 4.6e-11).
- CBA signing age and the forecast-consistent arbitration price (commit 364df7a): `elc_signing_dates.py` v1.0,
  `skater_forecast.py` v2.3 (`arbitration_war`), `pick_curve.py` v1.5, `rfa_terminal_value.py` v2.5, `contract_npv.py`
  v2.7. Star value 13.42 -> 17.85 (signing age alone 13.71; arbitration alone 17.57); without 2015-2016 11.13 -> 15.48;
  traded picks $298.8M -> $397.3M. Contracts: 787 of 7,817 valuations move (199 up, 588 down), total -$48.1M; the
  signing age is never read on the player side (2,759 of 2,759 RFA expiries carry PuckPedia's flag).
- Group 6 measured and left out (-0.37% at its upper bound).
- September 15 ages and the re-locked line (Thomas: "lock it"; commits 9802f32, f511afb): `XNPV1_RATE` -0.0043530319 /
  0.0175137032 / +0.0038753270, term 0.0089195167; floor spread re-measured. 7,353 of 7,817 valuations move (median
  -$0.01M, total +$58.6M). Star value 17.85 -> 18.03 (without 2015-2016 15.68; chain 31.90); traded picks $401.3M.
- CapWages pages fetched for missing signing dates (Thomas: "yes fetch"; `elc_signing_dates.py` v1.1): 230 pages;
  drafted players who played with a signing year 919 -> 1,092 of 1,157 (12 refused, mostly apostrophe and initial
  names; 56 pages list no entry-level deal). Star value unchanged at two decimals.
- The meeting note rebuilt on the final figures (Thomas: "new figures"; `control_cost_note_doc.js` v1.1, 2 pages).

**Parked (Thomas, 2026-10-04; confirmed 2026-10-14: "Keep everything parked that is currently parked").**
- Until the model is complete: the defence premium (entry "xNPV 1 follow-ups" item 5 below); the nine-season
  participation window; the long-deal gap; the star under-forecast; the offsetting biases for thin histories
  (2026-10-05).
- Ruled 2026-11-08 (Thomas): the chance of playing before 2019 cannot see contracts (2026-10-05) is a stated
  limitation (STANDING_FLAGS); those valuations are not read differently.
- Draft, for the back-test: the 113 conditional picks among the traded picks (met or not); a slot-aware value
  for future first-round picks (the round average undervalues a weak team's future first: $9.5M against
  $6.6M under the old chain).
- Goalies: birthdates for pre-2018 retirees from the NHL stats API (96 of 98 found, tested), then the goalie
  exit hazard on seasons before each valuation (still 2018-2024).
- The back-test and thesis items: the power analysis's second part; the mid-season split; the back-test's
  realized-value currency; the outcome window, playoffs and the surplus-ratio statistic; forced-trade
  detection and the no-trade-clause cost; the PuckPedia export refresh; the qualifying-offer start date;
  control-year qualification survival; the league-minimum floor stress test; the v3 regression report; the
  merged Erik Gustafsson identities; the market-holdout decision (STANDING_FLAGS holds most details). Not
  carried: the draft curve's alternative-rule slope mismatch, which belonged to the retired draft curve.

**Done 2026-10-14.**
- The draft-class overlap check (`25_TESTS/pick_class_overlap_check.py` v1.0): none of the 634 traded picks is
  for a 2007-2017 draft (each is for 2018-2025), so the flag does not apply to picks; it applies to drafted
  players traded as prospects if the prospect model starts from the slot. Leaving one draft out moves the star
  value from 12.09 (without 2015) to 14.59 (without 2012); 4 of 11 drafts move it 5% or more.
- The two id exceptions (`ep_nhl_bridge.py` v1.1): Nick Henry keeps the NHL draft record's id 8479997 (his
  Elite Prospects bio agrees on 1999-07-04; PuckPedia's 8462234 and 1998-04-15 do not); Tyler Vesel's two
  Elite Prospects ids read as 121879, the one holding his 16 seasons.
- The age audit and the season-weighting audit (`40_DOCS/Age_and_Weighting_Audit.md`).
- The meeting note (above).
- This audit.
- PROJECT_STATE refreshed (v3.4) and CLAUDE.md brought up to date (Thomas: "Update claude.md and project_state").

**Dropped 2026-10-14 (Thomas).** The next version of `Valuing Draft Picks.docx` and any update to the four main
supervisor documents: "Those are meant to be point in time snapshots of progress, not anything we need to
continuously update." Also the paragraph for `Pricing, Control Years, and Contract Value.docx` on why the
full cap hit is kept after a player leaves ("Don't worry about the pricing doc").

**Closed by the 2026-10-14 audit (moved below unchanged).** The 2026-10-13 items (the arbitration idea, built and
adopted; the pick side; the Game Value check); the reading-week list of 2026-10-09 (items 1-7 and 9 done, 8 is
live item 3, 10 dropped); the 2026-10-04 triage (its parked items are above; the draft and prospect pillars
resumed 2026-10-09); the directive and plan-of-record entries (plan done 2026-10-05); the starting-level go-ahead
(built 2026-10-05); the 2026-10-04 document-rewrite list (status date decided as open decision 2; the price-line
tests repeated at step 7; the four documents rewritten again 2026-10-05); the xNPV 1 follow-ups (done, or
parked above); the 2026-09-30 model-choice and re-score entries (closed by D33); the 2026-09-28 draft plan
(superseded by directive 6; the id exceptions done today); the 2026-09-28 aging items (done, or dropped with
xNPV 0); the 2026-09-25 items (the walkthrough was archived with xNPV 0); the review closures.

---

## Earlier entries (as written; overtaken, closed or carried into the live list above, 2026-10-14)

**For Thursday 2026-10-15 11:00 (supervisor meeting of 2026-10-13, sessions `2026-10-13b`).**
1. **Decided and built 2026-10-13 (Thomas): the arbitration cost is adopted on both sides, players' eligibility from
   PuckPedia's flag** (MODEL_DIRECTIVES directive 6, meeting 2026-10-13). Star value 13.42 (was 31.66); traded picks
   $298.8M (was $704.8M); 811 of 7,817 contract-pages lower. To tell the supervisor Thursday. Owed: a new version of
   `Valuing Draft Picks.docx` (every dollar figure moves; the reproduction sheet carries a superseded-figures note).
   Before adoption, the player side as built beside the headline: the arbitration value is beside the headline in every contract value (`rfa_terminal_value.py` v2.3,
   `contract_npv.py` v2.4, `contract_npv_panel.py` v1.4 column `npv_total_arb`); refresh passed all 10 steps; headline
   unchanged (30 sampled contracts within $2e-9; the dashboard's $1 re-price check passed). Report:
   `python 25_TESTS/arbitration_player_compare.py`. 813 of 7,817 contract-pages fall (813 of the 883 with positive
   control-year value), median -$0.75M, largest -$17.32M; page totals fall $99M-$216M. The headline top 20 on the 2024-25
   and 2025-26 pages hold 5 and 6 contracts with control-year value, all young players early in their careers
   (Johnston, Cooley, Carlsson, Poitras, Guenther; Michkov, Celebrini, Kasper, Casey, Blake, Wright); 17 of 20 stay in the
   top 20 either way. The middle-lineup players on long deals near the top (Engvall, Carrier, Frederic, O'Connor,
   Fehervary) carry no control-year value, so the rule does not touch them: their rank comes from the contract seasons
   (the term premium flagged at plan step 7). Eligibility against PuckPedia's flag (1,656 skater contracts ending as
   RFAs 2018-19 to 2024-25): agree 64.1%; ours later 541 (323 without one NHL season of 10+ games: the missing AHL
   games), earlier 53. The later group carries $56M of control-year value at expiry against $785M where the two agree.
2. **Done 2026-10-13: the pick side.** `pick_curve.py` v1.3 reports the arbitration star value beside the main one:
   13.42 (se 1.44), -57.6%; without 2015-2016 11.13. Main unchanged (31.66 / 27.58; traded picks $704.8M).
3. **Done 2026-10-13: the Game Value check of Bacon's star chance** (`25_TESTS/pick_star_gv_check.py`): passed its
   declared reading in 9 of 9 rows (STANDING_FLAGS).
4. **Document, next version:** Table 2's wording; why the star-probability curve has one parameter; Figure 3's bands
   (1-10 and 11-32 suggested); cap shares stated beside Figure 2; the arbitration star value and the Game Value check.

**Before the prospect work, in its own session (Thomas, 2026-10-13): the draft regression's form.** Undecided:
through zero (star value 31.66) or with a free constant (31.04; constant $0.13M a pick at an average draft, p 0.35).
Karl asked for the constant-plus-dummies form, run by Thomas himself: `python 25_TESTS/pick_lookup.py regression`.
Thomas asked for the rationale for each form against the others. Checked 2026-10-13: the year indicators do not
move the star value (every draft has the same slots, so the star chance averages 0.050 in every draft and
correlates at most 0.005 with any year; 31.66 with or without them); they absorb deep and shallow drafts (R-squared
0.2245 to 0.2331, se 2.77 to 2.74). The constant is the only choice that moves it (-2%); through zero won the
2026-10-09 form test on held-out drafts (here 5.2318 against 5.2328). The adopted fit is not the dummy-variable
trap (ten sum-to-zero year columns, no column of ones); the document's body text should say so.

**Next session (Thomas, 2026-10-09): begin the prospect model.** The pick curve is built (`pick_curve.py` v1.2,
`traded_pick_values.py` v1.2) and documented (`40_DOCS/Supervisor_Drafts/Valuing Draft Picks.docx`, Thomas's final).
Prospects get their own document. Start by agreeing a plain-English specification with Thomas step by step
(MODEL_DIRECTIVES directive 6, "Prospects": slot as the starting value, production adjusted to NHL terms with
50/30/20, age and size as candidates, undrafted players without the slot), and a spine for the document before
drafting it (writing-style skill 1.6). Thomas, 2026-10-09: the conditional picks (113 among the traded picks)
are back-test work, taken up when the full model is complete and the analysis starts; the arbitration cost
alternative for picks is folded into the RFA arbitration idea below (and probably the prospect model), which
Thomas will put to Karl at the next meeting. A slot-aware value for future first-round picks is a possible later
version (the round average undervalues a weak team's future first: $9.5M against $6.6M). Branch merged into
`main` 2026-10-09 (Thomas).

**Idea (Thomas, 2026-10-09; put to Karl 2026-10-13, who agreed to build it and compare: "try doing it that way and
see what happens"; adoption after the results): the arbitration rule for RFA terminal value.** "the arbitration model
is really interesting and could be a way to depress RFA terminal value if we decided. For the same reason the QO
chain could overvalue draft picks and the arb rule is proposed there, maybe that could work for the RFAs." The
player model prices a contract's RFA control years on the same qualifying-offer chain (`rfa_terminal_value.py`;
directive 4 detail 3, open decision 1), so it carries the same overstatement the pick look measured. Costing
control years at market from arbitration eligibility (CBA 12.1) on both sides would give picks and players one
control-year cost rule, which also bears on the pick/player cost asymmetry (STANDING_FLAGS 2026-10-09). Touches
locked choices (the control-year pricing); nothing is changed without Thomas's decision.

**Draft and prospect restart, 2026-10-09: reading week.** The specification so far is in
`MODEL_DIRECTIVES.md` directive 6. Supervisor meetings: Tue 2026-10-13 2:30 PM, Thu 2026-10-15 11:00 AM.
1. ~~**Write (for Tuesday):** a one-to-two page summary~~ DONE 2026-10-09: `40_DOCS/Supervisor_Drafts/Valuing
   Draft Picks.docx` (v1, 11 pages, read as an info dump; rewritten 2026-10-09 as v2.0, 7 pages, on a four-point spine Thomas
   approved; prospects get their own document when that model is built). Set out as the
   problem, then the approach, then what is still open. A reader-facing document: it does not name the
   supervisor or answer the meeting.
2. **Do:** the first look at the pick regression. Price each drafted player's seasons in dollars over
   the window to the end of the qualifying-offer chain, regress the dollars on slot (with and without
   draft-year indicators), with the WAR version beside it. Charts, not a locked curve. Count done
   (2026-10-09): only the 2017 class runs past 2025-26, 29 of 217 picks by one season (directive 6).
   Settled (Thomas): keep 2017 as it is, stated as a limitation; report the leave-2017-out refit and
   bring it back to Thomas only if it moves the curve.
   First look done 2026-10-09 (`25_TESTS/pick_regression_first_look.py`). Decided: partial NHL seasons
   scaled under 10 games; 82/48 for 2012-13 (v1.1 re-run). Shape decided (Thomas): Bacon's probabilities,
   validated against our slot curves. Star chance alone (Thomas). ADOPTED (Thomas, 2026-10-09):
   surplus = $31.37M x P(star) through zero; provisional on the remaining tests (item 3).
   Tests done and decided (2026-10-09): no slides, negatives kept, goalies pooled; re-fit the scale on them.
   Scale: knowable at each trade season (classes T-9 and earlier), pooled as sensitivity (Thomas).
   Checks done (star rates match; lapsed rights zeroed). BUILT 2026-10-09: `20_CODE/pick_curve.py`,
   `20_CODE/traded_pick_values.py`. Still owed for picks: resolve the 113 conditional picks (met or not);
   the arbitration cost alternative as a sensitivity before the back-test is read.
3. **Do:** the tests in directive 6 (straight line against log of the pick; slope by year; negative
   careers; top 10 and top 15; slides against none), scored on draft classes left out one at a time,
   resampling classes; declare the bar in the script first.
4. **Do:** the top-pick look. How often a top pick's second contract was a long deal rather than a
   qualifying offer or bridge, and its cap hits against the qualifying-offer chain. First check which
   source covers second contracts signed before 2018-19 (the PuckPedia export starts in 2018-19).
5. **Do:** list every trailing weighting in the code the restart calls (directive 6's first check).
6. **Do:** the leave-the-class-out check for the overlap between the curve's classes and the traded
   picks (STANDING_FLAGS 2026-10-09).
7. **Do:** build the end of the qualifying-offer chain from the CBA (age date and what counts as a
   season, cited from the CBA text) and check it against PuckPedia's UFA year for every drafted player
   who has one. Add goalies to the tests (with skaters, separate, left out; Thomas's first guess:
   skaters only). Thomas wants age rules CBA-based across the project: list each place the model
   reads an age, the date it uses, and where that differs from the CBA, for Thomas to decide.
8. **Do (prospects, after the pick curve):** a plain-English specification: slot as the starting
   estimate (none for undrafted players), production history adjusted to NHL terms, size, age.
   Before the Elite Prospects-to-NHL bridge is used: resolve Nick Henry and Tyler Vesel.
9. **Do (reading week, from the meeting):** find every place the model weights a player's seasons or
   pulls him toward the league or comparables, and make them the same; goalies stay the exception (35%
   own, 65% league). Known: `skater_value_engine.py` 60/40 (`W_T1, W_T2`); the goalie engine's RAW
   regime (parity gate only). Each change is Thomas's decision.
10. **Do (from the meeting):** add to `Pricing, Control Years, and Contract Value.docx` why the full
    cap hit is kept after a player leaves (some departures leave it on the cap; no contract-specific
    relief is modelled). Cap growth stays at 3%, no sensitivity for now (Thomas, 2026-10-09).

**Triage of the open list, 2026-10-04 (Thomas).**
- **Parked until the model is complete:** the defence premium and the three carried limitations
  (items 5 and 6 below). A possible finding, not a current priority.
- **On hold until Karl is up to speed on the model:**
  - the draft and prospect pillars (the 2026-09-28k entry: the Elite Prospects pull, the bands'
    break test, the 161 conditional picks, the future-pick premium and last-draft reading, goalie
    birthdates, the two ID exceptions);
  - the back-test and thesis items: the power analysis's second part; the mid-season split; the
    back-test's realized-value currency; the outcome window, playoffs and the surplus-ratio
    statistic; forced-trade detection and the no-trade-clause cost; the PuckPedia export refresh;
    the qualifying-offer start date; the draft curve's alternative-rule slope mismatch; control-year
    qualification survival; the league-minimum floor stress test; the v3 regression report; the
    merged Erik Gustafsson identities; the market-holdout decision (STANDING_FLAGS holds the
    details of most).
- **Dropped, belonged to xNPV 0 or the retired rebuild:** the aging-pool options, top-50
  comparables and anchor pull-back; the 55/45 weight by player type; the elite aging-weight scripts;
  the per-82 start, CBA age date and 50/30/20 (50/30/20 REINSTATED later on 2026-10-04: the drop rested on D33's wrong
  description; see the starting-level block above); regression-chosen comparable weights and the
  dollar-weighted aging-method comparison; the training-date gap and the simulated-distribution
  comparison.
- **Removed:** the 2026-10-03 meeting follow-ups (item 2 below) and the version-line note for
  `age_join.py` and `join_clauses_to_spine.py` (2026-09-28c).

**The chance of playing before 2019 cannot see contracts, 2026-10-05 (for step 6).** The contract export
starts in 2018, so on valuation pages up to 2018 no training season has a visible contract and the chance
of playing carries no contract information at any season ahead (`25_TESTS/games_playing_followup.py`).
That is most of investigation E0's under-forecast of contracted players; from 2019 they are close to
calibrated. For step 6: contracts starting in 2018 are valued on the 2018 page, which has the same
blindness, and dating forecasts at the signing (directive 5, open decision 2) keeps 2018 signings there.
Decide at step 6 how those valuations are read, or state the limitation.

**Offsetting biases for thin histories, 2026-10-05 (finding, parked with the long-horizon under-forecast).**
On the built forecast the start runs HIGH for players with one or two counted seasons (+0.171 and +0.105
per 82 on skater_forecast v2.1) while the walk after it runs LOW overall, and the two partly cancel:
correcting the start alone (investigation C5, a comparables pool with one-season careers, on the level
only) made the walk and season WAR worse (`25_TESTS/aging_abc_followup.py`). C5 was dropped (Thomas). Any
fix has to address the walk's low bias with the start; read with the star and long-horizon
under-forecast (item 6 below). Not a current priority.

**Draft and prospect pillars, 2026-10-04: restart from scratch (directive 6).** All draft and prospect
modelling decisions retired (D22-D27, D29-D32); data kept. Order: after player directives 1-5 are built and
the delivered-win price is decided, write a plain-English specification step by step with the supervisor,
into the ledger, before any code. Earlier draft and prospect queue entries are superseded. **50/30/20 (Thomas,
2026-10-05):** be certain each step that reads a player's recent seasons uses 50/30/20 where needed; the
old draft curve and the observed-season value still carry 60/40 (`MODEL_DIRECTIVES.md` directive 6).

**Next work (2026-10-04): follow the plan of record in `00_STATE/MODEL_DIRECTIVES.md`.** Step 1: build directives
1-3 on a branch, starting with directive 1's detail 1 (games weighting of seasons), decided with Thomas.

**Model directives, 2026-10-04: `00_STATE/MODEL_DIRECTIVES.md` is the plan of record.** Thomas went
through the xNPV 1 documents line by line and directed five changes (50/30/20 start pulled 65/35 toward
comparables; the curve's level 50/30/20; one 65/35 blend; term-in price line; signing-dated price-line
forecasts) and listed six items to investigate (A-F, closed). No code changed yet. Open choice: the
control-year weight (July method, or xNPV 1's chance of playing). The block below is superseded by
directive 1.

**Starting level, 2026-10-04c: Thomas's go-ahead owed.** Replace xNPV 1's eight-term start (fitted decay) with
50/30/20 games-weighted rate per 82, pulled 65/35 toward the comparable-player average, aged to the valuation
season (`25_TESTS/starting_level_simple_test.py`). Costs 0.9% start RMSE. Changing it re-fits the price line,
re-buckets the qualify rates, and leaves the 2022-2025 confirmation describing the old start.

**From the 2026-10-04 document rewrite: open, for Thomas.**
1. **Decide when a contract's chance of playing reads contract status.** `contract_npv.py` values
   each contract at July 1 of its first season, so a contract signed after July 1 cannot see itself:
   its player is "not under contract" for each of its seasons, while its cap hit counts in full.
   1,533 of 2,759 priced skater contracts are affected (most signed in July). Reading status at
   each contract's signing raises 1,351 of the 1,530 that can be re-dated, median +$0.33M, total
   +$622M, largest +$4.1M (`25_TESTS/late_signing_status_check.py`). `skater_forecast.py`'s
   docstring says contract valuations read status "at a contract's signing", and the rebuild's
   dollar scoring did; the priced sweep does not. Options: pass each contract's signing date as the
   as-of date (a code change; STANDING_FLAGS 2026-09-13 notes the same date gap on the cost side),
   or keep July 1 and correct the docstring. The pricing document (Section 3) describes the code as
   it runs and will need its paragraph updated if the code changes.
2. **Read the four rewritten supervisor documents** (`40_DOCS/Supervisor_Drafts/`, now describing
   xNPV 1; the xNPV 0 versions are in `90_ARCHIVE/2026-10-04/Supervisor_Drafts/` and in git).
   Points in them that are new to the record: the price-line specification tests and the Game Value
   check were run on the trailing total and have not been repeated on the forecast; contract status
   is a channel through which club decisions reach the valuation; the draft curve and player
   contracts sit on different price lines, so the price of a delivered win (item (a) of the
   2026-09-14 aging-pool entry below) now also decides how picks compare with players.
3. **Not repeated on xNPV 1's line (carry):** the nonlinear-line, contract-length, RFA/UFA and
   2018-19 versus flat-cap tests, and the Game Value circularity check on the forecast itself.

**xNPV 1 follow-ups, updated 2026-10-03: open, in order.**
1. **Laptop, after syncing the archive commit (2026-10-02k), in this order:**
   1. DONE 2026-10-03: `25_TESTS\xnpv0_removal_check.py` PASS. All 3,149 contracts are identical
      to the dollar.
   2. DONE 2026-10-03: archive copies from 7f91f0e, 104 files.
   3. DONE 2026-10-03: the rebuild's untracked outputs moved to the archive.
   4. DONE 2026-10-03: Update-Dashboard ran clean on the new code after a sync. Thomas: "all good".
   - Thomas accepted the switch comparison on 2026-10-02 (goalies unchanged; skaters net
     +$2,199.8M). The defence questions wait (item 5).
2. **Supervisor meetings, Tue 2026-10-06 1:00 PM and Wed 2026-10-07 10:00 AM: topics to raise.**
   This is the meeting agenda, not a task.
   - xNPV 1's changes and the locked decisions they revise: aging (D3), negative starts (D12 v3),
     exit risk (D18), and xNPV 1's own price per win. The aging document reviewed last week
     described xNPV 0, and four things committed to in that meeting are already in xNPV 1: no
     future data, additive changes, three seasons, and games played.
   - The 2022-2025 confirmation result, and its second use: the built forecast, scored once on the
     same seasons on 2026-10-05, beats the old chain in 2,000 of 2,000 resamples (RMSE 0.8932 against
     0.9724) and the 10-02 forecast on squared error in 1,954 of 2,000 (0.9001), not on absolute error.
   - The unit question (the old price per win was fitted per trailing win, xNPV 1 forecasts wins).
     Settled 2026-10-05: xNPV 1 prices on its own line, and delivered wins are priced on the same
     line (open decision 3), for players and picks alike.
   - The defence premium (47% per expected win), which the separate defence slope prices as fair
     value (`40_DOCS/model_evidence/xNPV1_Price_Line.md`). Both are identification points.
   - Timeline agreed at the last meeting: document review done by reading week; fixes over reading
     week; the paper to the second reader before the end of November.
   - [REMOVED 2026-10-04, Thomas] The meeting follow-ups added 2026-10-03 (coefficient tables,
     average games played, an O'Reilly worked table, the 55/45 check, the three-season weights, the
     two corrected meeting answers, the reference check, the future-year pick check, the three
     rewritten drafts' untraced figures, the small spreadsheet edits). The yardstick changes were
     already tested (each under 0.01%) and are not a decision owed. Future-year picks: freezing a
     pick at its projected slot when traded was decided earlier; no code check is owed.
3. **Archive: done in the tree 2026-10-02k.** xNPV 0, `valuation_walkthrough.py` and `50_REBUILD/`
   are removed. The archive copies come from item 1, steps 2 and 3.
4. DONE 2026-10-03: `ep_age_scraper.py` archived from 02f6fda.
5. **Parked, a possible finding (Thomas, 2026-10-02): where does the defence premium come from?**
   **Stays parked until the model is complete (Thomas, 2026-10-04). Not a current priority.**
   On xNPV 1's line a defenceman's expected win costs 47% more than a forward's. There are three
   readings, and they predict different shapes.
   - **Positional scarcity.** Teams fill 4 top-four defence slots against 6 top-six forward slots.
     In a market where wins are interchangeable across positions, scarcity should move what the
     *marginal* defenceman earns (a defence intercept). It should not move the price per win,
     because WAR already measures each player against replacement at his own position. Scarcity
     can raise the price per win only if wins are not interchangeable: someone has to play 24
     minutes against top lines, and a forward cannot fill that job. That reading makes the
     premium real value.
   - **WAR under-measures defencemen.** The July review found WAR tracks an independent
     benchmark at 0.28-0.30 for defencemen against 0.65 for forwards. Defencemen's WAR also
     regresses harder (0.62 of the trailing total against 0.73). This predicts a slope premium.
   - **Clubs overpay defencemen.** This also predicts a slope premium. It is the only reading
     under which the premium is mispricing.
   - **Already known:** at zero trailing wins, forwards and defencemen are paid the same median,
     $0.886M (Stage 3, item 3.4). That is why the line has a common intercept, and it leans
     against pure scarcity.
   - **Test, laptop:**
     1. On the 2,347 price-line contracts, fit four lines on identical rows: one line; a defence
        intercept only; a defence slope only (today's); both. Score each alone and combined. Do
        it on both the trailing total and xNPV 1's forecast.
     2. Compare the pay of the marginal roster defenceman (seventh by ice time within each
        team-season) with the thirteenth forward's ($0.984M median, July review). Scarcity
        predicts the seventh defenceman earns clearly more.
   - **What it can and cannot settle:** a significant defence intercept would support scarcity.
     A pure slope premium leaves under-measurement and overpaying apart. Telling those two apart
     needs an outcome WAR does not supply (the Game Value metric is the candidate). Nothing
     locked changes unless a result is adopted.
   - **Why it matters:** the separate defence slope prices the premium as fair value. A
     defence-wide mispricing therefore cannot appear in the back-test unless this is resolved.
   - **Now carries money (2026-10-02j):** 12 of the 15 largest rises in the switch comparison are
     defencemen.
   - **A second fit to test against:** the rebuild's currency (`production_currency.py`, term in
     the line) puts the defence premium in an intercept (+0.0054 of cap), not a slope.
6. **Carry, parked with item 5 until the model is complete (Thomas, 2026-10-04):**
   - the nine-season participation window;
   - the long-deal gap;
   - the star under-forecast.

**Model choice, 2026-09-30i: DECIDED 2026-09-30j (D33): Model 6, now named xNPV 1.**
- Candidates: Model 3, Model 6 (+ contract status), and either with participation fitted on the last
  nine seasons (a borderline pass).
- The star under-forecast is five generational players, to be stated as a limitation
  (`Star_Miss_Checks.md`).

**After the contract-status test, 2026-09-30h: open.**
1. Decide between Model 3 and Model 6 (contract status is a small consistent gain, just short of the
   declared bar on season error).
2. Explain why the current model's season figures differ between the merged birthdate file (laptop)
   and production's age join (cloud).
3. Record the late star miss (-0.26 over seasons 1-5) and the long-deal gap as limitations, unless a
   new idea appears.

**Contract status in Model 3, 2026-09-30g: laptop run owed.** Run
`python 50_REBUILD\code\run_contract_status_test.py` and send back
`50_REBUILD/output/contract_status_run_log.txt`.
- **Model 6** is Model 3 with contract status in its chance of playing (the adopted rebuilt model's
  settings).
- **Model 7** is the adopted rebuilt model with the games-share change, so Model 6 against Model 7
  differs only in aging.
- The rule was declared in the runner. Dollars are reported beside, with guards that reproduce the
  2026-09-30 re-score.

**Late star miss, 2026-09-30f: simple terms ruled out.**
- Next: Model 3 with contract status in participation. It needs the contract export, so it runs on
  the laptop.
- Otherwise record the -0.30 star bias (seasons 1-5) as a stated limitation.

**After the dollar re-score, 2026-09-30e: open.**
1. Score the rebuilt model with the games-share change (`star_candidates.RebuiltGamesLevel`) in
   dollars. This is the fair test of comparables against the fitted equation.
2. Decide on the games-share change.
3. The long-deal under-valuation: every new forecast is about $2M further under than the current
   model on six-to-eight-year deals (41 contracts).

**Dollar re-score, 2026-09-30d: running on the laptop.**
- The first table is in (session log): the fixed current model with the games-share change has the
  lowest dollar RMSE.
- Read nothing into it until the full `dollar_rescore_run_log.txt` is back.

**Dollar re-score, 2026-09-30c: re-run owed.** `exit_hazard.py` v1.3 fixes the singular-matrix
stop. Re-run `python 50_REBUILD\code\run_dollar_rescore.py` after pulling main. If its console
shows an `[exit_hazard v1.3]` line on a goalie table (fewer than about 1,000 transitions), goalie
values changed and the dashboard should be refreshed.

**Star bias, 2026-09-30b: partly repaired in test, open.**
- The games-share fix (G) is the one change that helps (`Star_Bias_Test.md`). Decide on it after the
  laptop dollar run, which now includes it.
- Still unexplained: the late-horizon rate walk and late participation for 3+ players.
- Untried: contract status in participation for stars, and other constructions of the walk.

**Dollar re-score, 2026-09-30: laptop run owed.**
- `python 50_REBUILD\code\run_dollar_rescore.py` needs the contract export. It scores four models on
  one price line: the current model as revised, the obvious-fixes model, and the rebuilt model with
  and without contract data.
- Send back `50_REBUILD/output/dollar_rescore_run_log.txt`.
- It decides between comparables and the fitted equation within the fixed model: the two tie on season
  error, and the comparables are less biased for stars.

**Step comparison and Karl's regression idea, 2026-09-28l: [DROPPED 2026-10-04, Thomas: belonged to xNPV 0, archived].** (1) Re-score contract dollars
against the corrected current model (laptop; the step-by-step document's Step 4 uses the 2026-09-24
figures). (2) If Karl wants it, test regression-chosen comparable weights (a synthetic control:
weights at zero or above, summing to one) against similarity weights, same harness, only the weights
changed. (3) Thomas to decide whether the step-by-step document goes to Karl before (1).

**Aging method, 2026-09-28k: [DROPPED 2026-10-04, Thomas: belonged to xNPV 0, archived].** Regression against comparable players, aging alone
(`40_DOCS/model_evidence/Aging_Method_Test.md`). The regression is better on most players' rates; the
comparables are better on 3+ win players. Next: a dollar-weighted comparison (laptop, contract
export). Decide before taking it to Karl.

**Player dashboard, 2026-09-28m.** Double-click `Open-Dashboard.cmd` to re-run the chain and open
the dashboard (about 7 minutes; it stops without opening if a guard fails or GitHub has newer
scripts). The first run applies the two pending birthdate fixes (small moves: largest $3,053 in the
test run). After a new PuckPedia export, the same launcher rebuilds everything from the contract
spines up.

**[SUPERSEDED 2026-10-09 by the restart block at the top: items 2 and 4 (the bands' break test, the
future-pick premium and the last-draft reading) are replaced by directive 6's specification; item 3
(conditional picks) and item 5 (goalie birthdates) stand for later; item 6 moved to the top block.]**
**Draft and prospect pillars, 2026-09-28k: ready to resume on decided designs. [ON HOLD 2026-10-04, Thomas: resumes once Karl is up to speed on the model.]** Plans rewritten:
`01_Draft_Model_Sequence.md`, `02_Prospect_Model_Sequence.md`. Next, in order, when this work resumes:
1. ~~**Laptop / this machine: run the Elite Prospects pull**, then the bridge again.~~ **Done
   2026-10-08/09** (`ep_extract.py` v3.5, finished 2026-10-08 22:24): 679 of 680 league-seasons for
   skaters, 677 of 680 for goalies (gaps: Czech U20 2019-20, which EP does not have, and OJHL goalies
   2006-07 and 2007-08, where EP's OJHL tables hold one skater each); 4,953 of 4,953 bios, none blank,
   none without a birthdate. Bridge re-run 2026-10-09: birthdates agree for 4,734 of 4,760 drafted
   players; the other 26 have matching surnames (25 full names) and the same birth year, the dates
   differing by a day/month swap (3) or a few days to six months (23): source typos, not wrong matches.
2. **Draft: the break test for the bands (D29)**, compared against a smooth decreasing fit on the same
   held-out draft classes. Then re-run `future_pick_premium.py` on the new curve and re-examine the 6
   unexplained unbalanced bundles.
3. **Draft: hand-code the 161 conditional-pick rows** into year and round (D31: conditions met).
4. **Decide** the future-pick premium (options in 01, step 3) and confirm D30's reading (last draft
   held, not in-season standings).
5. **Goalie birthdates** from the NHL stats API goalie-bios endpoint (96 of the 98 missing found,
   tested), then the goalie exit hazard on pre-valuation seasons.
6. **Resolve two id exceptions** before the bridge is used: Nick Henry (PuckPedia's NHL id looks
   wrong) and Tyler Vesel (two EP profiles).
Deferred: the player-model choice, to the next supervisor meeting (with further tweaks, and the
player-comparables model or the regression approach). Dropped: the Docs 1-5 read-through and
page-layout check.

**Aging, 2026-09-28c: both earlier items decided and coded; three open.**
(1) LAPTOP RE-RUN: DONE 2026-09-28 -- the player chain ran on the revised code (counts and guards as recorded; NPV p10 -7.80 to -8.10). `age_join.py` DONE and verified 2026-09-28 (1,276 EP matches, 99.9% of rows).
The 10 sibling/namesake birthdates are corrected in `age_join.py` Pass 5 (hand-verified by Thomas),
with a guard on shared identifiers. Re-run DONE and verified 2026-09-28 (identical to the expected table; 43 rows changed).
Also unverified: "Mikko Lehtonen F" / "Alex Picard F" share an Elite Prospects birthdate. Then the
player chain in the documented
order (`skater_value_engine.py`, `skater_forward_projection.py`, `rfa_terminal_value.py`,
`exit_hazard.py`, `contract_npv.py`, `contract_npv_panel.py`). It needs the contract export.
`age_join.py`'s run log should show about 1,276 on its "Pass 4 EP matches" line; if it shows 0, stop.
(2) `valuation_walkthrough.py` rebuilt per page (O'Reilly and Pacioretty on 2018, Kadri on 2019,
each with its own yardstick). Until then it stops by design.
(3) Exit hazard on pre-valuation seasons: TESTED 2026-09-28 (`40_DOCS/model_evidence/Exit_Hazard_Window_Test.md`). Expanding window (2007 to t0-2): Brier -5.8%, season-WAR RMSE -0.32% against the 2018-2024 table, 2000/2000. ADOPTED 2026-09-28 (D18 revision, `contract_npv.py` v1.5). Laptop re-run DONE 2026-09-28 (1,359 contracts moved, net -$188.1M; guards as recorded). Goalie hazard: still 2018-2024; a pre-valuation version is BLOCKED on goalie birthdates for pre-2018 retirees (Elite Prospects goalie scrape needed; `ep_age_scraper.py` handles F/D only). Two more Elite Prospects birthdate fixes (Alex Picard F, Mikko Lehtonen F) take effect at the next `age_join.py` run.
Also: the rebuild's recorded comparisons against "production" predate the revision.

**Branches integrated into main, 2026-09-25b.** `main` (`ded9e18`) now carries the player-model
rebuild (all of `50_REBUILD/`), the aging walkthrough, the plain-language overview, and the two
2026-09-14 sessions (elite aging audit; cap inflation, the g/rho flag, the discount-heterogeneity
sequence). Nine of eleven GitHub branches are contained in main. Left out on purpose: the
pre-migration history (`claude/wizardly-goodall-25okn3`; its three CLAUDE.md rules were ported) and
the unpinned third-party plugin (`claude/nifty-euler-u5c5vm`). Built and pushed by
`integrate_branches.py` v1.2 from the laptop. `00_STATE/MANIFEST.csv` re-audited against
`git ls-files` the same day (2026-09-25c, below). No model, state figure or locked decision changed.

**Manifest re-audited; repository tidied, 2026-09-25c.** `MANIFEST.csv` reconciled against the
tracked tree: every git-tracked file under `00_STATE`, `10_SOURCE`, `20_CODE`, `40_DOCS` and, new
in scope, `50_REBUILD` has one row with its git blob hash and blob size; rows for files no longer
tracked were removed; the `dropbox` and `local` rows (outputs and the game-log DB) are untouched
because they cannot be checked from git. `env` (an old template copy, no keys) and `debug.log`
(the Dropbox client's crash log) were untracked and ignored. The 2026-09-11 Doc 2 review log from
the retired pre-migration branch is preserved as `sessions/2026-09-11e.md`. Branch deletion is
Thomas's to run (the cloud session may push only its own branch).

**Player candidate closed; scorecard corrected; model choice deferred, 2026-09-24l.** Per review
`57d0be8`: the rebuilt skater model closes at Phase 5 with its recorded limitations; which player
model to commit to is DEFERRED until the separate draft-pick and prospect models are taken up again.
No further forecast experiments on the player model. `run_model_scorecard.py` v1.1 reports production's
answerable sample beside the full one (4,632 of 40,510 season rows and 65 of 1,176 contracts are the
adapter's fallback where production has no anchor). Answerable season rows (35,878): RMSE 0.9129
current vs 0.8640 adopted (5.4% lower; 2000/2000), MAE 0.5626 vs 0.5082. Answerable contracts
(1,111; primary line as fitted): $3.648M vs $3.614M (adopted lower 1246/2000), MAE $1.854M vs $1.761M
(1934/2000). Full-sample figures unchanged. `Model_Scorecard.md` corrected: 2022-2025 previously
inspected by about thirty variants, not sealed; pooled calibration is not per-contract; 6.1% is RMSE
(11.9% in mean squared error); B has the slightly lower dollar absolute error; the reconciliation does
not split term pricing from forecasting. CLAUDE.md: two rules. No production change, no merge.

**Aging walkthrough, 2026-09-25:** new viewer `20_CODE/valuation_walkthrough.py`
v1.0 works the production aging curve through for O'Reilly (2018), Kadri (2019)
and Pacioretty (2018) on their trade dates: WAR, eight-measure profile, the
shared yardstick, every comparable's distance and weight, the pull toward
"players like him", each yearly step, and projected WAR. Writes a live-formula
workbook to `30_OUTPUT/aging_walkthrough.xlsx`. Six guards tie it to production
(weights to 1e-12; workbook evaluated with Excel operator rules to 1e-9).
Verified on practice ages only: the real `WAR_with_age.csv` is not in the cloud
container. Real run and the `40_DOCS` explainer are open. Production unchanged.

**Open from the 2026-09-25 working session (before Monday 2026-09-28, 9:00):**
1. Run `python 20_CODE/valuation_walkthrough.py` against the real `WAR_with_age.csv`
   (full mode on the local machine, or in the cloud once dl.dropboxusercontent.com
   is allowed). First confirm the log shows the documented fit: 1,478 careers,
   7,531 comparable profiles, yardstick 2.526.
2. Write the `40_DOCS` aging walkthrough explainer from that run's numbers
   (mechanism text drafted; optional for the session).
3. [DROPPED 2026-10-04, Thomas: belonged to xNPV 0, archived] Queued from the session, not started: express the starting level as a per-82
   rate to match the curve; move the age cutoff from February 1 to the CBA age
   date; assess the suggested 50/30/20 three-season weighting. Each changes a
   locked setting and needs a deliberate revisit.

**Player candidate acceptance closed, 2026-09-24:** independent review of
`7b046a3` closes both scoring repairs. Full suite 48/48; all ten identity-field
mutations rejected; precision mutation rejected. Both rebuilt point values,
simulated means and realised targets are exactly unchanged on 1,176 ended
contracts. Corrected calibration reproduces. The Player Model candidate closes
at Phase 5 with recorded limitations; adoption/drop remains deferred until
separate Picks and Prospects work resumes. No candidate merge or production
change. The new scorecard needs reporting corrections: 4,632 of 40,510 season
rows are adapter fallbacks, not production forecasts; on 35,878 answerable rows
A still beats production (RMSE .8640 vs .9129, 2,000/2,000 resamples). Later
pages were previously inspected, not historically sealed; pooled calibration
does not establish each contract's calibration. No new forecast search is
requested. See `40_DOCS/model_evidence/reviews/Player_Acceptance_Closure_Review_Codex.md`.

**Recency review closed, 2026-09-24:** independently reproduced `293f4d6`:
46/46 suite, 40,510 forecasts, 1,217 valued contracts, 1,176 ended terms.
Wins: 69/2000 overall, 463/2000 stars, 155/2000 main dollars, 116/2000
sensitivity dollars. Keep adopted; close the current star-residual search as a
measured limitation. Correct season WAR bias at h1 to -0.419 (-0.170 is h0);
h3 -0.643 and h5 -0.866. This is a group forecast bias, not a measured dollar
undervaluation of each star contract. All seven pages preserve regression rows,
targets, and design; exact weights, future invariance, all-ones identity, and
half-life mutation checked. Proceed to matched simulation comparison,
development dollar scoring, and production reconciliation. Phase 5 remains open.
See `40_DOCS/model_evidence/reviews/Star_Recency_Review_Codex.md`.

**Sustained-quality candidate reviewed, 2026-09-24:** `f83240a` reproduces;
46/46 suite plus independent lag/fallback/date/sample checks pass. Adopted
forecasts unchanged on 40,510 rows. Sustained candidate wins 0/2000 pooled
squared error, 0/2000 star squared error, 42/2000 main dollars and 85/2000
sensitivity dollars. Keep adopted. Correct 'every score worsens': season MAE
improves 0.456457 to 0.456009 (1897/2000 draws; 95% difference interval includes
zero); participation unchanged. End-to-end horizon drift is not monotonic at
every step and does not identify a calendar-period effect. Recommend one declared
five-season-half-life weighting sensitivity on all existing aging rows, same
formula and primary currency. Verify row identities/targets and exact intended
weight factors, not unchanged weights. No sweep or implementation/adoption here.
Consider retaining subgroup bias as a limitation if it fails absent new evidence.
Review: `40_DOCS/model_evidence/reviews/Star_Sustained_Review_Codex.md`. Phase 5 remains open.


**Star-walk diagnostic reviewed, 2026-09-24:** `55f23cb` reproduces. Fresh full
cohort and independent audit verify every input, weight and arm on 876 rows
(84 careers; 492 distinct transitions). Observed change -0.112; prior-input curve
-0.352, current-input -0.328, forecast path -0.279, survivors-only -0.307.
Career-resampled intervals retain negative step error. Proceed to a declared
sustained-quality candidate, retaining the adopted baseline. Interpret this as
excess predicted decline on selected observed transitions: recursion is not
required for the miss, but selection and all path issues are not ruled out.
Selection: 983 calendar-observable rows, 894 three played, 883 three >=10-game
seasons, 876 with age. Historical survivor fitting does not remove future-cohort
selection. Model/suite unchanged from the previously verified 46/46 checkpoint;
new diagnostic independently audited, full suite not rerun. No adoption or
candidate merge; Phase 5 remains open. See `40_DOCS/model_evidence/reviews/Star_Walk_Review_Codex.md`.


**Multi-season aging candidate reviewed, 2026-09-24:** candidate `3ba71cd`
(model/report `7bff643`) reproduces. Full suite 46/46. Independent arithmetic,
required-lag, row alignment and future-corruption checks pass; fitting rows and
weights match on all seven pages. Adopted forecasts unchanged on 40,510 rows.
Multi-season star h5 bias -0.956; star/pooled season wins 1/234 of 2,000;
main/sensitivity dollar wins 826/778. Retain adopted model. Proceed to a short
diagnostic with corrected scope: actual harness stars use a 60/40 two-season
WAR total with fallbacks, not a three-season weighted total. Freeze page fits,
compare training-aligned lagged observations, current observations and projected
levels on common transitions. A one-step pass/fail cannot identify recursion
versus cohort selection by itself. Failed substitution does not establish the
cause of the original bias. No adoption or candidate merge; Phase 5 stays open.
Review: `40_DOCS/model_evidence/reviews/Star_Multi_Review_Codex.md`.


**Matched-aging repair closed, 2026-09-24:** reviewed `670b614` in isolation.
46/46 checks pass, including all 41 registered variants. Independent sample and
weight-only mutations fail check 46. Adopted aging coefficients are bit-identical
to the previous implementation on all seven development pages; matched and hinge
fits preserve its rows/weights. Season and primary-dollar counts reproduce exactly; final row-level audit confirms the adopted forecast is unchanged on all 40,510 rows.
Keep the adopted forecast and proceed to the multi-season-level candidate as an
experiment. The double-pull explanation is a hypothesis. Failure of the specific
hinge at 2 wins does not reject all nonlinear level effects; its five-year star
bias is unchanged but star RMSE improves slightly. Documentation cleanup can
accompany the next experiment. No candidate merge or adoption by this review.
Phase 5 remains open. See `40_DOCS/model_evidence/reviews/Star_Matched_Closure_Codex.md`.


**Star-residual review, 2026-09-23:** reviewed candidate `477316d` in isolation.
Keep the adopted status forecast. The no-level aging experiment changes both
regressors and fitting rows: 7,164 to 9,459 on the 2021 page. Removing only the
terms on the original rows reduces star h5 rate bias from -0.921 to -0.328,
while worsening the lowest tier; pooled squared-error improvement remains
inconclusive and absolute error worsens. Separate this from the added-row effect
before selecting the next aging specification. Correct the module's unsupported
claim that missing-lag rows receive an age-only fit. Full suite: 45 passed,
zero skipped or failed. Prior status-adoption closure stands; its three reporting
corrections are applied. No candidate merge or default change. Phase 5 remains
open. Review: `40_DOCS/model_evidence/reviews/Star_Residual_Review_Codex.md`.

**Player model scorecard; Phase 6 set aside, 2026-09-24k** (the model decision is now deferred, see
2026-09-24l). Review
`674fe67` merged: acceptance results reproduce; two scoring defects fixed (the scorer now checks
player, dates, seasons, term, pricing quarter and fixed pricing inputs field by field and prices each
target from its own row, check 47 extended; dollar ties at a declared 6-decimal precision, check 48).
Valuations identical after the repair; calibration refreshed (adopted passes pooled tests; previous
misses its 50% band by 5.4 points). Closure of the Phase 5 acceptance review is for review. **Thomas:
Phase 6 is not part of the model rebuild** (picks and prospects are separate, unfinished models); the
player rebuild ends at Phase 5, followed by a decision between the current and candidate models.
Scorecard (`run_model_scorecard.py`; current = production chain via `ProductionChain`): season WAR
RMSE 0.868 current, 0.815 adopted, 0.816 previous (2000/2000; better at every horizon); Brier 0.231
vs 0.133; contract dollars on one line: squared error $3.548M vs $3.513M (adopted lower 1237/2000,
not decisive), absolute $1.771M vs $1.675M (1962/2000), bias −$0.14M vs −$0.55M. Current
over-forecasts good players (3+ +0.99 at valuation); candidates under-forecast stars at long
horizons. Recommendation: carry the adopted candidate forward. Which player model to commit to:
deferred until picks and prospects resume (2026-09-24l). Also corrected: the stress tests' comparator is the flat benchmark, not the live
chain. Suite **48/48**. See `40_DOCS/model_evidence/Model_Scorecard.md`.

**Phase 5 acceptance: skater dollar scoring, 2026-09-24j.** `run_skater_dollar_scoring.py` scores
each development contract's term, point and simulated (2,000 paths), for the adopted and the previous
skater leader on ONE line (adopted's primary, previous's sensitivity), realised target asserted
identical; 1,176 ended terms, 767 players. Adopted wins the declared primary score: point RMSE $3.513M
vs $3.529M (previous lower in 1/2000), simulated $3.513M vs $3.526M (15/2000); on absolute error the
previous leader's simulated mean is lower (2000/2000; $1.743M vs $1.758M). The adopted simulated
distribution passes the pooled calibration tests (PIT 80%/50%/mean/variance and own-draw coverage);
the previous one is too narrow in the middle (50% band −5.8 points; PIT variance 0.091). Simulated
mean vs point (adopted): same RMSE, bias −$0.335M vs −$0.549M, MAE higher. Scoring code moved to
shared `dollar_scoring.py`; goalie runner reproduces exactly on it; check 47. With the identity and
the reconciliation already current, each Phase 5 acceptance item has a current run on the adopted
leader; closure is for review. Suite **47/47**. See `40_DOCS/model_evidence/Skater_Dollar_Scoring.md`.

**What counts as a star, tested, 2026-09-24h.** The inherited 3+ cut-off (60/40 two-season
trailing total; `forecast_harness.subjects_at`) was tested against eight alternatives declared
before the run (fixed 2.0–4.0; top 2/5/10% of each page; top 5% by trailing rate) in
`run_star_definition.py`. Three wins is about the top 3% of ~990 skaters on every page (the top 5%
starts at 2.37–2.64, the top 2% at 3.23–3.66; D20 proration already puts shortened seasons on an
82-game basis). With no cut-off, the adopted leader's miss grows gradually through the 95th
percentile and steps up above it (five-season rate miss −0.05 to −0.22 below, −0.52 at 95–98th,
−1.04 in the top 2%). The headline's size depends on the cut-off (−0.50 at the top 10% to −1.18 at
4.0+), not its direction. Six of eight candidates' star-group verdicts are unchanged under every
definition; the second level slope's depends on it; no adoption decision does. **Decision (Thomas):
three wins kept as a tested, reasonable measuring stick; results recorded; no extra reporting
convention.** See `40_DOCS/model_evidence/Star_Definition.md`.

**Star residual retained as a stated limitation, 2026-09-24g.** Review `ebc9f9b` merged
(sustained-level results reproduced; corrected: absolute error improved slightly, so not "worse on
every score"; the horizon pattern does not show older seasons are the cause; the sustained
construction never carried observed consistency forward). The one predeclared recency sensitivity
(aging rows kept, weight halved per five seasons of age; check 46 asserts rows and weights) came out
slightly worse, against a pre-run prediction of a small star gain: pooled 69/2000, star tier
463/2000, dollars 155/2000 and 116/2000, stars −0.947 five out (adopted −0.921). Not adopted. Eight
constructions scored, none separating on the declared primary scores, so the star residual is kept
as a quantified limitation: the 3+ tier's rate is right at the valuation season and 0.27 / 0.63 /
0.92 low one / three / five seasons out (season WAR 0.42 / 0.64 / 0.87 low; corrected from 0.17, the valuation-season figure), located in the aging
curve's step. Reopen only on new evidence for a specific repair. Suite **46/46**. See
`40_DOCS/model_evidence/Star_Residual.md`.

**Star residual v1.3, 2026-09-24f: a sustained-quality aging level does not help.** Review
`6a14784` merged (diagnostic reproduced; 84 players, 492 distinct transitions; career-resampled
excess −0.240 [−0.347, −0.130]; survivor selection not removed; write-up qualified). Candidate: the
aging curve gets min(rate at t−1, t−2) as a second level (same rows and weights; check 46). Recorded
before the run: its slope is negative (−0.034 per win), so no star gain predicted. Result: pooled
0/2000, star tier 0/2000, dollars 42/2000 and 85/2000; stars −1.017 five out (adopted −0.921); every
tier more negative. Not adopted. The adopted leader's miss drifts down with the horizon in every tier
(0.19 to 0.34 over five seasons below the top, 0.89 for stars). Untested next: an aging curve fitted
on, or weighted toward, the seasons nearest each page. See `40_DOCS/model_evidence/Star_Residual.md`.

**Star walk diagnostic, 2026-09-24e (hindsight; localisation, not a verdict).** Review `a9e039c`
merged: the star tier is the harness's 60/40 two-season total with fallbacks, not a three-season
weighted total (corrected); the multi-season result rejects that repair, not double shrinkage
(corrected). `run_star_walk_diagnostic.py`: page fits frozen, the harness "3+" tier, 876 common
transition rows (t−1, t, t+1 played), same weights. Observed change −0.11 per 82 a season (≈0 for
two seasons); the frozen curve predicts −0.35 on realised t−1 levels, −0.33 on realised current
levels, −0.28 along the forecast's own path. So the excess is in the curve's step, not the recursion;
imputation is a small part (survivors-only −0.31); membership matters in part (one-season 3+ group
over-predicted by 0.13 out of sample, harness stars by 0.24, 2-to-3 tier by 0.04). See
`40_DOCS/model_evidence/Star_Residual.md`.

**Star residual v1.2, 2026-09-24d: the multi-season aging level does not help.** Review
`82e9db8` closed the sample-matching repair. The next candidate measures the aging curve's level on
a weighted three-season rate (same rows and weights; check 46). Recorded before the run: it steepens
the level slope (−0.071 against −0.062 per win), the opposite of the "pulled back twice" hypothesis.
Result: stars −0.956 five seasons out (adopted −0.921), star tier 1/2000, pooled 234/2000, dollars
826 and 778/2000. Not adopted; this rejects that repair, not double shrinkage as a mechanism. Where the curve's
training pairs and the forecast's star tier part company is not yet located. Stale descriptions
cleaned (aging docstring, runner, report file list, hinge wording). Suite 46/46. See
`40_DOCS/model_evidence/Star_Residual.md`.

**Star residual review applied, 2026-09-24c.** The no-level aging candidate changed the curve's
sample too (7,164 rows against 9,459 on the 2021 page); the lagged-level fit drops pairs without a
prior season, and a code comment wrongly said they were kept. Now: an aging fit fingerprints its rows
and weights; `sample="lagged"` holds them fixed; check 46 (mutation-tested). Suite **46/46**. The
matched no-level curve reproduces the review (stars −0.328, lowest tier −0.351, RMSE 0.8133):
pooled 1610/2000, dollars 1531/2000 and 1473/2000, MAE worse; not adopted. The next candidate, a
second level slope above 2 wins, does nothing for stars (−0.925) and is worse (263/2000; dollars
180/2000). Diagnostic: the curve fits single-season changes by prior-season rate (3+: −0.23 observed,
−0.27 fitted); the forecast applies it to a shrunk multi-season rating, so stars may be pulled back
twice. Next candidate: the curve's level measured on a multi-season rate. See
`40_DOCS/model_evidence/Star_Residual.md`.

**Star residual located, not repaired, 2026-09-24.** On the adopted leader the three-win-and-up
tier's rate is right at the valuation season (−0.03 per 82) and walked down too fast after it (−0.92
five seasons out; stars who played lost ~0.09 a season, the forecast ~0.27). Three single changes
scored (`run_star_residual.py`): survivors-only aging curve, curve without level terms, per-season
regression. Removing the level terms cuts the stars' five-season rate miss to −0.26 (tier error
lower 1975/2000) but walks the lowest tiers down too fast; none separates on the primary scores
(pooled season WAR 1130–1601/2000; dollars 1065–1212/2000 on the adopted line, 449–734 on the
sensitivity line). Nothing adopted. Next candidate to design: a level effect that differs by tier.
See `40_DOCS/model_evidence/Star_Residual.md`.

**Contract-status adoption review closed, 2026-09-23:** verified `5864cb7`.
45/45 checks pass; deliberate stale-leader and missing-date reversions are caught.
Fresh simulation, six-forecast comparison, integration, and production
reconciliation complete: adopted point surplus matches exactly on 1,217 contracts.
The complete leakage diagnostic passes and reports 4,764/41,496 unanswered
subject-horizons when last season is removed. Carry-forward sensitivity loses:
119/2,000 primary dollar wins, 124/2,000 on previous currency, 2/2,000 season-WAR
wins. Cliffs decline 34 to 15; clipped terms remain 18. Retain the provisional
status-only baseline and proceed to star forecast residual work. Reporting
qualifications: 28 upward group moves and one downward; clipping averages are
among affected terms. The carried method extends the whole last supported fit,
so its loss does not reject all possible status-effect extensions. Matched
simulation-distribution scoring remains open; Phase 5 is not complete.
See `40_DOCS/model_evidence/reviews/Status_Adoption_Closure_Codex.md`. No candidate merge or
implementation/default change was made by this review.

**Status-adoption review repairs, 2026-09-23h.** The review of `7fee59b` (`acc4a33`) kept the
provisional contract-status leader and found three things; all addressed.
- **One model through the valuation chain.** The market comparison still valued on the old class by
  name ("the adopted candidate"), so the integration refused the fresh artifacts ($1.06M apart on 948
  contracts). It and five diagnostics now take `LEADER` from the one switch; both valuation artifacts
  record their model class and the integration refuses a mismatch by name (check 44). Tiers are cut on
  the adopted model (declared); the previous membership is printed beside it (29 of 1,217 contracts
  move: 28 up a group, 1 down). Integration passes ($0.00 on 1,217); reconciliation rebuilt.
- **Missing history.** The participation model raised `int(NaN)` for a subject with no anchor (both
  leaders); now reported unanswered (check 45). Look-ahead tests: all four pass on the adopted leader,
  and the full diagnostic completes. Stress, uncertainty and coverage rerun on it too.
- **Clipping claim withdrawn.** 0.014 WAR a season was mostly simulation noise; the exact effect from
  the chain's recursion is 0.000415 (max 0.000937). The cliff and the clipped rises are separate.
- **Cliff sensitivity scored and not adopted.** Carrying status past its support removes 19 of 34
  cliffs and no clipping, and is worse on both primary scores (dollars 119/2000 against the adopted
  model; season WAR 2/2000). The adopted model stays the baseline, cliff stated.
Suite **45/45**. See `40_DOCS/model_evidence/Skater_Contract_Test.md`.

**Contract-status adoption review remains open, 2026-09-23:** candidate `7fee59b`.
43/43 checks and the new simulation/point dating guard pass; mean simulated
surplus $0.43M on 1,217 contracts reproduces. Fresh integration fails: the
valuation-sensitivity runner still labels A1HingeExposure as adopted, while
simulation uses A1HingeExposureStatus. Point surplus differs by up to $1.061M
on 948 rows. Update the shared model reference, declare grouping membership,
and rebuild integration/reconciliation. Four leakage checks pass under the new
leader; subsequent missing-history sensitivity crashes on int(NaN), reproduced
with both leaders. Restore missing-anchor handling and finish the diagnostic.
The 15 clipped terms have exact mean absolute clipping effect 0.000415 WAR/season;
0.0142 includes simulation noise. The cliff and clipped rises are distinct.
Keep the provisional model; score a named carry-forward-status sensitivity before
changing it. Previous signing-date and goalie closures stand. Review:
`40_DOCS/model_evidence/reviews/Status_Adoption_Review_Codex.md`. No implementation/default change
or candidate merge in this review. Phase 5 remains open.

**Skater leader: contract status adopted provisionally, 2026-09-23g.** On the closure review's
recommendation, the skater leader is now `A1HingeExposureStatus`: the previous leader with visible
contract status in its participation (period indicator excluded), read at the signing for contract
valuation. Switch: `run_npv_simulation.LEADER`; the no-contract model stays as `PRIOR_LEADER`.
- **Second dating gap closed:** the path simulation's `forecast_blocks` read contract state at 1 July;
  it now reads it at the signing. Check 43 (mutation-tested). Suite **43/43**.
- **Downstream reruns** (each against its own earlier run, own price lines): simulated surplus $0.37M
  -> $0.43M a contract, only the 2019-21 pages moving; control years (deciding as you go) $0.703M ->
  $0.691M; goalie price-line and control-year conclusions stand (level 0.006858, slope 32%, ratio
  0.79; goalie control value $1.051M unchanged).
- **Finding:** contract status enters participation only where training rows support it (from the
  2019 page, up to four to six seasons out), so long terms fall back to the no-contract forecast
  past that range: an eight-year 2021 deal reads ~0.93 through season seven, 0.45 in season eight.
  15 of 1,217 simulated terms cannot reproduce their marginals (2 before). Open decision whether to
  carry the last supported effect forward.
- Reporting qualifications applied: 1,999/2,000 (primary) and 2,000/2,000 (sensitivity), not
  "every"; dollar MAE slightly worse ($1.681M vs $1.679M); goalie decision stays closed.
See `40_DOCS/model_evidence/Skater_Contract_Test.md`, "Downstream, after adoption".

**Skater signing-date repair closed, 2026-09-23:** candidate `d2be5b0` passes
42/42 checks. Independent forced-page and removed-tail-decay mutations fail
check 42; corrupting 3,184 later-signed contracts leaves Chara's attached forecast
unchanged. The signing date now reaches the real skater caller; the existing
no-contract leader is unchanged. Contract-status-only adoption remains a decision,
followed by simulation, control-year, and price-line integration and scoring.
Calibration counts are 1,458 forecast-attached contracts, versus 1,217 priced and
1,176 completed terms scored. The full 11.8-point calibration gap is not causally
attributed to omitting contract inputs. No new goalie evidence or reopening.
See `40_DOCS/model_evidence/reviews/Skater_Signing_Date_Closure_Codex.md`. No candidate merge or
leader/default change was made by this review; Phase 5 remains open.


**Goalie adoption verified; skater contract decision remains open, 2026-09-23:**
Reviewed candidate `1b7d9a7` (goalie adoption `68b0e13`). Full suite 41/41;
all five skater score rows and both dollar tables reproduce. The fresh default
goalie control/scoring run reproduces 21 rights and 133 completed contracts,
production simulated RMSE $7.111M and bias +$0.082M. No goalie adoption blocker.
One skater finding: the contract attachment caller reads July contract status,
not signing-date status. Chara contract 7041's status-only participation changes
0.336686 to 0.589150 when only that date is corrected. The July season comparison
stands; rerun signing-date dollar scores before closing the contract-input decision.
Keep the existing leader meanwhile. No candidate merge or default change here.
See `40_DOCS/model_evidence/reviews/Goalie_Adoption_Skater_Contract_Review_Codex.md`.


<!-- Extracted from PROJECT_STATE.md on 2026-09-09 (v3.2 restructure). Pure move, no content change. -->
<!-- The full list of yet-to-do work, phase-sequenced. Changes almost every session.
     Detailed sequences for individual pillars live in 01_Draft_Model_Sequence.md,
     02_Prospect_Model_Sequence.md, 03_Player_Market_Model_Sequence.md. -->

---

## Work queue

**Goalie participation comparison review closed, 2026-09-23:** verified `b02a851`.
41/41 checks pass. All five specifications match the previous independent audit
on 3,683 cells each; period-only dollar results reproduce. Earlier attribution
finding closed. Review also priced the previously untested no-input alternative
on common currency: production RMSE 6.931M versus current 6.882M, bias -.006M
versus +.566M, squared-error win 32%; rate RMSE 7.035M, bias -.632M, win 10%.
Recommendation only: no contract inputs as the simpler provisional participation
baseline, explicitly accepting the measured dollar trade-off rather than claiming
an accuracy win. Production ability arm stays provisional main. No adoption or
candidate merge; choosing and rerunning a new default remains a model decision.
No clearly detected aggregate 2018 step is not proof of no step. Prior closures
stand; Phase 5 remains open. See
`40_DOCS/model_evidence/reviews/Goalie_Participation_Split_Closure_Codex.md`.

**Goalie control-year evaluation review closed, 2026-09-22:** verified `6c9ab2c`
in isolation. Both findings from `088546f` are repaired: common-dollar scoring
and calibration accounting for point masses. Suite 40/40, no skips; restored
own-line targets, inconsistent contract features and both unrandomized PITs are
rejected. Common-line scores reproduce the independent audit. Contract calibration
and the top-fifth participation gap (+0.096, interval +0.057 to +0.141) reproduce.
Proceed to the most-confident participation predictions, retaining production as
provisional default and rate as sensitivity. Passing pooled PIT summaries is not
proof the distributions are calibrated; the subgroup failure remains. Its cause
and contribution to contract-floor errors are not identified. See
`40_DOCS/model_evidence/reviews/Goalie_Control_Years_Repair_Closure_Codex.md`. No implementation
edit, merge or adoption. Prior closures stand; Phase 5 remains open.

**Goalie rate review closed, 2026-09-22:** verified `f90e6fe` in isolation.
37/37 passes. Consumer/scored equality is exact across 4,759 check-37 cells and
5,032 independently requested forecast cells, including horizons 6-7. Both old
fallback and consumer-only clamp mutants fail. Three forecast datasets retain all
scored values within 1e-12. Eight contract forecasts change by at most .00760086
WAR/season; price level-only MAE .008503, paired win 67%, extra slope win 28%, UFA
ratio .81 reproduce. Close preceding fallback finding; proceed to goalie control
years with production benchmark and rate sensitivity. Pricing/D7 provisional.
Qualification: a games-weighted rate times compatible expected share can recover
expected season production without zero covariance; define conditioning, schedule
length and joint-path targets rather than assert independence universally. See
`40_DOCS/model_evidence/reviews/Goalie_Rate_Repair_Closure_Codex.md`. Prior closures/open skater
comparison stand. No model edits, candidate merge or adoption.

**Goalie participation review closed, 2026-09-22:** verified `8d1efc6` in isolation.
35/35 passes; Brier .2056 and WAR MAE 1.432 reproduce. Signing dates flow through
per-row prediction; reordered duplicate-player batches and future-contract tests
pass. Three deliberate defects caught. All 32 goalie optimizer inputs full rank;
three goalie and fifteen contract-using skater fits drop redundant columns, none
without contracts. Corrected price level-only MAE .007017; extra slope wins 22%.
Bias claim corrected. Close preceding findings; proceed to goalie rate experiment.
Skater contract-data decision stays open: corrected Brier .1326 vs .1340 without,
WAR gaps +.03% to +.27%, only h2 interval excludes zero. Keep current leader until
its exact configuration is compared with/without contracts and valued downstream.
Dropping unknown status imposes an extrapolation assumption on absent training
categories; it does not identify their separate effects. Pricing and D7 provisional.
See `40_DOCS/model_evidence/reviews/Goalie_Participation_Repair_Closure_Codex.md`. Earlier closures
stand. No model edits, candidate merge or adoption.

**Goalie price-line review closed, 2026-09-22:** verified `af61f6c` in isolation.
Full suite 33/33; all 68 executed fits converge. Same 174 goalie contracts:
no terms MAE .010318, level-only .007457, level-and-slope .007489. Additional
slope wins only 10% of career resamples; equality of slopes and D7 remain unsettled.
Whole-path annual price responses reproduce ($2.022M/$2.167M UFA,
$1.928M/$2.073M RFA), checked against direct equation changes and nonzero
synthetic coefficients. Three check-33 mutations caught. Counts 263 eligible,
205 forecast-attached, 174 priced; expanding quarterly fits verified. Bias
illustration correctly qualified. All preceding price-line findings closed;
proceed to participation with provisional price specification. Distinguish any-NHL
participation from workload conditional on playing, and reassess pricing when the
forecast changes. See `40_DOCS/model_evidence/reviews/Goalie_Price_Repair_Closure_Codex.md`.
Earlier closures stand. No model edits, candidate merge, adoption or back-test.

**Goalie forecast review closed, 2026-09-17:** verified `e42f57c` in isolation.
Full suite 32/32; seven candidates, 3,683 cells each. Imported projector agrees
with the independent source-class calculation within 1.78e-15 WAR; replacing future
WAR changes none of 629 goalie/page forecasts. Correct page pairing and responsive
age term verified; all four reintroduced defects are caught. The preceding three
findings are closed. Proceed to the goalie price-line prototype using production's
projector provisionally. Its MAE is 1.48784 versus fitted weight 1.49123; the paired
interval spans zero. Observed +.10062 WAR bias is a diagnostic, not an established
price adjustment: goalie-cluster mean-error interval [-.12155,+.31314], and shared
participation averages .64098 predicted versus .55254 observed. Assess any correction
with participation and development scoring. Seasonal lookup dating does not date the
locked production calibration constants for historical valuation. See
`40_DOCS/model_evidence/reviews/Goalie_Repair_Closure_Codex.md`. RFA/simulator/reconciliation closures
stand; goalie participation, control gate, dollars, and back-test remain open. No
production/model edits, candidate merge, adoption, or confirmatory-page access.

**Reconciliation review closed, 2026-09-16:** verified `76730b6` in isolation.
Actual runner prices 1,141 contracts; all hazard effects agree exactly with the
independent per-season audit. Fresh engine summary now supplies total/terminal NPV.
Both negative tests fail: +$1M saved totals rejected on all 1,141; detail-only season
value corruption rejected naming contract 3702. Revised asset/date flags reproduce
912/217/695; strict eight-year cell has five and is explicitly flagged too small.
Both preceding findings are closed. Proceed with remaining valuation development.
This diagnostic still compares different information dates and does not validate
outcomes or complete Phase 5. Input exceptions and remote goalie hash remain disclosed.
See `40_DOCS/model_evidence/reviews/Reconciliation_Review_Closure_Codex.md`. No candidate merge,
model edits or source changes; unrelated files preserved.

**Reconciliation repair verification, 2026-09-16:** reviewed `1a6ba0d` in isolation.
Corrected hazard effects reproduce within $3.85e-09 per contract; wrong-ID, season,
terminal and cost flags reproduce. All three prior integration mutations now fail.
Two narrow items remain: the new reconciliation combines fresh engine detail with
saved-spine total/terminal values; a +$1M saved-total mutation is accepted and produces
1,043 negative hazard effects. Use the same call's summary and assert invariants.
Also, 912 means passes the structural/cost screen, not every test: 217 fail the date
flag; 695 pass both, still without proving same information dates. Rename the screen
and retain the date limitation explicitly. Six-year screening loses two contracts;
other four-to-eight-year cells survive the structural screen, not a same-date test.
See `40_DOCS/model_evidence/reviews/Reconciliation_Repair_Verification_Codex.md`. Prior simulation
closure remains valid. Further development can proceed; no model redesign requested.
No candidate merge, implementation edit, or production/source changes.

**Valuation integration review, 2026-09-16:** reviewed `bc724e5` including `1752a0e`.
Production chain reproduces in isolated output: regression guards, 6,892 skater rows,
$0.000284 goalie parity, 2,981 contracts and the recorded NPV distribution. Local
regenerated goalie v2 matches the locked MD5 exactly. Integration writes 1,217 x 31,
with 1,141 production matches. Reconciliation is not closed. The claimed survival
effect also removes discounting; holding discounting fixed gives +$1.69M at six years
and +$2.29M at eight, not +$0.76M/-$0.58M. Ten joined production rows actually value
another contract, 185 include terminal control value absent from the rebuild, dates
differ, and cost-input discrepancies need explicit reconciliation. Consumer guards
accept a mismatched simulation baseline, duplicate production IDs and reserved cohorts.
See `40_DOCS/model_evidence/reviews/Valuation_Integration_Review_Codex.md`. Correct decomposition,
reconcile identities/dates/costs/terminal scope and enforce artifact invariants before
closing this acceptance item. Prior simulation repairs remain closed. No model patch,
candidate merge or source changes; only isolated generated outputs and review records.

**Simulation repair review closed, 2026-09-16:** verified `db0c6b2` in isolation.
Full suite passes 25/25. All 605 one-year contracts now have exact path/SD equality;
shared participation uniforms reach all three arms. Check 25 passes normally and
fails both with page_dependence disabled and with latest-page selection restored.
Both preceding findings are closed; proceed with valuation integration. Full run:
1,217 contracts, 223 sign changes, $182,944 mean uplift; eight-year average within-
contract SD $11.012715M with returns versus $11.074470M absorbing. Shared draws reduce
comparison noise but do not eliminate multi-year Monte Carlo error. Phase 5 remains
open for RFA/control years, goalies, joint-path scope, dollar scoring and reconciliation.
See `40_DOCS/model_evidence/reviews/Simulation_Review_Closure_Codex.md`. No model patch or merge;
unrelated files preserved.

**Simulation repair verification, 2026-09-16:** reviewed `8239d29` in isolation.
Reproduced 25/25 checks, 1,217 simulations, 228 contract sign changes and the
$11.02M/$11.09M eight-year return/absorbing spread comparison. Dated calibration
selection, rank-to-Gaussian conversion and return-capable participation are repaired.
The 600,000-path self-test passes and restoring the conversion bug fails analytically.
Two narrow items remain: participation draws are not shared between comparison arms
(the one-year contrast is -0.1057%, not exactly zero), and check 25 bypasses the
runner whose date selection caused the original leakage. Correct those and regenerate
sensitivities; remaining valuation integration can proceed. Clipping affects two
contracts by at most 0.381 percentage points of playing probability, documented as a
small exception. Phase 5 remains an aggregate prototype with RFA/control-year, goalie,
joint-path, dollar-scoring and reconciliation gates open. See
`40_DOCS/model_evidence/reviews/NPV_Simulation_Repair_Verification_Codex.md`.
No candidate implementation changed or merged; unrelated files preserved.

**Phase 5 simulation review, 2026-09-16:** reviewed `95750f5` in isolation.
Standard suite passes 24/24, including all 34 variants on page 2018; independent
300-contract deterministic currency comparison agrees within $7.45e-09. Phase 5 is
not closed: all 1,217 historical simulations use the 2025 residual shape/persistence
fit (outcomes through 2024), rank correlations are used as Gaussian correlations
and the larger-sample self-test fails, and absorbing exits omit the plan's returns.
Zero rising marginal probabilities does not establish zero returns. See
`40_DOCS/model_evidence/reviews/NPV_Simulation_Review_Codex.md`. Correct dated calibration and
copula mapping, resolve the return-capable path scope, then continue integration.
RFA/control-year, goalie, joint-path design and dollar reconciliation remain open.
The preceding valuation review stays closed; no model changes or merge in this review.

**Valuation review closed, 2026-09-16:** verified `e14e873` by rerunning the corrected
comparison and independently checking its CSV. All 1,217 contract IDs, costs and fixed
groups match across columns; all five group means reproduce the prior audit and retain
their signs and ordering. Corrected retention and framing figures reproduce. The preceding
valuation-comparison findings are resolved on tested paths. See
`40_DOCS/model_evidence/reviews/Valuation_Review_Closure_Codex.md`. Ready to continue development:
repair the known component-variant failure before using it, then continue simulation,
valuation integration/reconciliation and the predefined back-test. Subgroup limitations,
small samples and final-validation work remain; this is not a completed-model sign-off.
Candidate implementation remains unmerged on main.

**Valuation sensitivity review, 2026-09-15:** reproduced `5e019ad` and 22/22 checks;
also reproduced the component variant's missing-`fitted_horizons_` error. The reported
top-tier reversal changes membership (18-68 contracts). On the candidate's same 18,
all five means are negative. Reported participation removal also changes aging; a
same-aging comparison retains fixed-group signs but does not establish calibration is
irrelevant. Development attrition is 423 unmatched subjects, 241 insufficient earlier
pricing contracts and 15 pre-forecast-term cases, leaving 1,217 of 1,896 priced.
Extending horizons does not recover these losses. The production forecast is repriced
with rebuild currency, not a full production-NPV comparison. See
`40_DOCS/model_evidence/reviews/Valuation_Sensitivity_Review_Codex.md`. Continue planned evaluation
with fixed groups and these limits; no model change or new thesis claim adopted.

**Coverage diagnostic fact check, 2026-09-15:** reproduced `c4c41f4` in isolation.
The participation discrepancies reproduce, but the report's oracle ceilings and causal
attributions do not follow. Alternative one-parameter adjustments exceed its claimed
ceilings. A common-unit accounting assigns young h3 error mainly to games in one stated
replacement order, not almost exclusively participation. The new diagnostic substitutes
the final year's residual shape, changing star h5 baseline from 60.8% to 60.2%.
Prior uncertainty fixes remain closed. See
`40_DOCS/model_evidence/reviews/Coverage_Decomposition_Review_Codex.md`. Record subgroup miscalibration
as a limitation with unresolved causes; selection bias is plausible, not established.
Recommendation is to continue remaining build and assess valuation robustness, without
adopting the new queue priorities as proven diagnoses. No model changed or merged.

**Uncertainty repair verification, 2026-09-15:** tested `9c27042` in isolation and
closed all three findings from the preceding uncertainty review. All 22 repair checks pass
with no skips, including production comparisons. Frozen-model sensitivity reproduces
+0.116 at h0 and +0.073 at h5; reports now use each evaluation year's calibrator.
Distribution and point expectations agree within 2.60e-16 WAR across 40,510 rows.
Disabling centring makes the new guard fail, detecting a 0.2228-win mismatch.
Revised 80% coverage is 82.2-84.3% overall, but only 60.8% for stars and 66.3% for young
players at h5; 28/151 played star seasons exceed their fitted 95th percentile.
These remain model limitations, not unresolved instances of the three repaired bugs.
See `40_DOCS/model_evidence/reviews/Uncertainty_Repair_Verification_Codex.md`. No new blocking defect found
in these repairs; candidate remains unmerged and remaining plan work is incomplete.
The preceding review paragraph records the superseded candidate's findings.

**Uncertainty implementation review, 2026-09-15:** reviewed `73b77ee` on
`claude/amazing-johnson-cllbgl` in isolation. All 21 repair checks pass, including local
production comparisons. Export guards and published interval coverage reproduce: overall 80%
ranges cover 82-84%, but h5 star/young coverage is 59.6%/66.3%. The reported rising recent-season
sensitivity is a diagnostic error: it refits on altered data. Holding parameters fixed changes
the +0.5 rate shock response from +0.116 at h0 to +0.073 at h5, declining with distance.
Residual-shape and optimism diagnostics also use the last page's calibrator across all pages.
The predictive distribution has a positive mean offset from the reported point expectation
(mean 0.0374 WAR, maximum 0.2265); reconcile before simulation. See
`40_DOCS/model_evidence/reviews/Uncertainty_Implementation_Review_Codex.md`. Coverage and future-data checks
are reproduced evidence; attribution to bias versus spread remains unresolved. Implementation
is unmerged, and simulation/A3/control/goalie/dollar-validation work remains incomplete.

**2026-09-15c — predictive uncertainty and the leakage battery, built.** The forecast states a
range (`predictive_interval.py`), the harness's coverage column is no longer empty, and the
look-ahead spot check is now a five-part battery (`run_leakage_tests.py`). All four leakage tests
pass at exactly zero change. Report: `40_DOCS/model_evidence/Predictive_Uncertainty_and_Leakage.md`.
**Run on the full table once Thomas supplied the vendor exports:** 98.3% age coverage, review
suite 19 passed / 2 skipped / 0 failed (the two skips need the PuckPedia **.xlsx**, which the
production loader opens with `read_excel`; the CSV will not substitute). The aggregate
calibration is good — 80% band holds 82-84%, 90% band holds 91% — and the subgroups are where
the work is. Next, in order:
1. **The star residual, promoted: it now blocks two things rather than one.** It was already the
   forecast's largest known defect (top decile predicted 2.360 against 2.698 actual, hinge
   variant recovered a fifth). It is also visible in why the 80% band delivers 61% for the 3+ tier
   five seasons out: the middle of the star misses sits at +0.51 where the band's own middle is
   −0.11, and 18.5% of played star seasons finish above their own page's 95th percentile where 5%
   is intended. **How much of the coverage gap is the centre and how much is the tail is not
   established** — the diagnostic conditions on playing while coverage includes non-participation.
   Widening the band would hide the bias, so it was not widened. **Fixing the centre is the
   prerequisite for reading the tails**, and it comes before any further interval work.
2. **The joint simulation** on the fitted spread, with the zero-uncertainty identity it already
   satisfies one layer down.
3. **Separate bands for the rate and the games share, drawn jointly**, so an exit implies zero
   games on the path rather than a product of averages.
4. **Only then** re-measure whether the shape of a miss needs a tier or age term of its own. The
   star and young-player right tails reach +3.64 and +3.55 against a pooled +2.56, which is real,
   but fitting a fatter tail around a biased centre is fitting the wrong thing. Settling the split
   also needs the participation half assessed on the same footing, and a controlled comparison of
   moving the centre against widening the band.
5. Then the rest of the named milestone: trade-date updates, control-year and goalie treatment,
   contract-by-contract dollar reconciliation, and the holdout policy.

**2026-09-23f -- skater contract test corrected (awaiting review and Thomas's decision).** Contract
valuations now read contract state at the signing (check 42).
- **The leader under-predicts a signed player's first season by 12 points:** 0.782 predicted
  against 0.900 played.
- **Visible contract status at the signing** halves that gap, and it beats the leader on contract
  dollars in 1,999 of 2,000 resamples ($16k of RMSE, $48k of bias; MAE slightly worse).
- [RESOLVED 2026-09-23g] **DECISION: adopt visible contract status only for the skater leader's
  participation?** Adopted provisionally on the closure review's recommendation; downstream rerun.
- [CLOSED 2026-09-23g] ~~Flagged: the goalie baseline in the same light.~~ The goalie comparison was
  already part of the recorded trade-off; the goalie decision stays closed.

**2026-09-23g -- open after adoption:**
- [RESOLVED 2026-09-23h: carried as a scored sensitivity; worse on both primary scores; baseline
  unchanged] **DECISION (Thomas): the status cliff on long terms.** Contract status enters participation only at
  horizons with training support (from the 2019 page, up to four to six seasons out); beyond, the
  forecast drops to the no-contract fit (0.93 -> 0.45 in one eight-year deal's last season; 15 of
  1,217 simulated terms cannot reproduce their marginals). Options: keep as is, or carry the last
  supported horizon's status effect forward with the model's decay (an assumption; score it as a
  sensitivity first).
- [DONE 2026-09-23h] **Rerun on the new leader:** the older diagnostics that pin their own copy of the old leader
  (`run_leakage_tests.py`, `run_stress_tests.py`, `run_uncertainty.py`,
  `run_coverage_decomposition.py`). The look-ahead tests matter most: the new leader reads the
  vendor export.
- [DROPPED 2026-10-04, Thomas: the retired rebuild] **Training date vs valuation date:** trained at 1 July, applied at the signing; first seasons of
  attached contracts still 5.5 points low.
- [DROPPED 2026-10-04, Thomas: the retired rebuild] **A matched comparison of the simulated distributions** (adopted against previous leader, one
  currency): the adoption evidence is still the fixed-line point score (from the 2026-09-23h review).
- **The clipped rises** (18 of 1,473 development terms; exact cost 0.000744 WAR a season on average
  among those 18 affected terms, not across all 1,473):
  a rise in participation within a term faster than the return rate. Small; recorded, not repaired.

**2026-09-23e -- skater contract-data test done (awaiting review and Thomas's decision).** Report
`40_DOCS/model_evidence/Skater_Contract_Test.md`.
- **The design:** the leader against four versions that differ only in participation's contract
  inputs.
- **Contract status only** helps on every declared score, consistently but trivially: season WAR
  RMSE 0.8155 -> 0.8151 (100%), dollar RMSE $3.533M -> $3.528M (91%).
- **The period indicator** does nothing for skaters.
- [WITHDRAWN 2026-09-23f] **Recommended:** keep the leader without contract inputs, and record contract status only as the
  best-supported alternative. This closes the open decision of 2026-09-22 if Thomas agrees.

**Next toward closing the repair:**
1. the star forecast residual [LOCATED 2026-09-24: the aging walk's level terms; three single changes
   scored, none adopted; a second level slope (v1.1) and a multi-season level (v1.2) did not help;
   hindsight diagnostic (2026-09-24e): the excess is in the curve's step for stars, out of sample,
   not the recursion or mainly the imputation; sustained level (v1.3) and recency weighting (v1.4)
   did not help. CLOSED 2026-09-24g as a stated, quantified limitation; reopen only on new evidence.
   The star definition was tested 2026-09-24h (`Star_Definition.md`); DECIDED (Thomas): three wins
   kept as a tested, reasonable measuring stick. Open, not scheduled: a market (cap-share) definition
   of a star for claims about star contracts];
2. Phase 5 acceptance (dollar scoring on development pages; contract-by-contract reconciliation
   against production) [RUN 2026-09-24j/k; repairs applied; CLOSED by review 2026-09-24];
3. [SET ASIDE 2026-09-24k by Thomas: Phase 6 is not part of the player-model rebuild; picks and
   prospects are separate, unfinished models] -> instead: the scorecard decision between the current
   model and the candidates (`Model_Scorecard.md`). CLOSED 2026-09-24l: the candidate closes at
   Phase 5 with recorded limitations; the scorecard is corrected; the choice of model is DEFERRED
   until the separate draft-pick and prospect models are taken up again. No further forecast
   experiments on the player model.

**2026-09-23d -- GOALIE BRANCH CLOSED AND FROZEN.** Baseline adopted on Thomas's confirmation: production's
ability forecast, participation with no contract inputs, trailing share, and the pooled price line
with a goaltender level. Record: `40_DOCS/model_evidence/Goalie_Branch_Baseline.md`, which lists the
figures on the baseline, the sensitivities kept, and the deferred items. None of those holds the
repair open.

**Next, toward closing the repair (see the 2026-09-23 estimate):**
1. **Skater:** the matched test of whether the leader should use contract data, separating the period
   indicator from contract status, on the same export caveat.
2. **Skater:** the star forecast residual (top decile under-predicted).
3. **Phase 5 acceptance:** dollar scoring on development pages; contract-by-contract reconciliation
   against production.
4. [SET ASIDE 2026-09-24k] **Phase 6:** draft yield curve and prospect layer on the new currency;
   confirmatory pages once; power analysis; lock. Not part of the player-model rebuild (Thomas).

**2026-09-23b -- goalie participation replacement: the inputs separated (awaiting review).**
- **Removing the export-membership signal is supported** by every replacement, on participation and
  season WAR (99-100%), and each removes the confident-fifth over-prediction.
- **The observable definition's gain is its before/after-2018 period indicator**, not contract
  information. Period only is best on Brier (0.1927); contract status alone does not separate from
  none.
- **Contract dollars (one fixed line):** no replacement lowers squared dollar error. Period only is
  worst there (production 33%, rate 10%) and best on bias (production -0.06).

**Review closed 2026-09-23 (`c2c57ef`).** Recommended provisional baseline: **no contract inputs**
(dollar arm from the review: RMSE $6.931M against $6.882M current, bias -$0.006M, 32% on squared
error). Not the dollar-accuracy winner; the trade-off stays explicit. **Awaiting Thomas's confirmation**,
then: rerun the goalie price line, rate arms and control years on it, and freeze the goalie branch as a
sensitivity.

**DECISION (Thomas): which replacement, if any, for goalie participation.**
- **None** (no contract inputs): simplest; removes the over-prediction.
- **Period only:** best participation score, but tied to the vendor's coverage year and worst in
  dollars.
- **Observable:** in between.

A time adjustment not tied to the coverage year (recency weighting of the training rows) is the
untested alternative to a 2018 step. Nothing adopted.

**2026-09-23 -- goalie participation over-confidence diagnosed (awaiting review).** Report
`40_DOCS/model_evidence/Goalie_Participation_Top.md`.
- **Cause:** the contract export is a snapshot (every contract ends 2018 or later), so the contract
  columns carried survival in early training rows. The confident fifth's misses are mostly ended
  careers.
- **Candidate:** contract state only where observable (`contract_state="observable"`). It fixes the
  confident fifth (+0.096 -> +0.005), improves participation Brier and season WAR squared error in
  100% of resamples, and beats dropping contract data.
- **In contract dollars, on one fixed line:** production's bias falls by two thirds, but squared
  dollar error ties (51%). For the rate forecast, squared error is slightly worse and its bias more
  negative.
- **DECISION (Thomas):** adopt the observable definition for goalie participation? It would move
  every recorded goalie result (price line, rate arms, control years), so they would be rerun on it.
  Recommended: adopt it for participation, where it clearly wins, and rerun the goalie chain.
  [WITHDRAWN 2026-09-23b: its gain is the period indicator's, and no replacement improves contract-dollar
  squared error; see the 2026-09-23b entry above.]
- **Skaters:** the same export feeds the skater contract features. The matched skater contract-data
  test must use the observable definition.

**2026-09-22i -- goalie control-year review corrected (awaiting verification).**
- **One currency:** both forecasts and the realised path are priced on production's line (declared;
  the rate line is the sensitivity). The forecasts are not separable on squared dollar error (rate
  44-46%). The rate forecast is better on absolute error (100%) and bias. Production stays the
  provisional default, without a dollar advantage.
- **Calibration by randomized PIT:** "band too wide" is withdrawn. The contract spread is not shown
  to be wrong, and the conditional season band is calibrated [CORRECTED 2026-09-23: pooled diagnostics
  did not detect miscalibration in the statistics tested]. Production's contract distribution
  sits too high (mean PIT 0.44), and floor outcomes are under-predicted by 10-14 points.
- **The component:** participation is over-confident in its top fifth (0.95 predicted against 0.86
  observed).
- **Next goalie item (replaces "recalibrate the band"):** diagnose the participation model's top
  end, then re-test the contract location and the floor frequency. Do not narrow the band.

**2026-09-22h -- goalie control years and contract dollars (awaiting review).**
`run_goalie_control_years.py`; report `40_DOCS/model_evidence/Goalie_Control_Years.md`.
- **Control years:** deciding as you go is worth $1.07M per owning contract on production's
  forecast and $1.16M on the rate's (21 contracts; rank correlation 0.91). Production's rule values
  the right at $0.13M, and seeing the path adds $0.04M.
- **Selection:** of 74 development contracts that own control years, only 21 reach the simulation.
  Goaltenders without an NHL record drop out.
- **Against realised dollars** (133 ended terms): production's point valuation has the lowest
  squared error (RMSE 6.859), but the forecasts are not separable at this sample size (64%). The
  rate forecast's simulated value is the best calibrated (bias −0.07).
- **Two shared defects fixed:** goalie replay dating (check 38) and the persistence fit (check 39).
  Skaters are unchanged.
- **Next goalie item: recalibrate the goalie band.** The contract-level 80% band covers 92–93%; at
  season level the band covers 66% of played seasons and 100% of unplayed ones. No simulated goalie
  dollar premium is cited until then. [WITHDRAWN 22i: naive coverage with a floor lump; see the entry above.]

**2026-09-22f — the goalie rate forecast: a better rate, not a better season.** Built
`run_goalie_rate.py` (report `40_DOCS/model_evidence/Goalie_Rate_Forecast.md`). A per-82 rate, pooled by
games over three seasons and shrunk toward a norm, beats production's implied rate as a per-game
forecast (100%). Production's shrunk **season total is still the more accurate season forecast**
(MAE 1.432 against 1.439 or more; RMSE 2.073 against 2.098 or more, rate arms losing in 98-99%) and
ranks goaltenders better at every horizon. The **decomposition (rate x share x participation) is
better calibrated**: bias +0.030 against +0.096, and flatter by role. With a real rate the share model
helps squared error (lower in 66-70%) and still hurts absolute error. The role term in the norm
earns nothing. The price line with the decomposed forecast: level-only error 0.008503 against
0.008635 on 137 common contracts (68%); the slope still fails (28%); the UFA ratio moves again
(0.73 -> 0.81 on the subset). Suite 36/36. Nothing adopted.

**DECIDED 2026-09-22 -- which goalie forecast, and on what score.**
- **Default:** production's season total, which is more accurate on both scores and ranks better.
- **Sensitivity:** rate x share x participation, carried into the control-year work.
- **Scoring hierarchy, declared before the next comparison:**
  1. squared error is primary for forecasts of expected values;
  2. mean absolute error is reported alongside;
  3. so is bias by horizon and by role or tier.
- **WAR accuracy is not dollar accuracy.** The floor and control options are nonlinear, so the
  eventual choice is tested on expected dollars and simulated outcome distributions.

**2026-09-22g -- repair.** The price runner and the scored arm now share one conditional forecast
(`ConditionalSeason`). Check 37 asserts they agree on every page and horizon. 8 contracts moved by at
most 0.0076 WAR per season, and no conclusion changed. Suite 37/37.

**Next (unchanged sequence):** the goalie control-year gate. It needs a goalie forecast per
contract-season, so it runs on production's total (the default) and on the decomposition (the
sensitivity), scored by the hierarchy above. It reports expected dollars, not only WAR. Any joint
rate-and-workload path defines its target first. [CORRECTED 2026-09-22h: for the games-weighted rate,
rate times mean share IS the expected season, with no zero-correlation requirement. The covariance
term belongs to the unweighted mean. The requirement that stands: a path through a floor or an option
needs the joint distribution of rate and workload, not their means.]

**2026-09-22d — repairs for the goalie participation review (closed by review, `e8bedb4`).** All four
requested items are done; the review stays open until it is independently re-checked.

1. **The numerical discrepancy is reconciled.** Singular participation designs (the two contract
   columns exact mirror images whenever every known player is under contract) were being resolved by
   the optimiser in a platform-dependent way. `participation_model.py` v1.5 drops redundant columns in
   a fixed order. Corrected goalie figures: Brier **0.2056** (flat 0.2470), season WAR error **1.432**
   (stand-ins 1.488), pooled bias +0.096. The reviewer's machine is inferred, not observed, to have
   taken the other branch.
2. **Signing-date contract state** in the goalie price runner (v2.2): 95 of 205 contracts move;
   Gillies 44.4% -> 92.7% and 41.2% -> 99.5%. **Known gap:** first season predicted 0.822 against
   0.761 played (second season 0.797 against 0.794). Refitted: level only 0.007017 (beats none 100%),
   slope 22%, whole-path UFA ratio **0.79**. Specification provisional; D7 not settled.
3. **Checks 34 (rewritten) and 35 (new)**, each mutation-tested. Suite 35/35.
4. **Bias claim corrected** in the 22b entries below.

**[RESOLVED 2026-09-23g: visible contract status adopted provisionally] DECISION -- should the skater leader fit participation with contract data?** [MEASURED 2026-09-23e: see `Skater_Contract_Test.md`; recommendation to keep the leader
without contract inputs, pending Thomas.] The same
rank defect sat in fifteen skater fits of the contract-using variants and is where Phase 2's "contract
data hurts" came from. Re-measured (`run_contract_ablation.py`): before the fix +0.45% to +0.98% worse
WAR error at one to five seasons out; after it +0.03% to +0.27%, with only two seasons out clear of
zero, and participation Brier better with contracts (0.1326 against 0.1340). The finding is withdrawn
in conclusion. The leader fits without contracts, partly on that finding; with contracts is now a near
tie on WAR and better on participation. Not changed here -- a leader change is a deliberate decision,
and it would move every downstream skater number. **Review recommendation (2026-09-22, closure of `8d1efc6`):** keep the
current leader, and test an otherwise identical leader with contract data, including downstream
dollar values, before any switch. The ablation used a different ability configuration from the
leader, so it corrects the historical evidence without choosing between versions of today's leader.

**Next after verification:** the goalie rate forecast (per-82 shrunk toward a rate norm) so rate x
share x participation decomposes, then the price comparison again, then the control-year gate.

**2026-09-22b — the goalie participation model, and a birthdate that encodes the future.** The
next item. Whether a goaltender plays at all and how much he plays if he does are built and scored
as separate problems, with ability held at production's projector throughout.

**The main finding came from the first version failing.** Reused unchanged, the skater
participation model drops rows with no age. A goaltender's birthdate comes mostly from the contract
export, so having one means he was still playing in the contract era: on the 2019 page, goalie
anchors WITH a birthdate play at **0.908 / 0.902 / 0.894** zero, three and five seasons out, those
WITHOUT at **0.557 / 0.257 / 0.119**. The fit learned only from survivors, predicted about 0.87 at
every horizon against 0.72 falling to 0.37, and lost badly to the flat rate. The first share model
also carried a has-a-birthdate flag -- the future as a column. **Age is now excluded from both goalie
models** (`ParticipationModel(exclude=...)`), experience from the panel stands in, and check 34
asserts the fit keeps every anchor: its base rate equals the anchors' own played rate, which opens a
0.53 gap if age goes back in. Skaters have 98% coverage and are barely affected.

**Whether he plays:** predicted **0.580** against 0.553 observed (flat rate 0.641), Brier **0.2075**
against 0.2470, lower in 100% of goaltender-resamples; almost all the gain is in the first three
horizons. **How much, if he plays:** the share model beats the flat carry on the 2,035 played seasons
(0.1686 against 0.1801, 100%). **The season:** participation model with trailing share improves WAR
error from 1.488 to **1.437** (100%). **The share model makes season WAR worse** (1.581, 0%), and
the reason is structural: production's projector gives a SEASON TOTAL shrunk toward a starter-level
2.19, so dividing by a backup's small trailing share inflates his implied rate, and a correctly
higher share forecast (0.22 -> 0.34 for backups) multiplies the inflation -- backup bias +0.13 ->
+0.54. **Production's number cannot be split into rate x share; using the share model needs a goalie
RATE forecast**, which is next.

**The pooled bias did not move** (+0.100 -> +0.104). [CORRECTED after review: the entry said this
showed the bias sits outside participation, which does not follow -- average participation can
improve while errors for high- and low-production goaltenders offset differently in WAR. Supported:
the participation model improves accuracy but does not eliminate the pooled bias; its causes are
unresolved.]

**Price line refitted on the updated forecast:** every line more accurate; the level still carries
the improvement (100%); the slope is a coin flip (58%); and **the goaltender slope is unstable** --
the average goalie forecast moved -0.003 WAR yet the whole-path UFA ratio went from 1.07 to **0.75**
($2.128M skater, $1.603M goalie). Specification provisional; D7 not settled.

Suite **34 passed, 0 skipped, 0 failed**. Nothing adopted. Report: `40_DOCS/model_evidence/Goalie_Participation.md`.
**Next: a goalie rate forecast**, so rate x share x participation is a real decomposition.

**2026-09-22 — the goalie price line, corrected: a level, not a slope, and a defined response.**
Two conclusions from the 09-18b pass were ahead of the evidence, and the review was right about both.

**(1) The comparison left out the simpler answer.** It set no goaltender terms against a goaltender
level AND slope, and credited the gain to both. On the same 174 contracts:

| line | mean abs error | bias | better than the line above it |
|---|---:|---:|---:|
| no goaltender terms | 0.010318 | +0.006627 | -- |
| **goaltender level only** | **0.007457** | +0.000145 | **100%** of goaltender-resamples |
| goaltender level and slope | 0.007489 | +0.000140 | 10% |

**A different goaltender price level on the same win slope delivers all of the improvement; a
goaltender slope on top has not earned its place.** That is not evidence the slopes are equal -- 174
contracts cannot tell a small difference from none -- and **it does not settle D7**. The goaltender
specification is provisional while the participation model is built.

**(2) "Dollars per win" was a partial slope.** The coefficient on the season average holds first-year
production fixed and omits the restricted interaction. Defined explicitly on the last fit, as the
change in fitted annual price before the league-minimum floor (not a contract value):

| the change | skater $M | goalie $M | ratio |
|---|---:|---:|---:|
| partial slope, first year held (UFA) | 0.820 | 0.965 | 1.18 |
| **one more win every season, UFA** | **2.022** | **2.167** | **1.07** |
| one more win every season, RFA | 1.928 | 2.073 | 1.08 |

The goaltender gap is one coefficient ($0.145M) in every row, so the ratio depends on which change is
priced.

**Smaller:** the sample is **263 eligible -> 205 with a forecast -> 174 priced**, not 266; every line
uses the same expanding quarterly scheme, including the goalie-only one; and the +0.167 WAR
participation figure is an **illustration** of that term's scale, not a decomposition of the bias --
corrected in the forecast runner and its report.

Suite **33 passed, 0 skipped, 0 failed**; check 33 now also tests that the whole-path response moves
every term the forecast enters and that the level-only specification is its own line, verified by
substituting the partial slope. Nothing adopted. Report rewritten: `40_DOCS/model_evidence/Goalie_Price_Line.md`.
**Next: the goalie participation model**, with the price specification provisional.

**2026-09-18b — the first goalie price-line pass. ITS TWO-TERM AND 1.18 CLAIMS ARE WITHDRAWN;
see the 2026-09-22 entry above.** The goalie branch's second step, and the question that decides whether
goaltenders can sit on the project's single scale at all.

One censored line over skaters and goaltenders together, with a goaltender indicator and an
interaction, refitted at each signing quarter on contracts signed before it. **The interaction IS
the difference in dollars per forecast win.** The forecast feeding it is production's own projector,
the bake-off's winner; its +0.101 mean error is NOT corrected and no price is moved to cancel it.

| fitted on contracts signed before | n | $ per skater win | $ per goalie win | ratio |
|---|---:|---:|---:|---:|
| 2018-07 | 365 | 0.212 | 0.264 | 1.25 |
| 2019-10 | 947 | 1.316 | 1.321 | 1.00 |
| 2021-01 | 1,270 | 0.899 | 1.047 | 1.16 |
| **2022-01** | **1,657** | **0.820** | **0.965** | **1.18** |

**[CORRECTED 2026-09-22: these are partial slopes with first-year production held fixed, not
dollars per win; the whole-path ratio is 1.07]** A forecast win from a goaltender prices at $0.96M
against $0.82M from a skater on the last fit.
The ratio runs 0.74 to 1.57 across the window, but the spread is almost all in the early fits: under
about 600 contracts the interaction is not pinned down, and from 900 on it settles between 0.87 and
1.22. **A conditional association and not the price of a win** -- nobody randomised who got which
contract, and a goaltender's forecast is built by a different rule from a skater's (flat where the
skater ages, shrunk far harder, 82 seasons a year), so part of any slope difference is that
difference.

**Held-out error on goaltender contracts, in cap share:**

| line | goalie contracts | mean abs error | bias |
|---|---:|---:|---:|
| one line, no goaltender terms | 174 | 0.0103 | +0.0066 |
| **one line with goaltender terms** | **174** | **0.0075** | **+0.0001** |
| a goalie-only line | 5 | -- | never fittable |

**[WITHDRAWN 2026-09-22]** This entry credited the gain to both goaltender terms and called the
result "one market with two terms". The comparison left out a goaltender LEVEL alone, which on the
same 174 contracts delivers all of the improvement; the slope has not earned its place and D7 is not
settled. The sample figure of 266 is also wrong (263 eligible, 205 with a forecast, 174 priced).

`contract_price_model.contract_sample` now takes a position group rather than assuming skaters, so
both samples come off one census with one set of rules for the denominator, the floor and the
signing date. Suite **33 passed, 0 skipped, 0 failed**; the new check recovers a synthetic goalie
slope (0.0049 against 0.0050 given) and refuses a contract signed after the decision, both verified
by breaking them. Nothing adopted. Report: `40_DOCS/model_evidence/Goalie_Price_Line.md`. Next: the goalie
participation model -- a goaltender's share of the schedule is a depth-chart question and both the
forecast and this price line carry a flat survival rate in its place.

**2026-09-18 — the goalie comparison is corrected, and production's own projector wins.** Three
findings from review, all real.

**(1) The benchmark was not production.** The first pass rebuilt production's cascade from a
reading of `contract_npv.py` that stopped halfway through the method, and it was missing three
mechanisms: production's lookup table has **no games filter**, its cascade fills the t-1/t-2/t-3
slots **strictly** and sends a goaltender with no t-1 season to a **stale anchor** computed at an
earlier standpoint, and that stale-anchor population shrinks toward **0.650** rather than the league
average. The reimplementation is up to **2.28 WAR** away from the real thing on a single goaltender.
The candidate now imports the class and calls it, as the qualifying-offer bands already do.

**(2) The bootstrap paired across years.** Joining on goaltender and horizon without the page
matched a 2015 forecast to a 2021 one: 3,683 intended pairs became 19,853 rows, reweighting toward
goaltenders who appear on many pages.

**(3) The ageing candidate never used age.** It took the INTERCEPT of its own regression -- the
average change at the pivot age -- and applied it to everyone; adding twenty years to every subject
moved nothing.

**Corrected, mean absolute error in season WAR over 3,683 forecasts:**

| rule | MAE | bias | beats production |
|---|---:|---:|---:|
| the league average | 1.634 | +0.092 | 0% |
| **production's own projector (imported)** | **1.488** | +0.101 | -- |
| a simplified cascade, keep 0.35 (the old "production") | 1.582 | +0.218 | 0% |
| the same on the page's own average | 1.511 | +0.045 | 1% |
| the same, kept weight fitted (0.43) | 1.491 | **+0.036** | 34% |
| shrunk by the games behind it | 1.585 | +0.164 | 0% |
| with a fitted age slope | 1.552 | +0.034 | 0% |

**Nothing beats production's projector**, and the claimed improvement is withdrawn: the closest
candidate is 0.003 WAR worse and wins a third of resamples, which is a tie. **The bias is a
DIAGNOSTIC, not an established defect** [qualified 2026-09-18 after review]: production's +0.101
mean error has a career-bootstrap interval of **-0.129 to +0.315**, which contains zero, and the
shared participation estimator predicts **64.1%** of these seasons played against **55.3%**
observed -- a gap that, priced at a flat 1.89 WAR per played season, comes to **+0.167 WAR**: an
ILLUSTRATION of the participation term's scale and not a decomposition of the bias [qualified
2026-09-22] -- carried by every candidate. So the pooled error cannot be attributed to any ability forecast, only the
difference between two candidates' biases can, and **nothing downstream should move a dollar price
to cancel it**; it belongs with the participation model. Weighting by workload is the clear negative
result (+0.097, 0%).

**On ageing, the earlier claim is withdrawn and replaced.** Fitted properly there are two
coefficients and only one is about age. **The age slope is negative on every page** (-0.005 to
-0.088 WAR a season per year of age): older goaltenders decline faster, on every window this run
has. What flips sign is the **drift**, the level the whole population moves by, from +0.117 in 2015
to -0.106 in 2021 -- not an age effect. So there is no basis for saying ageing is unidentified here.
Using the slope still does not beat production (+0.065, 0%), which is a statement about this
implementation on 82 seasons a year.

Suite **32 passed, 0 skipped, 0 failed**; two new checks, and all four reintroduced defects caught
(a lookalike in production's place, the two rules coinciding, the pairing dropping the page, and the
age term reverted to the intercept). Report rewritten: `40_DOCS/model_evidence/Goalie_Bakeoff.md`. The
forecast to carry into the price line is **production's own projector**, with its +0.101 mean error
recorded as a diagnostic to re-examine alongside the participation model.

**2026-09-17f — the first goalie pass. ITS COMPARISON WAS AGAINST A LOOKALIKE AND ITS
IMPROVEMENT CLAIM IS WITHDRAWN; see the 2026-09-18 entry above.** The
next declared item. The rebuild had no goaltenders in it at all, so the first question is whether
forecasting one works on this evidence and whether the rule production uses survives being scored
the way every skater candidate has been.

**The panel.** `goalie_season_table.py` (new) builds the goalie season table in the skater table's
schema, so the information set, the harness and the scoring work on it unchanged, reusing the
skater rules rather than restating them. **1,560 goaltender-seasons, 280 goaltenders, 2007-2025 --
82 a season against roughly 700 skater-seasons.** Three real differences: one WAR number and no
component split, so the component forecast that won the skater bake-off has nothing to work on; a
goaltender's games are a ROLE and not availability (median share 0.44, and 0.67 among 40-game
goaltenders), which anything reading `gp_share` later has to say first; and **no goaltender in this
panel has ever played 82 games**, the busiest season being 77.

**The bake-off.** Six candidates on the same grid, sharing one participation estimator so the
comparison is about ability, mean absolute error in season WAR on development pages:

| rule | MAE | bias | beats production |
|---|---:|---:|---:|
| the league average | 1.634 | +0.092 | 3% |
| production's rule (keep 0.35, flat, avg 2.189) | 1.582 | **+0.218** | -- |
| the same, on the page's own average | 1.511 | +0.045 | **100%** |
| the same, with the kept weight fitted (0.43) | **1.491** | +0.036 | **100%** |
| shrunk by the games behind it | 1.585 | +0.164 | 78% |
| the same, with a fitted age change | 1.624 | +0.232 | 0% |

**[WITHDRAWN 2026-09-18]** The rule labelled "production's" in this table is a reimplementation
missing three of production's mechanisms, and it is 0.094 WAR worse than the real projector. The
improvement claimed here is against the lookalike, not against production. See the 2026-09-18
entry for the corrected comparison.

**[WITHDRAWN 2026-09-18]** The age candidate never used age -- it applied one common drift to
everyone -- so the sign flip reported here is in the drift and says nothing about ageing. Fitted
properly the age slope is negative on every page.

Suite **30 passed, 0 skipped, 0 failed**; the two new checks each verified by breaking the rule they
guard. Nothing adopted. Report: `40_DOCS/model_evidence/Goalie_Bakeoff.md`. Next in the branch: a goalie
price line and a participation model, in that order, before the control-year gate the plan asks for.

**2026-09-17d — the control-year pass is repaired; the information premium is $0.066M, not
$0.27M.** Four findings from an independent review, all real, all now fixed.

**(1) A future decision was removing the right.** The export's expiry status records what the club
eventually did: "UFA no QO" is a club that declined to qualify the player, YEARS after the signing
being valued, and it is the very decision the stopping rule exists to make. 101 contracts were
dropped on that label and 45 more on a plain "UFA" label despite listing a later eligibility year.
Ownership is now **eligibility alone**; `control_span` cannot see the label and the suite asserts
it. The sample goes from 252 contracts to **398**. Eligibility itself is audited: the export's year
matches the age-27 rule exactly on 89.3%, is earlier on 130 (the accrued-seasons route, which for a
player short of seven runs partly through seasons not yet played), and is never later. The whole
sample is priced again on the age rule alone, which needs only a birthdate: **+$0.026M a contract**,
so that exposure is bounded at under 4%.

**(2) The club was seeing shocks from seasons the player missed.** Those misses exist in the
simulator and nobody ever observed them. The review measured it: changing only the hidden shocks
moved the first control year's decision on 188 of 252 contracts and flipped 26,519 path decisions.
The rule now conditions on the misses of **played** seasons and integrates the rest out, which is
exact rather than approximate because the joint law is Gaussian and participation is independent of
it. Seeing a played season's production is the same as seeing its miss because the shape is
monotone, now asserted.

**(3) A historical valuation was using future offer bands.** The floor was dated; the 2026 regime
switch was not. The agreement was ratified in the summer of 2025, so a 2021 signing pricing a 2026
control year sees $1.00M on a $1M salary, not $1.10M.

**(4) The headline compared three changes at once.** The informed rule stopped at the first
expected loss while the ceiling counted later years, and it averaged prices while its baseline
priced the mean -- and the league-minimum floor makes those differ even with no information. Six
rules now sit on the same draws, each differing from its neighbour in ONE thing, $M a contract over
398: take every year 0.281, production's rule 0.442, decide in advance 0.637, myopic informed
0.702, decide as you go 0.703, knew the path 0.901.

| the comparison | what changes | $M |
|---|---|---:|
| decide as you go vs decide in advance | the information only | **+0.066** |
| decide as you go vs myopic informed | two specified policies, NOT the option | +0.001 |
| the right vs the obligation | being able to walk away | **+0.422** |
| decide as you go vs production's rule | all three at once, NOT an option premium | +0.261 |

**The largest number is not about information at all**: being able to walk away is worth $0.422M a
contract, six times what the club's information is worth.

**A finding about production, not only about this module.** Production's `rfa_terminal_value.py`
reads the same expiry column the same way -- its docstring states that "UFA no QO (team already
declined to qualify) -> terminal value = 0". Of the 187 contracts where production carries no
terminal value while this tree finds a right, **130 carry a label production zeroes outright: 97 "UFA no QO" and 33 plain "UFA"**. Flagged.

Suite **28 passed, 0 skipped, 0 failed**, with each of the four defects reintroduced and caught.
Report rewritten: `40_DOCS/model_evidence/Control_Years.md`.

**2026-09-17c — the first control-year pass. ITS $0.27M HEADLINE IS WITHDRAWN; see the
2026-09-17d entry above.** The first item of the remaining valuation work. `control_years.py` and
`run_control_years.py` (new) price the seasons a club still owns when a contract expires with the
player still restricted. **252 of the 1,217 development contracts own at least one** -- 133 of them
one-year deals, 86 two-year -- which is exactly the population where the rebuild sits below
production in the reconciliation.

**Control is a right, not an obligation, so it is a stopping rule and not a stream.** Four rules on
the same draws, differing only in what the club knows when it decides, $M a contract:

| control yrs | n | take every year | decide in advance | decide as you go | knew the path |
|---|---:|---:|---:|---:|---:|
| 1 | 88 | -0.556 | 0.079 | **0.190** | 0.367 |
| 2 | 93 | -0.038 | 0.317 | **0.614** | 0.934 |
| 3 | 55 | 1.117 | 1.111 | **1.453** | 1.628 |
| all | 252 | 0.136 | 0.451 | **0.716** | 0.950 |

A club **forced** to take every control year loses money on the deals with one or two of them. The
same seasons with the right to decline are worth +$0.19M and +$0.61M. **[WITHDRAWN 2026-09-17d]** This entry called $0.27M the value of deciding as you go. It is the
gap against production's rule, which differs in three things at once -- pricing the mean rather
than averaging the price, deciding in advance, and stopping at the first loss. Against a baseline
that changes only the information, the answer is **$0.066M**.

**The club's decision cannot see the season it is deciding about.** It updates the forecast by the
misses already realised on the path, through the persistence the simulator already fitted,
integrated through the empirical shape rather than substituted into it, and it conditions the
chance he plays on whether he is in the league now. Scrambling every season from the decision
onward moves nothing, bit for bit; scrambling the past moves it at every horizon.

**The ceiling was wrong in the first draft and is fixed.** Stopping at the first bad year is not
what a club with perfect foresight would do, because the right dies when it walks away: on a path
worth +5, -1, +10 it sits through the bad year. The ceiling is the best prefix, which is never
below zero and never below any other rule.

**Against production:** 241 in both; production's terminal value means $0.894M against $0.409M for
the same declared rule here, on different information dates, rank correlation 0.547 declared and
0.759 informed. The 57 contracts production prices at zero are the D13 truncation and not a
disagreement about ownership -- the declared rule here gives zero on all 57 too.

**The weak point is the offer's base salary.** The formula runs off the final year's base salary
and this tree's source carries an average; measured against the season spine, 155 of 593 have a
final salary above the average, 90th percentile ratio 1.10. The average makes the offer too cheap
and the control year too valuable, and that is the direction.

Also: the league minimum is now dated the way the cap ceiling already was (only figures published
before the signing, 3% beyond), the published 2026-29 schedule is in the table, and the offer bands
are checked against production's implementation on 4,000 random cases at $0.00. Suite: **28 passed,
0 skipped, 0 failed**, the three new checks each verified by deliberately breaking them. Nothing
adopted: the control value is written beside the contract's surplus, never folded into it. Report:
`40_DOCS/model_evidence/Control_Years.md`.

**2026-09-17 — the reconciliation is corrected, and the claim it supports is much narrower.**
An independent review found the survival decomposition in the 2026-09-16h pass was not a
decomposition at all. `contract_npv.py` builds `surplus_no_survival` as **undiscounted** contract
surplus plus terminal value at its own reference date, so subtracting production's NPV from it
removes the discounting along with the hazard. The tell was in the output and was missed: it
produced **negative** hazard effects, and removing a survival haircut cannot lower a value when
the value is nonnegative and everything else is held.

**`run_production_reconciliation.py` (new)** imports production's own engine, prices each contract
through it, and rebuilds the no-hazard value from the per-season detail with cost, the discount
factor and terminal value all held:

    no-hazard NPV = sum over seasons of (value - cost) x discount + the original terminal NPV

| term | n | production $M | no hazard $M | the hazard is worth | gap to rebuild | claimed 09-16h |
|---|---:|---:|---:|---:|---:|---:|
| 4 yr | 66 | -4.49 | -3.63 | **+0.86** | +5.03 | +0.70 |
| 6 yr | 33 | -14.32 | -12.64 | **+1.69** | +15.86 | +0.76 |
| 7 yr | 26 | -21.23 | -19.56 | **+1.67** | +24.61 | -0.17 |
| 8 yr | 22 | -28.19 | -25.90 | **+2.29** | +33.63 | -0.58 |

Every effect is positive, as it must be, and **v1.2 asserts it** rather than printing a count.
It also computes every figure from the engine's own summary and asserts the saved spine still
agrees: the first version took details from the engine and totals from the spine, which agree
only while the spine is current -- adding $1M to the saved totals alone produced 1,043 negative
hazard effects and the runner printed the count without failing. Both assertions were tested by
deliberately breaking them. **The
supported statement is only that the exit hazard alone does not explain the long-contract gap** --
roughly nine-tenths of it survives removing the hazard. It does **not** locate the disagreement on
the value side, and the 09-16h entry saying it did is withdrawn.

**Matching on contract ID does not establish that the two sides priced the same asset.**
Production's sweep labels its output with the ID it asked about; the engine follows a chain and
can value another. Of 1,141 joined rows: **10** value a different contract, **3** cover a different
number of seasons, **185** carry terminal control value the rebuild excludes, **46** disagree
about cost by more than 10%, and **240** have a valuation year different from the signing year.
**912 pass the four asset tests** -- the same asset, whatever the date. **[CORRECTED after a
second review pass]** That is not "comparable on every test": **217 of those 912 have a valuation
year away from the signing year**, leaving 695 that pass the asset tests and the date flag
together, and even those are not on the same information date. The date flag falls hardest where
the disagreement is largest -- **17 of the 22 eight-year contracts** -- so the strictest screen
leaves five eight-year deals, too few to report. Excluding on the date would hide the dating
difference rather than fix it. Every row keeps its place in `production_reconciliation.csv` with
flags and a written reason; nothing was dropped silently and no production input was changed. The attrition is almost all short contracts -- all 185
terminal-value rows are one- to three-year deals -- so four, five, seven and eight years lose
nobody and the term gradient is unaffected. The largest cost disagreements are a **source
inconsistency**: the supplied season spine carries a cap hit an order of magnitude from the
contract's own AAV (5606 at $19.216M against $1.866M; 6216 at $8.625M against $0.750M) and
production prices the cap hit.

**Two framings corrected.** The two sides are not both discounted from the signing: production
values from **1 July of the first contract season**. And term-group means account for **84.8%** of
the squared variation in the dollar gap -- strong, but not literally all of the disagreement, and
the definitional differences above can themselves vary with term.

**`run_valuation_integration.py` v1.2** drops the false decomposition, renames the column honestly
to `production_surplus_nominal_no_survival`, and gains the guards that in-memory input mutations
defeated: required-column schema checks, duplicate-key checks before every join, explicit merge
cardinalities with a final uniqueness assertion, a reserved-cohort refusal in this consumer, a
cross-artifact check that the simulation's point surplus equals the market comparison's adopted
surplus to within $1, and named missing IDs instead of `min(n_sens, n_sim)` as evidence the two
populations agree.

**2026-09-16h — the first reconciliation pass. ITS SURVIVAL DECOMPOSITION IS WITHDRAWN; see the
2026-09-17 entry above for the corrected arithmetic and the narrower claim it supports.**
`goalie_value_spine.csv` arrived, the goalie engine's parity gate passes at **$0.000284** (the
locked figure), and `contract_npv.py` prices **2,981 contracts (2,591 skater, 390 goalie)** with
**median +0.29, p10 -7.80** -- every locked figure exactly. Report:
`40_DOCS/model_evidence/Production_Reconciliation.md`.

**The two systems agree about ranking and disagree about long contracts.** 1,141 contracts in
both. Rank correlation 0.418 overall, but that hides everything: the gap is **monotone in term**,
from -$0.39M on one-year deals to **+$33.63M on eight-year deals**, where production says the
average contract destroys $28M and the rebuild says it creates $5M. **Within each term the two
still agree about ordering** (rank correlation 0.69-0.89 from three to eight years). They agree
which long contracts are better than which; they disagree about whether long contracts are worth
signing.

**[WITHDRAWN 2026-09-17]** This entry claimed the exit hazard had been ruled out and the
disagreement located on the value side, on a decomposition that subtracted an undiscounted column
and so removed the discounting along with the hazard. Its figures (-$0.58M at eight years, $0.76M
at six) are wrong and its conclusion was not earned. The corrected figures are +$2.29M and +$1.69M
and they support only that the hazard alone does not explain the gap. See the 2026-09-17 entry.

**One thing does not reproduce:** `goalie_value_spine_v2.csv` hashes to `7e481bf4...` against the
record's `55c935dd...`. Every content check on it passes, including the parity gate and the 1,730
priced rows. **[CORRECTED 2026-09-17]** The float-formatting explanation offered here was a guess
and it is withdrawn: an independent rerun in a separate checkout regenerated the file and got
`55c935dd...` exactly, with parsed values and missingness matching, so the difference is specific
to this container and remains unexplained.

**Caveats that stand:** neither side is scored against an outcome, so this is two models
disagreeing and not evidence that either is right; part of the level difference is definitional
because the two put participation in different places; 22 eight-year contracts carry the largest
gaps; and the rebuild's long-horizon forecasts lean on a declared extrapolation that is flattered
upward by a stated amount.

**2026-09-16g — the production chain runs here, and valuation integration is built.** Thomas
supplied `contract_season_spine.csv`, so production's own chain runs in this container for the
first time. Its guards reproduce the locked record exactly: **Stage 0a and 0b PASS** against the
locked regression, **6,892 priced skater rows**, and the **k=0 identity at $0.00** on 397 shared
rows. `skater_value_engine`, `skater_forward_projection`, `rfa_terminal_value` and `exit_hazard`
all complete.

**`run_valuation_integration.py` writes `contract_valuation.csv`** -- one row per contract, 1,217
contracts and 29 columns, with the join asserted rather than assumed: what the club committed
(aav, length, discounted cost), what the adopted forecast says (production per season, value,
surplus), the same surplus under all five forecasts, the distribution around the adopted one
(mean, sd, 10th, 90th, chance of a loss), and the declared sensitivities (term-free, the miss's
cross-season dependence, absorbing participation). Everything downstream should read this rather
than joining the three runners' CSVs by hand.

**ONE FILE STILL BLOCKS THE RECONCILIATION: `goalie_value_spine_v2.csv`.** `contract_npv.py` prices
both positions and reads the goalie spine at startup, so the skater half cannot run without it.
Running `goalie_value_engine.py` to produce it does not help: its Stage P parity gate reads a
previously locked `goalie_value_spine.csv`, which is also absent. Either file unblocks it --
`goalie_value_spine_v2.csv` directly, or `goalie_value_spine.csv` which lets the engine run and
its parity gate be verified (the locked record puts that gate at $0.000284 and the v2 file's MD5
at 55c935dd...). Every other production input is present and reproduces.

**2026-09-16f — simulation review CLOSED; next is valuation integration, and reconciliation is
blocked on one file.** Three qualifications from the closure folded in: the average-production
sentence still carried 0.3495 against this run's 0.3487; the returns-against-absorbing pair is an
**estimate, not an identity** (shared draws remove the difference between two independently drawn
participation samples, not the Monte Carlo error of a comparison whose transition rules differ --
an independent rerun gives $11.0127M against $11.0745M, which is the sampling wobble on a
22-contract cohort at 2,000 paths); and check 25's docstring used pricing language for something
that compares drawn production on a held forecast and does not reconcile dollars.

**CONTRACT-BY-CONTRACT DOLLAR RECONCILIATION NEEDS `capspace_clauses.csv`.** The plan asks for
full-chain movement against the production spine. `30_OUTPUT/contract_npv_spine.csv` is not in this
container and building it means running the production chain, which reads
`contract_season_spine.csv`, which `join_clauses_to_spine.py` builds by annotating the PuckPedia
contracts with the cap-space.com clause scrape. That scrape is not in the repository and the
builder hard-fails without it.

**Verified, so the ask is precise:** the valuation path reads **no clause column at all** --
nothing in `skater_value_engine.py`, `skater_forward_projection.py` or `contract_npv.py` touches
`ntc_full`, `nmc_full`, `clause_*`, `has_any_clause` or the bonus fields. So a spine built with
empty clause columns would be identical for the NPV path's purposes, and the locked figures on
record (k=0 max diff $0.00, 6,892 priced skater-seasons, median NPV +0.29M, p10 -7.80, 2,981
contracts) would confirm it. **That synthesis was not done**: fabricating an input to a production
chain whose output is meant to BE the reconciliation reference is the wrong risk to take quietly,
and a subtly wrong spine would be hard to detect from the reconciliation itself. Either
`capspace_clauses.csv` or an already-built `contract_season_spine.csv` unblocks it; alternatively,
an explicit decision to reconcile against a clause-free spine with the locked figures as the
acceptance test.

**Not blocked, and next:** valuation integration itself -- carrying the point valuation, the
simulated distribution and the surplus through one contract-level artifact -- needs nothing that
is missing.

**2026-09-16e — the two corrections from the repair verification are in.** Suite: **25 passed, 0
skipped, 0 failed**.

**The common draws were half common.** The runner built shared participation uniforms and never
passed them, so performance draws were shared and participation was redrawn per arm. The one-season
contrast printed as 0% while all 605 one-season contracts actually differed, by -0.106% on the
cohort. Participation uniforms are now passed to every arm, and **the one-season identity is
asserted path by path rather than reported**: 605 of 605 identical, contrast 0.00000000%. The
returns-against-absorbing pair reads $11.01M against $11.08M on shared draws, where it previously
read $11.02M against $11.09M without the noise removed.

**The leakage guard did not test the runner.** Check 25 built its own correctly-dated calibrator,
so it tested the calibration and not the SELECTION -- and selection was where the defect was. The
reviewer proved it by stubbing the runner's functions out entirely; the check still passed. It now
drives `per_season`, `page_dependence` and a named `calibration_for` that the runner itself calls,
on a sample spanning two pages, and asserts that the two pages give DIFFERENT answers so a revert
to latest-page selection cannot pass unnoticed. Verified by reverting: stubbing `page_dependence`
fails it, and restoring `max(spreads)` selection fails it.

**Source comments brought into line with the corrected report** -- absorbing exits, a bending
tobit prediction and point valuations assuming independent errors were still described in
`npv_simulation.py` after the report had withdrawn all three.

**Carried as prototype limitations, not defects:** the return rate is estimated from recent
absences and applied to every absent state regardless of age or how long the player has been out;
two contracts (4921, 6809) need an exit probability clipped, missing their target playing
probability by 0.045 and 0.381 percentage points.

**2026-09-16d, revised after review — an aggregate contract simulator, and Phase 5 is NOT
closed.** The review found two implementation defects and one scope claim; all three are fixed and
the reporting is corrected. Report: `40_DOCS/model_evidence/NPV_Simulation.md`. Suite: **25 passed, 0
skipped, 0 failed**.

**The blocker was a look-ahead of exactly the kind the leakage battery exists to catch.** The
runner fitted one calibrator on the latest page in the whole contract input -- 2025, whose replay
holds outcomes through 2024 -- and used its shape and persistence for all 1,217 earlier contracts.
Forecasts and price lines were rolling; the uncertainty around them, the only part that reads
outcomes, was not. Each contract now uses its own page. **New check 25** corrupts every season at
or after the decision date and requires the shape, scale, persistence and return rate to be
identical to the last digit. The existing battery could not have caught this -- it tests the
forecast and the band, and the defect was in the runner consuming them.

**The copula imposed the wrong correlation.** Rank correlations were handed straight to the normal
draws; a Gaussian copula with latent r delivers (6/pi)*arcsin(r/2). Asking for 0.427 delivered
0.410. Fixed by inverting, and **the test is now analytic** rather than Monte Carlo, because three
thousand paths could not see the error and six hundred thousand could.

**Returns were excluded, not shown absent.** "No term has rising marginals" is a non-sequitur -- a
marginal can fall from 90% to 70% with one path in ten a return. Now a two-state chain with a
return rate estimated before each decision date (~0.10); absorbing kept as the sensitivity, and it
costs little ($11.02M against $11.09M of within-contract sd on the eight-year cohort).

**Reporting corrected:** 228 of 1,217 contracts change sign (the "none" was read off tier means);
the dependence counterfactual keeps participation correlated in both arms and isolates the
conditional performance error only; a point valuation does NOT assume independent errors; the
floor is the convexity, not a bending tobit; the one-year 0% now runs on common draws; and every
figure comes from one run.

**What holds after the fixes:** the identity, now checked against `ProductionCurrency.value`
independently, at $1.49e-08 on 300 contracts. The gap between averaging path values and valuing
the average path, +$0.19M on the average contract, concentrated where the floor binds and
vanishing for stars. The spread: an eight-year cohort averaging $11.0M of within-contract sd
around a $5.5M mean with a 38% chance of losing money, and the miss's cross-season dependence
widening a seven-year deal by 41%.

**Phase 5 remains open.** Still absent against the written plan: the RFA walk-away and control
years (their absence makes the lower tails too heavy, and does not mean every downside was
unavoidable), goalies, contract-by-contract dollar reconciliation, and development dollar scoring.
The aggregate draw does not retire the plan's joint rate/games/participation design for later
consumers.

**2026-09-16c — the review stage is closed and the first item after it is done.** The component
variant's `AttributeError` is repaired and the suite now covers every registered variant:
**23 passed, 0 skipped, 0 failed**, including all 34 variants fitting and answering the grid.

**The cause was a second copy of a rule.** `A2PerComponentWindow` has to override the training-pair
builder to construct its anchors differently, and it was written by copying the base builder and
dropping the three lines that record which horizons the fit managed. The class then read
`fitted_horizons_` a moment later and raised. That is the failure this codebase warns about in two
other files, so the fix takes the lines out of both builders into one `_record_fitted_horizons`
that each calls, rather than making a third copy.

`BaseModel.fit` now also sets `fitted_horizons_ = None` up front. None already meant "fitted
nothing, so no horizon is out of range" wherever `_guard_horizons` read it through a getattr
default; making it explicit means a model that SHOULD have recorded a range fails where it can be
seen rather than with an AttributeError somewhere downstream. No behaviour changes: the two
unrestricted models already resolved to None.

**Next, in the order the reviewer set:**
1. **The joint simulation**, on the fitted spread, with the zero-uncertainty identity it already
   satisfies one layer down and the distribution-mean guard it now has.
2. **Remaining valuation integration and contract-by-contract dollar reconciliation.**
3. **The back-test, with the grouping rule and evaluation protocol declared in advance**, all
   predefined categories evaluated and sensitivity reported. Keep the reserved evaluation sealed
   until those choices are fixed.

**A wording distinction to preserve** (the reviewer's, and it is right): the ranking of GROUP
AVERAGES is stable across forecasts. Individual contract rankings are not necessarily identical,
and nothing here tested them.

**2026-09-16b, revised after review — the valuation sensitivity, on a declared fixed grouping.**
Same 1,217 development contracts, five forecasts from production's own through the adopted
candidate, groups cut ONCE on the candidate's forecast and applied to every column. Report:
`40_DOCS/model_evidence/Valuation_Sensitivity.md`.

**Every group keeps its sign in all five columns and the ordering is identical in all five.**
Worst to best: 2+ < below 0 < 0-to-0.5 < 0.5-to-1 < 1-to-2. Contract by contract the models
correlate 0.974-0.988 with production's forecast, same sign on 88-97%, mean gap $0.24-0.47M.
**The earlier report's "top tier flips sign" was an artifact** of letting each column cut its own
tiers, which gave them 51, 68, 18, 19 and 18 contracts -- different populations, not the same
contracts changing sign. Withdrawn, along with "a second independent reversal".

**The magnitude is still unsettled** even though the direction is not: the top group runs -1.74 to
-4.55 $M across forecasts, on 18 contracts, with no uncertainty estimate and no realised outcome.

**Participation, tested properly:** pinning the probability of playing to one while holding the
imputed aging moves the top group -1.736 to -1.910 (currency refitted) or -1.592 (held). Signs and
ordering survive. The earlier "-1.74 to -1.68, barely matters" came from a pair that also swapped
the aging curve; that claim and "calibration errors are not what threatens the conclusion" are
both withdrawn.

**The sample loss is at the price fit, not the forecast horizon.** 1,896 eligible, 438 lost at
attachment, 241 lost because the signing quarter had too few earlier signings to fit a line, 1,217
priced. Of 35 excluded six-year deals, 34 are lost at the price-fit threshold. **"Extending the
forecast's reach is the cheapest gain" is withdrawn** -- it is the wrong stage.

**What follows, and it replaces the instruction in the previous version of this entry:**
1. **Finish the valuation and back-test work with a declared grouping rule stated in advance.**
   Evaluate the predefined categories and report where conclusions are sensitive. **Do not select
   or drop thesis categories on the strength of their current development-sample signs** -- that
   is the selection problem this project exists to avoid, and the earlier "cite three, drop the
   elite" instruction is withdrawn.
2. Keep three things apart in the write-up: agreement among model valuations is a robustness
   check, a back-test against realised outcomes is evidence about performance, and systematic
   trade mispricing is the claim that still needs testing.
3. The term framing contrast is large and real ($8.76M to $9.70M on the fixed top group across all
   five forecasts) and remains an open judgement. It is a contrast between two declared framings,
   not a measure of model uncertainty.
4. **Open defect:** `A2AgingParticipationImputed` raises `AttributeError` on `fitted_horizons_` in
   its own fit, so a registered candidate cannot run through the contract path. The 22 checks pass
   despite it, so they do not establish that every registered variant runs.

**2026-09-16 — the diagnostic loop is closed. The limitation is measured; its causes are not.**
The coverage decomposition was fact-checked and its tables reproduce, but most of the causal
reading did not survive and is withdrawn (nine items, listed in
`40_DOCS/model_evidence/Coverage_Decomposition.md` section 5). **Do not start another tuning cycle on
this sample.** Repeated adjustments to a development sample that has already been inspected many
times cannot separate these causes, and each pass spends credibility on a question the exercise
is not built to answer.

**What is established and goes in the write-up as stated:**
- Nominal 80% ranges hold 82-84% of outcomes overall, **61% for the 3+ tier five seasons out** and
  **66% for players 22 and under**; 18.5% of played star seasons five out finish above their own
  page's 95th percentile, where 5% is intended.
- Participation probabilities are miscalibrated for those groups: 22-and-unders under-predicted at
  every horizon (0.677 against 0.804 five out), 3+ at 0.781 against 0.883, 34-and-overs
  over-predicted at 0.491 against 0.373 at the valuation season.
- In a common-unit accounting that closes, the stars' bias is mostly **rate** (-0.680 of -0.866
  five out) and **games played is a substantial error source nothing had remarked on** -- the
  largest single component of the young players' bias three seasons out (-0.207 of -0.340) and the
  whole of the stars' bias at the valuation season (-0.178 of -0.172).
- **The respective roles of participation, games, rate and selection are unresolved.** Say that.

**Next, and it is the question that decides whether any of this matters:** does the thesis's own
conclusion move? Run the valuations and the trade-mispricing categories across reasonable
forecast alternatives. If the categories survive, an imperfect forecast still supports the
argument and the paragraph above is a limitation. If they do not, that is a finding about the
thesis, not about calibration. Then the rest of the milestone: the joint simulation, separate rate
and games bands, trade-date updates, control-year and goalie treatment, contract-by-contract
dollar reconciliation, and the holdout policy.

**Carried forward from the withdrawn reordering, because it is measured rather than inferred:**
the games forecast deserves attention it has not had, and the star residual remains a rate defect.
Neither is a ranking of causes.

**WITHDRAWN, same day — the "rising sensitivity" open question.** It was raised on a test whose
helper refitted the model on the perturbed data while claiming the fit was held fixed. With the
fit frozen the pass-through **falls** with distance, 0.23 at the valuation season to 0.15 five
seasons out, which is what theory expects. Corrected in `run_leakage_tests.py`; both the frozen
and the refit responses are now reported, the second named as what it is.

**2026-09-15c, after review — three fixes landed and one is worth carrying forward.** The
independent review of `73b77ee` found the refitting sensitivity test above, a residual diagnostic
that used the last page's calibrator for every page, and a predictive distribution whose mean sat
up to 0.23 wins above the point forecast it surrounded because the shape was never centred. All
three are fixed; the third is the one to remember, because **every existing guard passed while it
was wrong** — the forecast columns were untouched and the zero-spread identity removes the shape
it would have had to inspect. A simulation reads the distribution's mean, not the column. Check
22 now integrates the returned quantile function and requires the two to agree, and it fails both
ways so a version that stopped centring fails it.

**2026-09-15c — the 2026-27 ceiling is entered, 2027-28 is not, and production disagrees.**
`rebuild_config.CAP_CEILING` gains 2026 = $104.0M (Thomas, confirmed), announced 2025-01-31 and
enforced as such: a valuation dated the day before still extrapolates it, one dated the
following July uses it exactly. Before this the rebuild grew it from the 2025-26 ceiling to
$98.4M, understating the denominator of every 2026-27 cap share by 5.4%. 2027-28 stays out —
the $113M in circulation is an estimate, not a set ceiling. **Production carries 2027 =
$113.5M** in `skater_forward_projection.py` and `goalie_value_engine.py`, commented as a
published 2025 MOU figure. Under D11 only the valuation season's own ceiling is read and there
is no 2027-28 page, so nothing priced today depends on it; it stops being inert the day one is
built. **Thomas's call**, in the flags. Production was not edited.
**Fourth repair verification, 2026-09-15:** reviewed `4b9723a` in isolation. All 17 repair
checks pass with no skips. Independent full-run audit confirms identical coefficients across
18 comparable quarters and zero shared-currency repricing differences for all 12 named cases.
The all-rejected request returns zero rows and one rejection record; empty input also passes.
The two preceding findings are closed. See `40_DOCS/model_evidence/reviews/Fourth_Repair_Verification_Codex.md`.
No new blocking defect found in the changed paths. Next milestone is the remaining simulation,
A3, control/goalie, uncertainty, dollar reconciliation and final-validation work. Rejection
CSV reporting still is not a complete per-run sample audit. Candidate implementation remains
unmerged; production code and the previously verified forecast specification are unchanged.

**2026-09-15 independent rebuild review: prerequisite before the experimental next steps below.**
See `40_DOCS/model_evidence/reviews/Player_Rebuild_Candidate_Review_Codex.md`. Correct shortened-season rate/games units
and the participation event; enforce eligible samples and fitted contract horizons; add the real
production comparator; date market fits at signings; implement consistent ex-ante caps and
discounting. Then rerun development comparisons before tuning the remaining star residual.
Complete the missing predictive distributions, A3 update, control-year/goalie gates and simulation;
record market versus forecast holdout exposure before final confirmation. Review only: no fixes
adopted and no locked decision reopened.

**2026-09-15 — experimental rebuild (`50_REBUILD/`), next steps in order.** Phases 0-4 are built
and reported; nothing is adopted into production. In priority order:
1. **The elite tier is not identified, and it is the thesis's headline.** Surplus at 2+ forecast
   wins a season flips sign between the straight and log currencies (+$3.00M against −$0.78M) on
   37 contracts, and the named-player check makes it concrete: the log currency says McDavid at
   $12.5M was overpaid by $51M. Options: pool the goalie and prospect pillars to widen the top of
   the sample, extend the panel back, or state in the paper that the top is not identified. **No
   back-test result about stars should be cited until this is settled.**
2. **The star residual in the forecast.** The model still under-rates its best players by about a
   third of a win over the first three seasons, located in the rate rather than participation
   (top decile predicts 2.360 against 2.698 actual). The hinge variant recovered a fifth of it.
3. **Young players** (aged 20 and under: error 1.034, bias −0.346, the worst population in the
   model by a factor of two). The fix is probably a prior from the prospect pillar rather than
   more machinery in the player chain.
4. **Draft and prospect pillars onto the rebuilt currency**, then the back-test.
5. **The confirmatory run**, once and once only, at the end. Prediction on record: the advantage
   will be nearer 20% than 40%, because it narrows monotonically across the development window
   (−38.1% in 2015 to −22.3% in 2021).
6. **Goalies are untouched** by the rebuild.


**2026-09-14d — player model rebuild plan, Fable version (proposal, awaiting Thomas's choice).** `40_DOCS/model_evidence/Player_Model_Rebuild_Plan_Fable.md`: Phase 0 dates, identities and a frozen-information harness; Phase 1 the ability forecast (component-wise reliability shrinkage, rate and games separate, in-season update at trade dates); Phase 2 participation with returns and control-year gates; Phase 3 additive aging on the shrunk rate with selection weights; Phase 4 a contract-price model and a production currency, both dated at the signing; Phase 5 valuation by simulation; Phase 6 rebuild, one confirmatory run, lock. Six decisions (term framing, reference market, second provider, holdout policy, locks opened, comparables fate) are needed before Phase 4, none before. Two test scripts now carry the evidence: `signing_date_audit.py` (30% of the rate sample signed before its trailing seasons were complete, 58% at 3+) and `component_persistence_test.py`. Nothing adopted; the competing plan (09-14c) is `40_DOCS/model_evidence/Player_Model_Rebuild_Plan.md` and its review `40_DOCS/model_evidence/Ground_Up_Player_Model_Review.md`.

**2026-09-13 — 2026-27 page, D28 extensions, aging-curve audit.** Done: the 2026-27 page is live in the panel and dashboard ($104.0M ceiling, reads 2025-26); signed extensions count from their signing date (D28), including in-season dashboard variants; the one-season-left curve label is fixed. Follow-ups, in order:
1. [ON HOLD 2026-10-04, Thomas: until Karl is up to speed] **Refresh the PuckPedia contract export** (current one ends 2026-05-21), then double-click `Open-Dashboard.cmd`, which rebuilds everything from the contract spines up (2026-09-28m). The 2026-27 page is missing all summer-2026 signings until then.
2. [DROPPED 2026-10-04, Thomas: belonged to xNPV 0, archived; except (a), the back-test's realized-value currency, which is ON HOLD with the back-test items] **Aging-curve pool decision** (deliberate revisit of the locked curve): whether to admit first seasons to the comparables pool, base first-year players on their first qualifying season, and/or pool adjacent ages at the thin ends. Options and evidence required: `40_DOCS/model_evidence/Aging_Curve_Coverage_Audit.md`. **Added 2026-09-13b:** a fourth candidate, limiting the blend to the 50 most similar comparables with the pooled weight kept (held-out gains 0.3%-0.8% overall, 1.3%-2.1% for 3+ players' season totals; `40_DOCS/model_evidence/Aging_Comparable_Limit_Test.md`). Separately, examine the +0.5-0.6 WAR/season held-out over-projection of 3+ players' season totals, which comes mostly from the unshrunk valuation anchor rather than the curve. Confirmed in dollars in the production chain the same session (`npv_realized_by_tier.py`: +$0.98M per season for 3+, under-projection below 1 WAR, no overall bias). Tested the same session (`anchor_shrink_test.py`, `40_DOCS/model_evidence/Anchor_Shrink_Test.md`): a 2009-2017 pull-back fixes the middle tiers but overshoots stars; refitting the market line on pulled-back WAR does nothing. Next, in order: (a) decide the back-test's realized-value currency (price per recent win vs per delivered win), which decides whether stars are over-valued at all; (b) if the pull-back is pursued, calibrate it on a rolling recent window at valuation dates (not contract starts) and test it out of sample. Both must precede any back-test result comparing star and non-star sides of a trade. **2026-09-14 sweep (`40_DOCS/model_evidence/Pipeline_Experiment.md`):** the recommended package is a rolling starting-point pull-back plus the contracted-population exit hazard (L+H), with top-50 comparables; (a) above still comes first, then a deliberate revisit of the k=0 identity and the hazard population in `exit_hazard.py` with full-chain movement recorded. Second pass the same day: age in the pull-back (LB3A+H, +top50) is the lowest-error production rule and near NPV-neutral; the value line is a framing decision (term-free −19% or with term −39% on held-out cap hits; term adds $3.3-4.1B of NPV). Decide the framing (possibly after the draft and prospect pillars), then which locked rules to open: k=0 identity, D6-D9, hazard population, comparables.
3. **D11 vs the published cap schedule** for t0 ≥ 2025 (STANDING_FLAGS). Decide before any 2025-26 or 2026-27 valuation is cited.
4. **Phase 4 trade scoring** must call `npv(pid, t0, as_of=trade_date)` so extensions signed before a trade are in the asset.

**Target-specific aging yardstick comparison completed (2026-09-10).** The tested median-target-distance rule slightly increased errors in whole-career holdout and historical training windows. Retain the shared production scale; no broader claim that it is optimal. See `40_DOCS/Aging_Yardstick_Comparison.md`. New follow-up: review the Erik Gustafsson / Erik Gustafsson 88 career-key collision in the aging input and implement an identity correction only after checking downstream effects. The comparison excluded that career equally from both alternatives; production remains unchanged.


**TOP OF QUEUE (2026-09-08) — DONE 2026-09-09. Migration verified clean.** The full player chain
(`skater_value_engine` → `skater_forward_projection` → `rfa_terminal_value` → `exit_hazard` →
`contract_npv` → `contract_npv_panel`) plus `goalie_value_engine` all re-run on the desktop
machine post-migration. Every recorded figure reproduced: `[1a]` skater k=0 max diff $0.00,
6,892 priced skater-seasons, median contract NPV +0.29M, p10 -7.80, NPV panel 6,939 rows,
`[1b]` 776 goalie k=0 rows / 13 divergences (< 19 assert), goalie parity gate $0.000284,
`goalie_value_spine_v2.csv` byte-identical (MD5 `55c935dd…`). **One target figure in the old
version of this line was stale and is now corrected: the sweep prices 2,981 contracts (2,591
skater + 390 goalie), not 2,909.** The 2,909 was a 2026-07-05 number; the 2026-07-29 goalie
stale-anchor / flat-carry fix (v2.9 change log) made ~72 more goalie contracts priceable and
v2.9 updated the median/p10/panel figures but not the contract total. Inputs all byte-identical,
git tree clean, so the pipeline is sound. Rebuilt draft curve also reproduced this session
(matches to the cent). See the Change log v3.1 entry.

**Editorial update (2026-09-09).** Doc 1 has a new 1370-word draft incorporating the user-provided editorial feedback at `40_DOCS/Doc_1_Circularity_and_Game_Value.docx`. User reading and visual pagination verification remain; broader repository-review work is deferred for now. **[DROPPED 2026-09-28: the Docs 1-5 read-through and page-layout check is long overtaken (Thomas).]**

**SECOND (2026-08-28, consolidated 2026-09-09) — DONE 2026-09-09.** Write the five explainer
documents per `Explainer_Document_Plan.docx`. All five drafted and placed in `40_DOCS/`:
`Doc_1_Circularity_and_Game_Value.docx`, `Doc_2_Player_Pillar_I.docx`,
`Doc_3_Player_Pillar_II.docx`, `Doc_4_Drafting_Prospects_Unbuilt.docx`,
`Doc_5_Cross_Cutting.docx`. Written in the humanizer voice, each section carrying its four
required elements (how it works, why built that way, what it doesn't do, what's untested).
See the Change log v3.5 entry for sourcing and the open items each document surfaced.
Docs 2-5 were rewritten and checked against implementing code on 2026-09-09 at the user's request (see `sessions/2026-09-09f.md`). Text and core WordprocessingML schema checks pass. User reading and visual pagination verification remain; rendering is unavailable in the current runtime. No model changes or queue reordering resulted. **[DROPPED 2026-09-28: the Docs 1-5 read-through and page-layout check is long overtaken (Thomas).]**

**Subsequent user correction:** that pass cut too much explanation for the supervisor. Fuller review copies now live in `40_DOCS/Supervisor_Drafts/` under the same filenames. These are the Docs 2-5 versions for the next read-through; see `sessions/2026-09-09g.md`. Preserve full explanations when removing AI prose. Qualifying-offer effective-date review added to flags, without changing the model or queue order. **[DROPPED 2026-09-28: the Docs 1-5 read-through and page-layout check is long overtaken (Thomas).]**

**Doc 2 annotations addressed 2026-09-10:** Section 3 now explains the aging calculation step by step with defined inputs and one worked example; other edits in the user's Downloads copy are preserved. Latest review copy remains in `Supervisor_Drafts`. User read-through and unavailable visual pagination check remain. See `sessions/2026-09-10.md`. **[DROPPED 2026-09-28: the Docs 1-5 read-through and page-layout check is long overtaken (Thomas).]**

**Second annotation pass (2026-09-10b):** comments 2-6 edited; similarity weighting explained in chat for the user's own rewrite, with that paragraph unchanged. Projection safeguards and exit-model explanation clarified. See `sessions/2026-09-10b.md`.

**Rationale:** the first power analysis (below) showed the real bottleneck is the unwired skater NPV engine and the never-estimated discount rate — not the back-test items (old P4-P6) the queue previously prioritized. Phase 1 now sits ahead of everything else.

**Phase 0 — closed items**
- [x] Clause join finalized. CLOSED 2026-06-19. (Fixed pre-existing Craft drift 2026-06-30: Craft still showed this in-progress.)
- [x] Goaltender WAR wired into the model, observed seasons (2015-2025). CLOSED 2026-06-30. See Player Model section below.

**Phase 1 — model spine [CLOSED 2026-07-05, all four sub-phases]**
Reproducible on both machines (Thomas's local run matches: `[1a] max diff $0.00`, full sweep 2,909 contracts). The model now produces real, discounted, contract-level NPVs for both positions.
1. **1a — discount rate r: CLOSED.** Structure locked (D15-D18): survival-weighted value side + 3% cap-growth denominator, fundamentals-only (GM impatience excluded, D15). Exit hazard h estimated from the panel (`exit_hazard.py`): established players barely exit (star 1.1%, regular 0.9%/yr), fringe/negative much higher (10.3%/19.4%), compounding with age. Goalie hazard estimated separately (11.55%/yr overall). No behavioral discounting — GM over-discounting is a back-test FINDING, not an input.
2. **1b — skater Value_t: CLOSED (both layers).** Layer 1 (`skater_value_engine.py`) → `skater_value_spine.csv`, 6,892 priced skater-seasons. Layer 2 (`skater_forward_projection.py`) → forward projection from any valuation season via the D3 decay path, D12 v3 negative-anchor handling, D11 ex-ante ceilings, D10 floor. k=0 reproduces Layer 1 exactly ($0.00).
3. **1c — RFA terminal value: CLOSED.** `rfa_terminal_value.py` → UFA expiry TV=0; RFA expiry walks the Layer 2 projection through control years vs iterated CBA qualifying offers (era-aware bands, D13 truncation, D14(c) empirical qualify-gate calibration). QO mechanics assert-self-test on import.
4. **1d — contract NPV summation: CLOSED.** `contract_npv.py` stacks Layer 2 + terminal value + survival weights + 3% denominator into one NPV per contract, both positions. Output: `contract_npv_spine.csv`, 2,909 contracts priced (2,591 skater, 318 goalie). Smell tests pass emphatically — bottom 5 by NPV are the consensus albatrosses (Karlsson/Doughty/Huberdeau/Price + Rantanen-2025 on an honest single-provider −0.76 WAR read); top contracts are cheap ELC/bridge deals. Goalie engine (`GoalieProjector` inside `contract_npv.py`): flat projection, self-calibrated goalie rate recovered from the spine at startup, λ convention corrected (D19).

**Phase 2 — power analysis (first run done, must re-run later)**
- [x] First run DONE 2026-06-30. See Power Analysis section below. **Must re-run after Phase 3 closes** — today's count was taken against an almost-unbuilt model.
- [ ] [ON HOLD 2026-10-04, Thomas: until Karl is up to speed] **Second arm owed on the re-run (added 2026-09-14).** The re-run is specified against the headline efficiency null only. It also needs the minimum detectable difference in a recovered discount rate by cap era and by club competitive position, given the dispersion of the measured surplus differential. Without it a null in `04_Discount_Heterogeneity_Sequence.md` reads as homogeneous time preference when it may be low power, which is the criticism the 2026-06-30 run drew. Specify both arms before the re-run rather than after.

**Phase 3 — remaining pillars, re-ordered**
- 3a (steps 1-2). Draft-pick yield curve — **CLOSED 2026-07-19 (D22-D27).** Linkage (draft_pick_linkage.py v1.1: 4,765 picks, guarded ID+name resolution) and curve (draft_yield_curve.py v1.1: cap-share surplus over D+1..D+9, cohorts 2007-2017, Rule A canonical) built and reproduced locally. Outputs: draft_pick_linkage.csv, draft_pick_outcomes.csv, draft_yield_curve.csv.
- 3a (step 3). **[2026-09-28: design batch answered by D29-D31 except the future-pick premium; see the top entry and `01_Draft_Model_Sequence.md`.]** **Price actual traded picks through the locked curve — NEXT.** Design batch owed before build: (1) future-pick discount premium (deferred flag comes due — premium may cover only arrival delay + team-identity uncertainty, never bust risk twice, Karl-sensitive), (2) unknown-slot convention, (3) conditional/protected picks. Also closed en route: the old 4d linkage task (done as step 1; raw ID coverage 99.9%, the recorded 94% was the spine-join rate).
- 3b. Elite Prospects production pull (verify slug crosswalk first). Now SECOND. **[2026-09-28: crosswalk verified; `ep_extract.py` v3.0 widened to 34 leagues from 2006-07; draft pass run; full pull owed. See the 2026-09-28k entry at the top.]**

**Phase 4 — back-test engine (folds in old P4, P5, P7)**
- 4a-i. Game-level model chain (scraper -> on-ice -> xG -> score state -> metric assembly). **[CLOSED 2026-07-03]** — see Game-Level Model section below.
- 4a-ii. [ON HOLD 2026-10-04, Thomas: until Karl is up to speed] Mid-season allocation application: split each back-test trade's season value around the trade date using `player_game_value`. [NEXT within Phase 4 — small, engine exists]
- 4b. Circularity fix: validate the model's projections vs the non-Bacon game-level metric. **[PRIMARY VALIDATOR RUN — CLOSED 2026-07-14.** Tier 1 player-level design (Thomas's call; trade-level Tier 2 deferred until draft/prospect components exist). trailing_war(t) vs GV-adj wins(t), win units only (goals ÷ pooled 5.903 — no dollars on the outcome side, so the Bacon-derived rate never touches the benchmark). n=6,027 player-seasons (88% ID-to-ID join via spine nhl_id ↔ GV player_id), Pearson r=0.576, Spearman 0.460, OLS R²=0.331; stable r=0.55–0.61 in every one of nine seasons; secondary t+1 horizon r=0.538 (n=4,988). Forwards r=0.648/R²=0.421 vs defencemen r=0.302/R²=0.091 — the same structural defensive-measurement gap from the 2026-07-04 battery, expected and documented, not new. **Framing locked (Thomas): descriptive convergent validity, NO post-hoc pass/fail threshold** — no bar was pre-registered for this run, so none is retrofitted. Script: `gv_4b_circularity_check.py`; outputs in `gv_4b_outputs/`. **Robustness leg RUN 2026-07-14 — 4b FULLY CLOSED.** GV-raw (both variants, regular season only, `gv_4b_robustness_check.py`): rebased r=0.609/R²=0.371, zero-sum r=0.564/R²=0.318 — bracketing the primary; F/D split replicates (F 0.663/0.642 vs D 0.442/0.277, rebased-D flagged as inflated by the documented rebase mechanism); t+1 degrades gently in all variants (0.565/0.530). Three independent validators now agree in a 0.56-0.61 band.]
- 4c. Standalone cap-retention pricing (~51 three-team deals). Self-contained — can run in parallel with any phase from here on.
- 4e. **Discount-rate heterogeneity by era and club state (NEW 2026-09-14).** Full design in `00_STATE/04_Discount_Heterogeneity_Sequence.md`. Recovers clubs' revealed rate of trade between near-dated and far-dated assets, which D15 deliberately leaves out of the model so the back-test can measure it. **Gated on two things:** the g/rho confound (new standing flag; sweep g at {3%, 5%, 7.6%} or revisit D11/D17), and Phase 3 in full, because the identifying variation is in the 654 pick trades and not in the 205 clean player-only ones. Deliverable is bounds and a ranking, not point estimates; club-specific rates are out of scope at roughly 59 trade-sides per club. Two prerequisites inside the sequence: a written bargaining restriction chosen before estimation, and a long-horizon projection check against Game Value at k=4..8, since the model's own error grows with the regressor of interest.
- 4d. Draft-pick-to-player linkage via the NHL Records API (`records.nhl.com/site/api/draft`; 13,152 picks 1963-2026, 94% carry an nhl playerId joining the PuckPedia spine ID-to-ID, zero name matching). **Approved 2026-07-03** for the prospect/draft pillars — a factual historical record, distinct from Bacon's locked valuation curve; feeds Phase 3.

**Player-model review — Stages 1-5 [ALL CLOSED 2026-07-28]**
- Stage 1: **CLOSED 2026-07-27** (all ten items; see the Stage 1 section above).
- Stages 2-5: **CLOSED 2026-07-28** (every numbered item across all four remaining stages; see the "Player Model Review — Stages 2-5" block in Resolved Decisions for the full item-by-item record — the price equation rebuilt (censored, position-interaction, no length term), the retention calibration's selection bias fixed, the draft curve rebuilt on the new rate, and all seven Stage 5 documentation items closed).
- **Verification gap — CLOSED 2026-09-09.** All Stage 1-5 changes now run locally and reproduced: the rebuilt draft curve (to the cent), the goalie spine (byte-identical), and the Stage 2 length-term null test (`term_premium_test.py`, decisive null confirmed — every spec constant reproduces, main-spec f = −0.0135 CI contains zero, value-side share 0.000). GV-raw robustness legs of the Stage 2 test are an optional extension, not run. See the DECISIONS.md verification-gap entry.
- **Regenerate the downstream spines — DONE 2026-09-09.** `contract_npv_spine.csv` (2,981 contracts) and `contract_npv_panel.csv` (6,939 rows) rebuilt on the desktop machine after the path migration; both are current. The Phase 4b circularity outputs are NOT keyed on contract-level NPV (v2.9 change-log correction) — they correlate skater trailing projections against the GV yardstick at player-season level and did not need regeneration.
- Review roadmap is now fully worked. Next substantive work reverts to the Work Queue's Phase 3b/4 items below (Elite Prospects pull, mid-season allocation application, standalone retention pricing, traded-pick pricing).

**Phase 6 — documentation**
- [x] Efficient-market null stated in Open Questions as a possible finding. **DONE 2026-07-28.** Written out in full: the null itself (the market prices all three asset classes correctly on average, so measured surplus differences are noise around zero with no systematic pattern by asset class, contract length, player age, or team competitive position), the conditions under which it holds (surplus ratios averaging 1.0 with no category deviation surviving correction for the number of categories tested), why a null result stays publishable (the contribution is the common surplus-dollar currency across three asset classes, which stands either way), and the power caveat (failing to reject is weaker evidence than rejecting, and the power analysis has not been re-run since Phase 3 opened).


**Review follow-ups (2026-09-09, not a queue reorder).** Assess the Rule B defence-cost slope mismatch and aging global self-inclusion described in `40_DOCS/Repository_Review_and_Doc_1_Edits.md`; review the proposed Doc 1 passages and the signed allocation rule. A change to the locked surplus-ratio statistic requires a deliberate revisit. No code or model changes made in this review.

**Doc 2/5 review completed (2026-09-10d):** Agreed corrections applied to supervisor copies; user read-through and visual pagination remain. Source-description follow-up: aging_split_sample.py advertises a fitted-profile comparison that main() does not implement. Its published 0/16 and 1/16 counts concern observed within-player deltas only. No new test or production change in this session. **[DROPPED 2026-09-28: the Docs 1-5 read-through and page-layout check is long overtaken (Thomas).]**

- **2026-09-10e Doc 2 formatting:** User-edited Downloads copy incorporated into Supervisor_Drafts with consistent fonts, heading hierarchy, and spacing. Text preserved exactly; core checks pass; visual pagination remains unverified. See `sessions/2026-09-10e.md`. **[DROPPED 2026-09-28: the Docs 1-5 read-through and page-layout check is long overtaken (Thomas).]**

- **2026-09-10f:** Supervisor Docs 3-5 edits complete; user read-through and visual pagination remain. Review the effect of terminal qualification probabilities restarting at one without signed-contract survival carried into control years. Existing QO timing and Rule B slope issues remain open. **[DROPPED 2026-09-28: the Docs 1-5 read-through and page-layout check is long overtaken (Thomas).]**

**Rebuild repair sequence (opened 2026-09-15b, after the independent review and the response to it).**
Agreed order, with the holdout item pulled forward at the reviewer's request. Items 1 and 2 are
done and demonstrated by `50_REBUILD/code/repair_checks.py`, which fails on the pre-repair code
and passes on the repaired tree. Each dollar figure in the candidate reports stays withdrawn
until items 3 to 5 land and the chain is refit.
1. **Units — DONE.** Per-82 rates now built from the raw total with D20 applied after the
   aggregation, so the season identity holds on all 17,050 played rows; games scored on the
   outcome season's own schedule.
2. **Guards — DONE.** Unfitted horizons refused, the fitted range named once, the harness
   validates the exact requested grid, the named-player runner requests the whole term.
3. **Holdout inventory and enforcement — DONE.** See `40_DOCS/model_evidence/Holdout_Inventory.md`.
   Forecast holdout intact; market holdout spent. **Decision owed:** what the market holdout
   should be, given that the obvious candidate has already been consumed. Three routes are set
   out in that file. The enforced boundary mirrors the forecast pages as a proposal, not a lock.
4. **Eligibility and the participation event — DONE 2026-09-15b.** Decision owed: games
   weighting of cameo rates versus a separate low-production state. Was: Move participation to the plan's
   one-game event, make the rate and games targets condition on the same event, keep returning
   players with an explicit stale-history tier, and define the age bands at the valuation date
   rather than the last observed season.
5. **Market dating and dollars — DONE 2026-09-15b.** Signing-date coverage verified independently at
   3,550 of 3,550, so no fallback rule is needed. Date each market fit at the signing date and assert the
   latest training signing precedes the valuation; signing-date coverage is confirmed at 3,550
   of 3,550 on the eligible sample, so no fallback rule is needed. Build the date-aware cap
   path with the announcement cutoff, 3% extrapolation and the discount schedule.
6. **The production adapter, and the corrections — DONE 2026-09-15b.** The false
   attribution appears in the reports, in model labels, and in executable log output, so a
   rerun regenerates it. The adapter is validated by agreement with production's individual
   forecast rows under the same settings, not by reproducing 24% on a different population.
7. **Refit and rerun the development comparisons — DONE 2026-09-15b.** Star residual is
   inverted, not fixed; young-player residual improved and still worst. Was:, then revisit the star and young-player
   residuals. The stress battery and the confirmatory work follow the refit.
**Coverage decision owed alongside item 4:** the fitted range is six seasons and real contracts
run longer. The guards refuse the gap rather than filling it, so pricing a seven- or eight-year
deal needs either fits extended to those horizons or a declared and tested extrapolation.

**Rebuild repair, second verification closed (2026-09-15b).** Named-player runner routed through
the repaired valuation path; extrapolation made endpoint-invariant; attachment horizon ceiling
removed with rejections recorded. Suite at 15. Still open and unchanged: predictive distributions
and interval coverage, subgroup reporting by horizon, the trade-date update, joint simulation,
control-year treatment, goalies, end-to-end dollar reconciliation, the full-chain leakage and
export-break tests, once-only ledger enforcement, the announced later cap ceilings, and the market
holdout policy.

- [DROPPED 2026-10-04, Thomas: belonged to xNPV 0, archived] **2026-09-14 aging-curve elite weighting — two scripts written, NEITHER RUN ON REAL DATA.** `25_TESTS/aging_comp_weight_audit.py` (read-only, seconds) and `25_TESTS/aging_elite_shrinkage_test.py` (nine arms on the bandwidth test's held-out design; sweeps `SHRINK_K`, the bandwidth scale, the untested joint cell, and a reliability-weighted lambda; reports signed bias by anchor-level band on the curve and season-total endpoints). Both need the PuckPedia birthdate export and so must run on the desktop machine. The audit's findings are in STANDING_FLAGS; the test decides the open question, which is the SIGN of the net elite bias, since the level shrinkage and the level-blind absolute aging deltas push opposite ways. Treat a winning arm as a lead to re-test on the historical-window mode, not a result: many arms, one evaluation set. Any change to the bandwidth rule or lambda is a deliberate revisit of a locked decision, on the coverage audit's terms.
- **2026-09-14 latent bug in `aging_bandwidth_test.py`**: it keys its input hashes with `Path.relative_to(ROOT)` on a path taken from `OUTPUT_DIR`, which raises if `OUTPUT_DIR` is ever set outside the repository. `aging_elite_shrinkage_test.py` carries the fix; port it if the bandwidth test is re-run off-repo.

