// pick_doc.js v1.0 -- builds "Valuing Draft Picks.docx" (40_DOCS/), the second of the four write-up chunks (WORK_QUEUE 0a).
//
// v1.0 (2026-11-26; Thomas: "Agreed, re-run those two and build it", on the outline agreed that day). Section 6 and
// Appendix C of "Valuing Players, Draft Picks, and Prospects" v5.0 (model_doc.js v5.0) made into a document of their own,
// built the way "Valuing Players" v1.2 is (25_TESTS/player_doc.js): no glossary, each term defined where it first appears,
// the NPV formula in full, the p-value defined as there, the choices table at the end of the step it belongs to, each
// limit said once, under the writing-style skill v2.0.
//   - Thomas's comments on v5.0's pick sections (his copy, commit 1026401): 81 (define a pick by what it is), 82-84 and 91
//     (subjects, no "And", "determined by"), 85 ("depending on"), 86 (the rights rule rewritten), 87 (negative NPV moved
//     to the choices table), 88 (the 200-game probability a separate one Bacon publishes), 89 ("NPV over club control",
//     not "career NPV", here and in the figure), 90 (the defenceman star value removed), 92 (the example pick's place in
//     its round). His two edits ("total value", "by points percentage") carried in.
//   - Figures: OUTPUT_DIR/model_doc/numbers.json (model_doc_figures.py v4.5, the pick curve as it runs) and
//     OUTPUT_DIR/pick_doc/numbers.json (pick_doc_figures.py v1.0: entry-level seasons at the term left and CBA Group 6
//     re-run on today's model, the deceased, the intercept's effect on traded picks, Bacon's implied star share, the
//     example pick's place); the choices table's other effects from pick_choices_current.csv.
//
// v1.1 (2026-11-27; Thomas: "pick doc is mostly fine. Take a look"). His edits to his copy of v1.0 (552a8b7) carried in;
// his comment on "arbitration WAR" answered by dropping the term, three places, keeping what is charged (his starting level
// rebuilt at that season). His "for Max Pacioretty, which originally belonged to Columbus" placed on the pick.
//
// v1.2 (2026-11-27; Thomas: "Agreed, do all of it", on an outside review): a sentence after Figure 1 on why clubs paid more
// than the value delivered; "compared with" in Table 2's note; two missing verbs; the entry-level length tied to each age;
// the rights rule's "it" named; "in the 2019 draft"; the p-value note as a test; the deceased's dates from player records.
//
// v1.3 (2026-11-27; Thomas: "Build it", the companion): unchanged text; a hook collects each titled table and
// figure for companion_doc.js, and the chunk is written only when this file is run.
//
// v1.4 (2026-11-29; Thomas: the combined thesis draft): the thesis hook: when thesis_doc.js requires this file, each string is renumbered for its chapter and each heading gets its thesis level and number (global.XNPV_THESIS); the paragraphs are exported as `kids`. Run on its own it writes
// the same document byte for byte (word/document.xml compared with the committed file).
//
// v1.5 (2026-12-15; Thomas: "apply all the edits that we've agreed to right now to this draft picks document", the decisions
// of 2026-12-15 in 40_DOCS/Valuing_Draft_Picks_Rewrite_Review.md): Table 2 (the other pricing choices) removed; end of club
// control, the one-season contract and the deceased kept as one sentence each, the rights bullet cut ("Cut it"); Table 3
// compares the shapes on R-squared and adjusted R-squared (pick_doc_figures.py v1.1), out-of-sample RMSE dropped; the
// limitations moved to where each choice is made (writing style v2.2, N2) or cut where the body already says them, and
// Section 5 is a conclusion; Appendix B, a glossary ("for now each document gets a glossary as an appendix").
//
// v1.6 (2026-12-15; Thomas: "All four", on the opening's four shortfalls): a paragraph laying out the three steps and a
// roadmap close the introduction; the unnumbered data section folded into the sections that use each source (Bacon's
// probabilities into Section 1, the draft records and salary data into Section 2, the trade ledger and standings into
// Section 4); citations as Author (year) with a reference list (Bacon (2026) is the 2026 edition of his draft guide,
// read 2026-12-15; CapFriendly's year is not established and is marked [ref needed]); the CBA spelled out at first use.
//
// v1.7 (2026-12-15; Thomas's notes on the opening): a draft pick defined in the first sentence; "this document" made "this
// section" and "Valuing Players" made "the player model" (the chunks become sections of one paper); no "same currency" or
// "one currency"; the steps reworded (the first by what it calculates, the third by how the traded pick's position is set).
//
// v1.8 (2026-12-15; Thomas: "Fold into the steps"): the roadmap paragraph removed; each step names its section, and one
// sentence names Sections 1 and 5.
//
// v1.9 (2026-12-15; Thomas: "All five", on Section 1): an opening sentence of the section's goal; the reason for the
// 2007-2015 skaters (careers of ten or more seasons, so who became a star is settled; pick_star_and_rights_checks.py); the
// cost of Bacon's probabilities (fitted on largely the same drafts) and its check (5.9% stars against the 5.3% implied)
// moved from Section 3 to where the choice is made; the zero-at-zero restriction given its reason here (the intercept's
// size and p-value); the definitions and the estimate in separate paragraphs.
//
// v1.10 (2026-12-15; Thomas's notes on Section 1): the inserted goal sentence removed (the next sentence does its job);
// Bacon not re-introduced (the paper introduces him earlier); "draft picks" for picks as assets; the star count said
// plainly, with the 200-game reading kept and given its reason (Bacon's definition is a rate; pick_star_and_rights_checks.py
// adds 200 NHL games), and the 2015 cut said to be for this count; the stars' shares tightened into two sentences; the
// star value's wider meaning said plainly; "intercept", not "fixed amount".
//
// v1.11 (2026-12-15): Thomas's four edits to his copy of v1.10 (ca8fac8) carried in verbatim ("the 5% of the players with
// the highest NPV"; the 200-game and 2015 sentences deleted; "at a given draft position"; a hyphen for the minus in the NPV
// formula); his note on the Bacon paragraph ("In order to determine the value of a given draft pick, we will use this
// thing", with why): the stars paragraph now comes first, the Bacon paragraph opens with what is used and why, and the
// 5.9%/5.3% check sits with his probabilities; "Move them": the intercept and the estimate leave Section 1, the first-pick
// example joins the star value in Section 3.
//
// v1.12 (2026-12-15; Thomas: "Add a short clause"): the star count says it also requires 200 NHL games, so the text matches
// the count (pick_star_and_rights_checks.py's NHLER_GP).
//
// v1.13 (2026-12-15; Thomas: "All five", on Section 2): the arbitration cost said plainly (the market price of the WAR
// forecast for him from his earlier seasons; pick_curve.market_war, xNPV 1's start at that season); the NPV sum's range
// (his draft season d to his final control season T) and the restatement explained, with Sissons's 2015-16 walked through;
// Table 1's note gives the seasons without an NHL game, the league-minimum floor and the arbitration label; "more than any
// other choice" dropped (Table 2 no longer shows it); a closing sentence leading into Section 3.
//
// v1.14 (2026-12-15; Thomas: "really not sure that the bullet points are doing anything here"; "the cost bullet is just
// spewing numbers"; "the first paragraph and the second paragraph too are really tough reads"): Section 2's opening, data
// paragraph and three rule bullets rewritten as short prose paragraphs; the cost rule without the CBA's age and games
// tables (the glossary keeps them). Thomas then edits the section by hand.
//
// v1.15 (2026-12-15): Thomas's hand edits to Section 2 (his copy, 37b2619) carried in, with the fourteen fixes he accepted
// ("Apply all"): the model's cost said as a share of what clubs paid (his "undershooting by 51%" read backwards); the NPV
// described as the model's value and cost restated at the cap, not what a player cost his team; "surplus value" and the
// first person out; the paragraph after the equation and the Figure 1 paragraph rewritten; the plan paragraph opening
// on Section 1; "First,"/"Second,"; "returned by the picks in those drafts"; one pronoun; the wrong reason for leaving out
// minor-league seasons cut; "a player's"; the Table 1 introduction; the repeated cost sentence cut.
//
// v1.16 (2026-12-15): Thomas's edits to his copy of v1.15 (f138742) carried in verbatim (the "what clubs went on to pay"
// sentence moved into the cost paragraph, "in the regression"; the cost subsection's heading and first paragraph deleted;
// his reason for leaving out minor-league seasons; "salary cap" in the paragraph after the equation). His notes: "cap"
// made "salary cap" throughout the text ("It should be 'salary cap' uniformly"); the NPV stated as a share of the salary
// cap, not in 2025-26 dollars ("I thought every player was going to be valued as a percentage of the salary cap"): the
// formula shows the discount at the salary cap's actual growth back to the draft season (his rule of 2026-10-19, the full
// form) and the share it reduces to, and the worked season, Table 1 and the captions say percent of the salary cap;
// Figure 1's paragraph names what it compares, now that the heading above it is gone.
//
// v1.17 (2026-12-15): Thomas's edits to his copy of v1.16 (477f967) carried in verbatim: an opening sentence for Section 1
// and for Section 2; the value paragraph deleted; "The CBA uses total professional games played to determine arbitration
// eligibility"; "before playing in the NHL"; the equation in its one-step form, sum of (V_s - C_s)/cap_s. The sentence after
// the equation that named the factor cap_d/cap_s reworded to match his equation. Figure 1 narrower (440 px) so it fits on
// the page with its paragraph (Thomas: "the white space should be fixed if possible").
//
// v1.18 (2026-12-15; Thomas: "All of them", on Section 3): an opening paragraph linking from Section 2; each shape written as
// its equation in Table 2; the fit of the shapes said honestly (the four best differ in the fourth decimal of adjusted
// R-squared; the adopted shape kept for one parameter and because log and its square turns upward); the restated table
// values cut; Table 3 walked term by term, with the expectation first and the reason the errors are not clustered by draft;
// the equal-star-value test named (a Wald test) and the trend regression written out; the look-ahead's direction; Table 4
// read; Figure 2 sized to close the gap before it.
//
// v1.19 (2026-12-15): Thomas's edits to his copy of v1.18 (5cd6d92) carried in verbatim: Section 3's opening, heading ("The
// slope of draft value"), shapes paragraphs, regression sentence, coefficient paragraph (the standard-error sentences cut),
// the build-up paragraph, the one-star-value paragraphs (the look-ahead and the 2015-16 sensitivity cut from the body),
// Table 4 without the sensitivity row; Section 4's opening (the trade ledger's sources cut), the round-average paragraph,
// the future-pick discount paragraph deleted, the example without "three places after the middle"; the conclusion as saved.
//
// v1.20 (2026-12-15; Thomas's answers): the conclusion cut, one closing line at the end of Section 4 ("Cut it, one closing
// line"); none of the three cut passages restored ("none"), so what still referred to them goes: Figure 3's caption no
// longer mentions the without-2015-16 line (model_doc_figures.py v4.8 drops it from the figure) and CapFriendly leaves the
// references; the plan paragraph no longer names Section 5; three fixes ("Fix all three"): the star value, not NPV over
// club control, rises 1.41% of the salary cap a draft; the regression predicts a player's NPV, not his performance; the
// stray characters opening the conclusion's second paragraph (cut with it).
//
// v1.21 (2026-12-15; Thomas: "reorder and apply your edits", on the review against N1 to N7 and Karl's comments): the pricing
// comes first (Section 1), so no NPV is quoted before it is defined; the spread of NPV, the stars, Bacon's star probability
// with its cost, the formula, the shapes and the regression follow (Section 2); one star value for every draft and the
// values at each position (Section 3); traded picks (Section 4). The "metric" sentences replaced by what the value is (the
// NPV of the player a pick brings) and what predicts it; a sentence on how a season's value is priced; the long paragraphs
// split; the regressions written as equations with a where sentence; the [16] share-of-the-draft-season wording corrected;
// Table 4 read and the hand-off to Section 4; Table 5's denominator; the running example in Section 2; points percentage
// explained; first person and the grammar slips rewritten.
//
// v1.22 (2026-12-15): Thomas's page-1 edits to v1.21 (336dd29) carried in verbatim, except "value" where the agreed terms
// replace it (Thomas: "Use these terms"): market price (a season's performance priced, V), cost (C), net value (V - C, one
// season), NPV (net values summed over club control), value or xNPV (a pick's). His deletion of the sentence on the six
// players who died is kept (Appendix A's own sentence still cites Table A1). Figure 1's legend: model_doc_figures.py v4.9.
//
// v1.23 (2026-12-15; Thomas: "do a full edit of the picks document"): his edits to v1.22 (e2c7470) carried in, with his seven
// comments answered: the two paragraphs on how NPV is spread merged ("very samey"); Figure 2 and Table 2 placed at their
// first mention ("best practice to include a figure or table as soon as it is first referenced"); the specification check
// reworded on his wording ("we have to find the specification that best describes it"); Table 2 as regression results of
// each specification ("a more traditional stata regression result"); the estimated star-value regression shown with its
// standard error, N and R-squared ("This should be the actual regression result"). The full edit: "specification"
// throughout for his "model forms" and "shapes"; net present value lower case; "it holds his rights"; "a draft pick's"; the
// six deceased back in the sample sentence; PuckPedia (2026) and CapWages (2026); "price line" for "price regression";
// "does not measure stars alone"; the first-pick values that Table 2 no longer shows moved into the text; "in fact" for the
// banned "actually"; first person rewritten.
//
// v1.24 (2026-12-15): the one-star-value decision back after the drift paragraph (v1.23's move of Figure 3 carried it
// ahead of the evidence).
//
// v1.25 (2026-12-15; Thomas: "Yes, build it", on his comment "Would it be useful to show this? Some kind of graph with a
// correlation?"): Figure 3, the chance of a 200-game career without becoming a star against the star probability
// (pick_regulars_figure.py v1.0); the sentence it supports corrected, since the two rise together only up to about pick 8.
//
// v1.26 (2026-12-15; Thomas: "Yes, carry it in", Gemini's edited draft Valuing_Draft_Picks_Tracked_Edits_v2.docx checked
// against the code): its 22 paragraphs carried in, with three fixes ("brief recall" is no CBA term; "more than 80% of the NPV of
// the skaters drafted from 2007 to 2015", not of all draft NPV; a conditional pick is valued as listed, ignoring the condition,
// traded_pick_values.py, so the error runs either way); its six comments answered: the 2007 start (WAR begins 2007-08), the
// goaltenders in the sample, the traded players' seasons, the 2017 draft's lost season, the 2007-2015 skater count, the six
// specifications written out, Table 2's highest R-squared values in bold, Table 3's observations and R-squared, the lottery
// and the conditional picks with their counts and direction. The round average's "simplicity" is kept (Thomas's decision).
//
// v1.27 (2026-12-15; Thomas: "fix the gap"): Table 1 may break across pages with its header repeated, and Figure 4 follows the
// drift paragraph; rendered through Word, every page but the last runs to at least 665 of 792 points.
//
// v1.28 (2026-12-16): Thomas's saved edits to v1.27 (commit 546c5a5) carried in verbatim: the new opening, the
// section openers that restate what is settled and name the next question, the Section 1 cost paragraphs as a
// limitation and two decisions, the specification results below Table 2, Figure 4 above the drift paragraph, the
// omissions after the round average; his cuts (the equations list, the OLS reasons, the 2017, traded and goaltender
// counts, the worked Sissons season, Table 5's accuracy figures, the round average's values at later positions).
// His 16 notes are not yet answered (session log 2026-12-16).
//
// v1.29 (2026-12-16; Thomas: "let's continue with my notes"): his notes 0 to 9, the opening and Section 1: "draft
// pick" for the asset throughout, "Xth overall" for a given position, "controlled his rights"; the roadmap's first and
// third steps reworded; Section 1's club-control paragraph set up (why those seasons count); market price as the value
// a player produces; the call-up paragraph rewritten; Table 1's caption cut; Figure 1 after the cost paragraph. With
// them, Section 1's repeats (the sources before the sample, one "observed through 2025-26", one "seasons played", one
// cap growth) and its closing bridge cut, and his opening's grammar fixed.
//
// v1.30 (2026-12-16): Thomas's saved edits to v1.29 (commit c6b2b16) carried in verbatim: "overall position" in the
// opening; the club-control paragraph rewritten, its traded-player sentence cut and its "Unlike a trade" sentence moved to
// open the sources paragraph; the call-up paragraph's cost sentence cut; the star count's 2015-and-skaters reason cut;
// Table 2's R-squared definitions cut from its caption.
//
// v1.31 (2026-12-16; Thomas: "fix points 1 through 3"): the club-control paragraph: "it holds" for a club; the
// granting clause reworded; "The model, therefore, attempts to match this structure" cut.
//
// v1.32 (2026-12-16; Thomas's notes 10 to 14 on Section 2): the data first, then the two kinds of specification (a curve
// in draft position, or the star probability, with Bacon and the star count as the reason for the second), the six
// specifications compared, the adopted formula and the star value read off specification (4) (no separate display of the
// estimated equation, note 13), the regulars against the new Figure 3 (both of Bacon's probabilities by draft position,
// pick_regulars_figure.py v1.1, notes 11 and 12), Table 3 without the 200-game column that repeated specification (6),
// and its two paragraphs merged (note 14). The first person, the closing bridge, the star probability defined twice and
// Bacon introduced twice are gone; the robust standard error is explained at Table 2, where it first appears.
//
// v1.33 (2026-12-16): Thomas's saved edits to v1.32 (commit dcdacab) carried in verbatim: the specification paragraph's
// opening, "continuously", the star value's standard error out of the sentence, Table 3's terms reworded, and the
// paragraph below Table 3 cut to the draft intercepts.
//
// v1.34 (2026-12-16; Thomas: "split it, bring back monotonicity"): Figure 2 is the average NPV by draft position
// alone (no star probability before it is introduced); a new Figure 3, the averages with specifications (1), (2) and (4),
// follows the paragraph that cites it after Table 2 (both from pick_npv_figures.py); "monotonically" restored.
//
// v1.35 (2026-12-16; Section 3, no notes from Thomas; reviewed against N1 to N7): the rejected equality across drafts
// now gets its reason (a draft's own star value is known only years after its draft picks are traded, as with the draft
// intercepts), the trend gets the direction of its possible error (it would understate the 2018 to 2025 drafts' draft
// picks), and Table 4's paragraph no longer repeats the first overall value.
//
// v1.36 (2026-12-16; Thomas: "fold it into Section 2"): Section 3 removed. The per-draft star values, their Wald test
// and their figure are gone (a draft's own depth cannot be known on the trade date, the draft intercepts' argument); the
// trend stays as one paragraph at the end of Section 2's star-value subsection, with why a forecastable drift matters (every
// traded draft pick is from a later draft than the estimation sample); Table 4 closes Section 2; traded draft picks are
// Section 3. Figures 1 to 4.
//
// v1.37 (2026-12-16; Thomas's note 15 and Section 3's review): Section 2's closing bridge cut and its job moved into
// Section 3's opening hand-off; the window of traded draft picks given its reason (the trades the study evaluates); the
// standings sentence that stood alone now sits in a paragraph on the standings rule, with why points percentage is used.
//
// v1.38 (2026-12-16; Thomas: "Steps in the flow chart should match the steps in the document", 0 Method Flow.pdf): four
// sections, one per box of the chart's draft-pick column (drafted players' NPV over club control; the star value; a traded
// draft pick's draft position; draft pick xNPV), titled after them; the roadmap gives the four steps; the xNPV formula, the
// first overall worked number, Table 4 and the Montreal example move into Section 4.
//
// v1.39 (2026-12-16): Thomas's saved edits to v1.38 (commit 749c33d) carried in verbatim (Section 2 titled "The
// Regression"; the round average's reason; the deceased-players appendix deleted, so the glossary is Appendix A), and six
// editing notes he passed on: the opening sentence, "in fact" cut, an Oxford comma, "the value of", "club" for "team"
// throughout Section 3, and Figure 1 redrawn with draft-position labels (pick_npv_figures.py v1.1).
//
// v1.40 (2026-12-16): Thomas's saved edits to v1.39 (commit 71c0964) carried in verbatim: "After players," in the
// opening; the roadmap's second step without "with no intercept" and the star value's definition; Section 1's first step
// "while playing in the NHL"; the regulars paragraph and its figure deleted (Thomas: unnecessary, and pre-empting an
// argument; Karl: remove such passages unless necessary). regulars.json is no longer read.
//
// v1.41 (2026-12-16; Thomas: "Define it there"): the roadmap's second step again names the star value, so the fourth
// step does not use it undefined.
//
// v1.42 (2026-12-16; Thomas: "Apply them all"): Thomas's saved copy (commit b6e693c: Sydney Ambury's edits to the first
// half, taken in by him, and his own changes) carried in, with the fixes he agreed: the roadmap's steps named again
// ("First (Section 1)", sections do not act, writing-style v2.4) and the star value defined in it again; his example
// sentence given its verb; "the club that held his rights" (the NPV counts every season of club control); the cost of
// including 2017 (draft_window_count.csv); Bacon (2026a) on 2007-08; "before" for "prior to"; "a forward with"; "as well"
// when the two 83.4% shares round alike. The second half on v2.4: long sentences split; "distinguished by R-squared";
// the two lowest R-squared values named; the highest star probability beside "extrapolation"; "the star probability" for
// "Bacon's curve"; NHL (2026) on the draft-position correlations; [ref needed] on the draft-order rules and the lottery;
// the References with Bacon (2026a) and (2026b) and the CBA.
// v1.43 (2026-12-16): Thomas's saved edits to v1.42 (commit after 79b6ce4) carried in verbatim, four slips fixed and
// reported: "would later became", "(Puckpedia, 2026)" without its comma, "go onto", and "therefore" after "Because".
// v1.44 (2026-12-17): Thomas's saved edits to v1.43 (commit e1c4432) carried in verbatim (the arbitration gap folded into the
// Figure 1 paragraph; the development choices as two sentences; the specification list to Table 2; Table 2's headers named
// by draft position; the extrapolation sentence cut; the drift check in one paragraph; the round average for the cases it
// serves; Table 5's examples cut); "Excluding those drafts" given its comma and Table 2's third header put in order. His three
// comments (the star definition, Table 3, the lottery paragraph) are not acted on here.
//
// v1.45 (2026-12-21): Thomas's saved edits since v1.44 (commits 99806e3, ebe7823, ec1b0d6) carried in verbatim: "an amateur
// player"; the value sentence of Section 1's opening; the market price regression for the price line (Section 1 and the
// glossary); "playoff results" and "assigned a draft position" in Section 3's opening. A scratch build matches his saved copy
// paragraph for paragraph. Karl's comments of 2026-12-20 are not acted on here (the roadmap goes to the main file as tracked
// changes first).
//
// v1.46 (2026-12-21): the roadmap as Thomas accepted it (commit f9fca4f), for Karl's comments of 2026-12-20 ("those";
// why each step is needed): his rewrite with the six fixes he accepted; the section numbers left out of the steps (Thomas:
// "Yes, keep them out").
//
// v1.52 (2026-12-21): Section 4 signed off (Thomas: "Signed off"; his copy 74fd4b4): the first overall pick's worked number
// at four digits so it multiplies out as printed (0.7475 x 19.15% = 14.31%; 0.748 gave 14.32%); "an xNPV" in the closing
// sentence; Section 3's lottery clause without the repeated "of the first round". No look-ahead sentence (Thomas: "Leave it
// out"). Every section signed off on Karl's round of 2026-12-20.
//
// v1.51 (2026-12-21): Section 3 signed off (Thomas: "Signed off"; his copy 4534523), for Karl's comments: the opening in
// two paragraphs, how draft order is set (NHL, 2025; Kimelman, 2026; ESPN, 2026; his wording of the lottery clause) and why a
// traded draft pick is an uncertain position within a round; "only a moderate predictor"; the conditions cited to
// PuckPedia; three references added.
//
// v1.50 (2026-12-21): Section 2 signed off (Thomas: "Signed off"; his copy fb8edd6). The review's four fixes: the opening
// without "This section examines"; the 2007-2015 drafts' reason (his placement, the paragraph's last sentence); Table 3's
// introduction in three sentences; the trend in the star value and its cost.
//
// v1.49 (2026-12-21): Section 2 as Thomas accepted it (commit 87ccf56), for Karl's comments: "no more than eleven" (text
// and Figure 2's caption); the specifications paragraph (a measure of draft position; the regression converts Bacon's
// probability into NPV through the star value; no intercept, so zero at zero; what (5) and (6) test); a worked number for the
// star value (10%); the stability sentence. Karl's circularity comment is answered in a reply, not here.
//
// v1.48 (2026-12-21): Section 1 signed off (Thomas: "section 1 is signed off"). The four Section 1 review fixes (his copy
// 61c3f90: the market value's term and floor given their reasons, the qualifying-offer sentence, Figure 1's caption) and the
// cost/value pass as he accepted them: "net value" for a season's market value less cost; "modelled cost" and "charged"
// throughout; Figure 1's title; "valued" for "priced"; NPV for Section 2's realized values; xNPV in Section 4 and Table 5;
// the glossary's market value without "the value of".
//
// v1.47 (2026-12-21): Section 1 as Thomas accepted and edited it (commit 0f129ec), for Karl's comments of 2026-12-20: the
// Figure 1 paragraph in his words (the two components of NPV; why the model's cost is highest at the top of the draft, its
// season counts computed below; the qualifying-offer gap as the reason the model may overstate); a season outside the NHL
// zero in both value and cost; "As an example" and the Montreal pick in the Sissons paragraph. "Market price" renamed
// "market value" throughout (Thomas: "rename the term to market value"), the market value regression included.
//
// Run:  NODE_PATH=<folder with docx> node 25_TESTS/pick_doc.js   (DOC_OUT=<file> to write elsewhere; LINT_OUT=<file.md>)

const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, WidthType, AlignmentType, HeadingLevel,
  BorderStyle, ShadingType, Footer, PageNumber, Math: OMath, MathRun, MathSuperScript, MathSubScript,
  MathFraction, MathSum, MathRoundBrackets,
} = require("docx");

// v1.53 (2026-12-23): the corrected model's figures (2012-13 on its 48-game schedule); the star value trend's paragraph reworded,
// since the rise no longer rests on the 2015 and 2016 drafts alone (without them 1.12% a draft, p = 0.0505). Awaiting Thomas.
const VERSION = "pick_doc.js v1.53";
const ROOT = path.resolve(__dirname, "..");
const FIG = path.join(ROOT, "30_OUTPUT", "model_doc");
const N = JSON.parse(fs.readFileSync(path.join(FIG, "numbers.json"), "utf8"));
const N3 = JSON.parse(fs.readFileSync(path.join(ROOT, "30_OUTPUT", "pick_doc", "numbers.json"), "utf8"));
// v1.25: the regulars figure and its numbers (25_TESTS/pick_regulars_figure.py, from Bacon's probabilities in SOURCE_DIR)
if (!/^pick_doc_figures\.py v1\.([1-9]|\d\d)/.test(String(N3.script))) throw new Error(`pick_doc numbers from ${N3.script}`);
if (!/^model_doc_figures\.py v4\.([5-9]|\d\d)/.test(String(N.script))) throw new Error(`model_doc numbers from ${N.script}`);
const OUTFILE = process.env.DOC_OUT || path.join(ROOT, "40_DOCS", "Valuing Draft Picks.docx");
const TEXT = [];
// the thesis hook (thesis_doc.js v1.0): when the combined thesis draft requires this file it first sets
// global.XNPV_THESIS, which renumbers each string for its chapter and sets each heading's level and number. Unset (this
// file run on its own, or required by companion_doc.js), every string and heading is exactly as before.
const TH = global.XNPV_THESIS || null;
const XT = (s) => (TH ? TH.text(s) : s);
const HL = (lvl, text) => (TH ? TH.heading(lvl, text) : { level: lvl === 1 ? HeadingLevel.HEADING_1 : HeadingLevel.HEADING_2, text });

// ---- formatting helpers (as model_doc.js v5.0) ---------------------------------------------------------------------------
const FONT = "Calibri";
const fx = (x, d) => Number(x).toFixed(d);
const f0 = (x) => fx(x, 0), f1 = (x) => fx(x, 1), f2 = (x) => fx(x, 2), f3 = (x) => fx(x, 3), f4 = (x) => fx(x, 4);
const comma = (x) => Number(x).toLocaleString("en-US");
const shareOf = (x, capM, d = 2) => `${x < 0 ? "-" : ""}${fx(Math.abs(100 * x / capM), d)}%`;
const pfmt = (p) => (p === null || p === undefined || Number.isNaN(p) ? "–" : (p < 0.001 ? "<0.001" : p >= 0.0495 && p < 0.0505 + 1e-9 ? f4(p) : f3(p)));
// a p-value that rounds to 0.050 is printed to four decimals, so the reader sees its side of the 5% line (2026-12-23)
const near5 = (p) => p >= 0.0495 && p < 0.0505 + 1e-9;
const pq = (p) => (p < 0.0005 ? "p < 0.001" : `p = ${p < 0.01 || near5(p) ? f4(p) : f3(p)}`);
const pr = (p) => (p < 0.0005 ? "<0.001" : (p < 0.01 ? f4(p) : f3(p)));
const z = (x, d) => (Math.abs(x) < 0.5 * 10 ** -d ? (0).toFixed(d) : Number(x).toFixed(d));
const pct = (x, d = 1) => `${fx(100 * x, d)}%`;
const cc = (t, d = 3, scale = 1) => (t ? `${z(t.b * scale, d)} (${t.se === null || Math.abs(t.se) < 1e-12 ? "–" : fx(t.se * scale, d)})\n[${t.se === null || Math.abs(t.se) < 1e-12 ? "–" : pfmt(t.p)}]` : "");
const listAnd = (xs) => (xs.length < 3 ? xs.join(" and ") : `${xs.slice(0, -1).join(", ")}, and ${xs[xs.length - 1]}`);

function runs(text, base = {}) {
  text = XT(text);
  const out = [];
  const re = /(\*\*[^*]+\*\*|(?<![A-Za-z0-9])\*[^*\s][^*]*\*|_\{[^}]+\}|\^\{[^}]+\})/g;
  let last = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...base }));
    const t = m[0];
    if (t.startsWith("_{") || t.startsWith("^{")) out.push(new TextRun({ text: t.slice(2, -1), font: FONT, ...base, [t[0] === "_" ? "subScript" : "superScript"]: true }));
    else out.push(new TextRun({ text: t.replace(/\*/g, ""), font: FONT, ...base, bold: t.startsWith("**") || base.bold, italics: !t.startsWith("**") }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), font: FONT, ...base }));
  return out;
}
const P = (text) => { TEXT.push(text); return new Paragraph({ children: runs(text), spacing: { before: 60, after: 120, line: 276 } }); };
const H1 = (text) => { const h = HL(1, text); TEXT.push(`## ${h.text}`); const p = new Paragraph({ heading: h.level, keepNext: true, children: [new TextRun({ text: h.text, font: FONT })], spacing: { before: 280, after: 120 } }); p.__h1 = text; return p; };
const H2 = (text) => { const h = HL(2, text); TEXT.push(`### ${h.text}`); return new Paragraph({ heading: h.level, keepNext: true, children: [new TextRun({ text: h.text, font: FONT })], spacing: { before: 200, after: 80 } }); };
const CAPTION_ = (text) => { TEXT.push(text); return new Paragraph({ spacing: { before: 40, after: 220 }, children: runs(text, { size: 18, color: "52514E" }) }); };
const TITLE = (text) => new Paragraph({ spacing: { before: 180, after: 60 }, keepNext: true, children: runs(text, { size: 20, bold: true }) });
const BULLET = (text) => { TEXT.push(`- ${text}`); return new Paragraph({ numbering: { reference: "bullets", level: 0 }, children: runs(text), spacing: { before: 20, after: 60, line: 276 } }); };

function mathKids(pieces) {
  const L = (x) => (Array.isArray(x) && !["_", "^", "/", "sum", "()"].includes(x[0]) ? x : [x]);
  return pieces.map((x) => {
    if (!Array.isArray(x)) return new MathRun(x);
    if (x[0] === "^") return new MathSuperScript({ children: mathKids(L(x[1])), superScript: mathKids(L(x[2])) });
    if (x[0] === "_") return new MathSubScript({ children: mathKids(L(x[1])), subScript: mathKids(L(x[2])) });
    if (x[0] === "/") return new MathFraction({ numerator: mathKids(x[1]), denominator: mathKids(x[2]) });
    if (x[0] === "sum") return new MathSum({ children: mathKids(x[2]), subScript: mathKids(L(x[1])), ...(x[3] ? { superScript: mathKids(L(x[3])) } : {}) });
    if (x[0] === "()") return new MathRoundBrackets({ children: mathKids(x[1]) });
    throw new Error(`EQ piece ${x[0]}`);
  });
}
function mathText(pieces) {
  const L = (x) => (Array.isArray(x) && !["_", "^", "/", "sum", "()"].includes(x[0]) ? x : [x]);
  return pieces.map((x) => {
    if (!Array.isArray(x)) return x;
    if (x[0] === "^") return `${mathText(L(x[1]))}^${mathText(L(x[2]))}`;
    if (x[0] === "_") return `${mathText(L(x[1]))}_${mathText(L(x[2]))}`;
    if (x[0] === "/") return `(${mathText(x[1])}) / (${mathText(x[2])})`;
    if (x[0] === "sum") return `Σ_${mathText(L(x[1]))}${x[3] ? "^" + mathText(L(x[3])) : ""} ${mathText(x[2])}`;
    return `(${mathText(x[1])})`;
  }).join("");
}
function EQ(pieces) {
  TEXT.push(mathText(pieces));
  return new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 100, after: 140 }, children: [new OMath({ children: mathKids(pieces) })] });
}
const SUB = (b, i) => ["_", b, i];
const DISC = (i) => [["^", "1.03", i]];

// tables and figures numbered from one list each
const TABS = ["sissons", "shapes", "nested", "methods", "pickvals"];   // v1.38: the draft-position rule (Section 3) before the values (Section 4)
const APPX = {};   // v1.39: the deceased-players appendix deleted (Thomas)
const FIGS = ["pickcost", "picks", "fits"];
const tn = (k) => { if (APPX[k]) return APPX[k]; const i = TABS.indexOf(k); if (i < 0) throw new Error(`table ${k}`); return String(i + 1); };
const T = (k) => `Table ${tn(k)}`;
const F = (k) => { const i = FIGS.indexOf(k); if (i < 0) throw new Error(`figure ${k}`); return `Figure ${i + 1}`; };
const TT = (k, title) => tag(TITLE(`${T(k)}. ${title}`), "start");
function FIGURE_(key, file, title, caption, width = 600) {
  const b = fs.readFileSync(path.join(FIG, file));
  const w = b.readUInt32BE(16), h = b.readUInt32BE(20);
  return [TITLE(`${F(key)}. ${title}`), new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true,
    children: [new ImageRun({ type: "png", data: b, transformation: { width, height: Math.round(width * h / w) } })] }), CAPTION(caption)];
}
const border = { style: BorderStyle.SINGLE, size: 4, color: "C9C8C3" };
const borders = { top: border, bottom: border, left: border, right: border };
function TABLE_(header, rows, widths, numeric = [], bold = new Set(), size = 17, keep = true) {
  const tot = widths.reduce((a, b) => a + b, 0);
  if (tot > 9660) throw new Error(`table too wide: ${tot}`);
  rows.forEach((r) => { if (r.length !== header.length) throw new Error(`row of ${r.length} cells under ${header.length} headers: ${r[0]}`); });
  const cell = (text, i, j, head, kp) => new TableCell({
    borders, width: { size: widths[i], type: WidthType.DXA },
    shading: head ? { fill: "EFEEEA", type: ShadingType.CLEAR, color: "auto" } : undefined,
    margins: { top: 40, bottom: 40, left: 70, right: 70 },
    children: String(text).split("\n").map((line) => new Paragraph({ keepNext: kp,
      alignment: numeric.includes(i) ? AlignmentType.RIGHT : AlignmentType.LEFT,
      children: runs(line, { size, bold: !!head || bold.has(`${j},${i}`) }) })),
  });
  return new Table({ width: { size: tot, type: WidthType.DXA }, columnWidths: widths,
    rows: [new TableRow({ tableHeader: true, children: header.map((t, i) => cell(t, i, -1, true, true)) }),
      ...rows.map((r, j) => new TableRow({ cantSplit: true, children: r.map((t, i) => cell(t, i, j, false, keep && j < rows.length - 1)) }))] });
}
// the lowest number in each listed column, at the precision shown; each tie bold
function bestKeys(rows, cols, dp = 4) {
  const keys = new Set();
  cols.forEach((c) => {
    const vals = rows.map((r) => { const v = parseFloat(String(r[c]).replace(/[^0-9.-]/g, "")); return Number.isFinite(v) ? Number(v.toFixed(dp)) : null; });
    const ok = vals.filter((v) => v !== null);
    if (!ok.length) return;
    const best = Math.min(...ok);
    vals.forEach((v, j) => { if (v === best) keys.add(`${j},${c}`); });
  });
  return keys;
}

// the highest number in each listed column, at the precision shown; each tie bold
function topKeys(rows, cols, dp = 4) {
  const keys = new Set();
  cols.forEach((c) => {
    const vals = rows.map((r) => { const v = parseFloat(String(r[c]).replace(/[^0-9.-]/g, "")); return Number.isFinite(v) ? Number(v.toFixed(dp)) : null; });
    const ok = vals.filter((v) => v !== null);
    if (!ok.length) return;
    const best = Math.max(...ok);
    vals.forEach((v, j) => { if (v === best) keys.add(`${j},${c}`); });
  });
  return keys;
}

// ---- numbers -------------------------------------------------------------------------------------------------------------
const H = N.heavy;
const CAP = H.cap, CAP25 = CAP["2025"], CAP25M = CAP25 / 1e6;
const money = (x) => shareOf(x, CAP25M);                 // x in $M at the 2025-26 cap
const mil = (x) => `${shareOf(x, CAP25M)} of the salary cap`;
const K25 = 100 / CAP25M;                                 // $M at the 2025-26 cap -> percent of it
const PK = N.picks, SH = PK.shapes, STAR = SH["star probability (adopted)"].terms.p_star;
const PS = PK.p_star, LIN = PK.persistence, TPK = PK.trade_pick, PT = PK.point;
const shp = (nm) => { if (!SH[nm]) throw new Error(`shape ${nm}`); return SH[nm]; };
// R-squared on one centred formula for every shape (pick_doc_figures.py v1.1): 1 - n * rmse_in^2 / TSS; adjusted R-squared
// counts every parameter, the intercept included
const DC = N3.deceased;
const SF = N3.shape_fit;
if (SF.n !== PK.n) throw new Error("the shapes' rows are not the pick model's");
const r2 = (sh) => 1 - SF.n * sh.rmse_in ** 2 / SF.tss_M2;
const ar2 = (sh) => 1 - (1 - r2(sh)) * (SF.n - 1) / (SF.n - sh.params);
if (Math.abs(N3.deceased.out_M - STAR.b) > 1e-9) throw new Error("pick_doc numbers are not on this pick curve");

// the companion hook (vv1.3): each table and figure is tagged as it is made; add() collects a titled table or figure
// with its caption, for companion_doc.js ("Figures and Regression Results")
const tag = (x, t) => { x.__cap = t; return x; };
const CAPTION = (text) => tag(CAPTION_(text), "body");
const FIGURE = (...a) => { const r = FIGURE_(...a); tag(r[0], "start"); r.slice(1).forEach((x) => tag(x, "body")); return r; };
const TABLE = (...a) => tag(TABLE_(...a), "body");
const COMPANION = [];
let capOn = false;
const kids = [];
const add = (...xs) => xs.flat().forEach((x) => {
  kids.push(x);
  if (x && x.__cap === "start") capOn = true;
  else if (!(x && x.__cap === "body")) capOn = false;
  if (capOn) COMPANION.push(x);
});
add(tag(new Paragraph({ spacing: { after: 40 }, children: [new TextRun({ text: "Valuing Draft Picks", bold: true, size: 40, font: FONT })] }), "title"));

// =====================================================================================================================
// OPENING (v1.21: the plan follows the new order; Thomas: "reorder and apply your edits")
// =====================================================================================================================
add(P("After players, the second asset class to value is draft picks. A draft pick is a club's right to select an amateur player in a given round of the NHL draft and to hold exclusive rights to him for a defined period (NHL and NHLPA, 2013). Its value is derived from the expected performance of the player selected, net of his expected cost. However, when a draft pick is traded, the identity of that player is unknown, and the draft pick’s overall position is often unknown as well. Therefore, evaluating trades that involve draft picks requires a valuation method that accounts for this uncertainty."));
add(P("Draft picks are valued using the same approach applied to players under contract. Each draft pick is assigned an expected net present value (xNPV), expressed as a share of the salary cap. A draft pick's xNPV is estimated in four steps using the outcomes of past draft picks. First, the value each draft pick from 2007 to 2017 delivered is measured. Each draft pick made in that time period is linked to its corresponding player, and that player's net present value (NPV) is calculated over the seasons in which his club controlled his rights. Second, those NPVs are used to estimate the expected NPV of each draft position. Small samples make the average NPV fluctuate sharply between adjacent draft positions. NPV is, therefore, regressed on the probability that a player selected at a draft position becomes a star, a player among the league's best by career WAR per 82 games (Bacon, 2026b). The coefficient on that probability, referred to as the star value, is what a draft pick would be worth at a star probability of 100%. Third, each traded draft pick is assigned a draft position. This must be modelled because draft order depends on regular-season standings and playoff results, which are often unknown on the trade date. Because a trade can only be judged on what was known when it was made, the position is set using only the information available on the trade date. Fourth, each traded draft pick's xNPV is calculated as the product of the star value and the star probability of its assigned draft position."));
add(P(`To illustrate, the 2019 second-round draft pick acquired by the Montreal Canadiens from the Vegas Golden Knights on September 10, 2018 (PuckPedia, 2026) is used as an example. The draft pick originally belonged to the Columbus Blue Jackets. Its overall position was not yet known, but it later became the ${TPK.actual_slot}th overall draft pick in the 2019 draft (NHL, 2026).`));

// =====================================================================================================================
// 1. DRAFTED PLAYERS' NPV OVER CLUB CONTROL (the pricing, first: every later number rests on it)
// =====================================================================================================================
add(H1("1. Drafted Players' NPV over Club Control"));
add(P("Because a draft pick is a claim on a future player, its expected value must be inferred from what earlier selections at the same draft position delivered. For each drafted player, the net value he provides each season is measured as the market value of his performance less his cost."));
add(P("An NHL club only receives value from a drafted player while it holds his rights, so the calculation is limited to those seasons. Under the NHL’s Collective Bargaining Agreement (CBA; NHL and NHLPA, 2013), a club may retain a drafted player’s rights until he is eligible to become an unrestricted free agent. A player becomes eligible at age 27 or after seven seasons of 40 or more NHL games (CBA Section 10.1)."));
add(P("Draft picks are taken from the NHL's draft records (NHL, 2026). Player performance is measured using Bacon's (2026a) WAR. Entry-level contract signing dates and cap hits are obtained from two public salary-cap databases: PuckPedia (2026) and CapWages (2026)."));
// v1.42: the clubs' control periods past 2025-26 (draft_window_count.csv, 25_TESTS/draft_window_count.py)
const DWC = fs.readFileSync(path.join(ROOT, "30_OUTPUT", "draft_window_count.csv"), "utf8").trim().split(/\r?\n/).map((l) => l.split(","));
const DWH = DWC[0], dwi = (c) => DWH.indexOf(c);
const DW17 = DWC.slice(1).filter((r) => r[dwi("draftYear")] === "2017"), DW17past = DW17.filter((r) => r[dwi("past_g3")] === "True").length;
if (DWC.slice(1).some((r) => Number(r[dwi("draftYear")]) < 2017 && r[dwi("past_g3")] === "True")) throw new Error("a control period before the 2017 draft runs past 2025-26");
add(P(`Because club control unfolds over roughly nine seasons, measuring a draft pick's realized value completely requires drafts whose club control can be observed in full. The sample includes players selected in the 2007 through 2017 drafts. The sample starts with the 2007 draft because Bacon’s WAR is available only from the 2007-08 season onward (Bacon, 2026a). It ends with 2017 because the 2017 draft is the last whose club control is observed almost in full by 2025-26. Every club control period from the 2007 to 2016 drafts ends by then, while ${DW17past} of the ${DW17.length} from the 2017 draft run one season past it, so their final season is not observed. A total of ${comma(PK.n + DC.n)} players were drafted over this period. ${DC.n === 6 ? "Six" : DC.n} players who died before the end of their club control period were excluded, leaving an estimation sample of ${comma(PK.n)} drafted players.`));
add(P("The value a drafted player produces in a season is measured by the market value of the WAR he delivered that season. This value is derived from the player model's market value regression, which estimates what clubs pay for a season of WAR. It is calculated at one year of term, so that it includes no premium for contract length, and with a floor at the league minimum salary, which is the least any NHL player is paid. Because the seasons have been played, his delivered WAR is valued, rather than a forecast of it."));
add(P("The amounts clubs subsequently paid drafted players are not used as the cost in calculating NPV, because those contracts were negotiated years after the draft and many also cover unrestricted free agency seasons. Instead, as with control seasons in the player model, a player's cost is determined by his bargaining rights. His cost is first set at the entry-level maximum for his draft class, for up to three seasons depending on his age at signing. Each season thereafter is charged at a one-year qualifying offer until he is eligible for salary arbitration. From that point, his cost is the higher of his qualifying offer and the market value of his forecasted WAR."));
if (!PK.first_round.every((g) => g.cost_actual > g.value)) throw new Error("what clubs paid is not above the value delivered in every first-round group");
// v1.47: NHL seasons within club control, first-round skaters of Figure 1's sample (pick_curve_players.csv nhl_seasons, the
// route and goaltender filters of model_doc_figures.py), averaged for draft positions 1-10 and 16-32
const SEAS = (() => {
  const rows = fs.readFileSync(path.join(ROOT, "30_OUTPUT", "pick_curve_players.csv"), "utf8").trim().split(/\r?\n/).map((l) => l.split(","));
  const hd = rows.shift(); const c = (k) => hd.indexOf(k);
  if (rows.some((r) => r.length !== hd.length)) throw new Error("pick_curve_players.csv: a row with a comma in a field");
  const ok = new Set(["same team", "traded first", "signed by the drafting club"]);
  const kept = rows.filter((r) => ok.has(r[c("route")]) && +r[c("nhl_seasons")] > 0 && r[c("is_goalie")] !== "True" && +r[c("pick")] <= 32);
  const avg = (lo, hi) => { const g = kept.filter((r) => +r[c("pick")] >= lo && +r[c("pick")] <= hi); return g.reduce((a, r) => a + +r[c("nhl_seasons")], 0) / g.length; };
  const n = [[1, 10], [16, 32]].map(([lo, hi]) => kept.filter((r) => +r[c("pick")] >= lo && +r[c("pick")] <= hi).length);
  if (n[0] !== PK.first_round[0].n || n[1] !== PK.first_round[2].n) throw new Error(`Figure 1's groups: ${n} players, not the figure's`);
  return [avg(1, 10).toFixed(1), avg(16, 32).toFixed(1)];
})();
add(P(`${F("pickcost")} compares the two components of NPV for first-round draft picks, the market value of the performance they delivered and their modelled cost, with the average total clubs paid them. The modelled cost is highest near the top of the draft because those players played more NHL seasons within club control (${SEAS[0]} on average for draft positions 1 to 10, compared with ${SEAS[1]} for 16 to 32), and more of those seasons were charged at arbitration. In actuality, clubs paid more than the modelled cost mostly because many of these players signed long-term contracts that cover unrestricted seasons and carry a term premium, while the model charges each controlled season as a one-year contract. In addition, gaps in the data prevent salary arbitration eligibility from being fully modelled. The CBA’s arbitration eligibility rules count all professional games, but the data record only NHL games, so some players become eligible later in the model than in practice. Because some players are charged their qualifying offer in seasons when arbitration would have cost more, the model may overstate the value of draft picks.`));
const FIG1_W = 560;   // v1.36: wider, so page 3 fills before Figure 2 (rendered); v1.17 narrowed it to fit with its paragraph
add(FIGURE("pickcost", "../pick_doc/fig_pick_cost.png", "Market value of performance, modelled cost, and the total clubs paid, first-round draft picks",
  `Average per first-round skater who played in the NHL for the club that drafted him (2007-2017 drafts), over the seasons his club held his rights, as a percentage of each season's salary cap: the market value of the performance he delivered, his modelled cost, and the total clubs paid him (each season's cap hit; PuckPedia from 2018-19, CapWages before).`, FIG1_W));
add(P("Most players spend seasons competing in junior, college, or European leagues before they are prepared for the NHL, and many play only a partial season upon entering the league. Two additional modelling choices reflect this development path. First, a season outside the NHL counts as zero in both market value and cost, because the club receives no NHL performance from the player and a minor-league salary does not count against the salary cap. Second, a season of fewer than 10 NHL games counts in proportion to its games out of 82, since a player called up for a few games counts against the cap only for his days on the roster."));
add(P("Each season's market value and cost are in that season's dollars, stated as a share of that season's salary cap, and the shares are summed as follows:"));
const VC = ["()", [SUB("V", "s"), " - ", SUB("C", "s")]];
add(EQ(["NPV = ", ["sum", "s = d", [["/", [VC], [SUB("cap", "s")]]], "T"]]));
add(P("Here d is the player’s draft season, T is his final season within club control, V_{s} and C_{s} are season s's market value and cost expressed in that season's dollars, and cap_{s} is the season's salary cap. Dividing each season by its own salary cap does two things: it states the season as a share of the salary cap, and it discounts the season at the rate the salary cap grew, in place of the player model's assumed 3% annual discount rate. The result is a net present value rather than an expected one."));
const WS = PT.seasons.find((x) => x.season === 2015);
if (!WS || !WS.elc || !CAP["2015"]) throw new Error("the worked season (Sissons, 2015-16)");
const inS = (x) => x * CAP["2015"] / CAP25;               // $M at the 2025-26 cap -> 2015-16 dollars
const played_ = PT.seasons.filter((x) => x.gp > 0);
const NUMW = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"];
add(P(`As an example, ${T("sissons")} applies these rules to ${PT.name}, who was selected ${PT.pick}th overall in ${PT.draft} (NHL, 2026), the same draft position that the 2019 second-round draft pick acquired by Montreal later became. He played ${NUMW[played_.length] || played_.length} NHL seasons within club control, with a total NPV of ${mil(PT.surplus)} over that period.`));
add(TT("sissons", `${PT.name} (${PT.draft}, #${PT.pick}), from his draft to the end of club control`));
add(TABLE(["Season", "NHL games", "Season WAR", "Contract charged", "Market value", "Cost", "Net value"],
  [...PT.seasons.map((x) => [`${x.season}-${String(x.season + 1).slice(2)}`, String(x.gp), x.gp > 0 ? f2(x.war82) : "", x.gp <= 0 ? "Not in the NHL" : (x.elc ? "Entry-level" : (x.arb ? `Arbitration (${f2(x.arb_war)} WAR)` : "Qualifying offer")), f2(x.value * K25), f2(x.cost * K25), f2(x.surplus * K25)]),
   ["Total", "", "", "", f2(PT.seasons.reduce((a, x) => a + x.value, 0) * K25), f2(PT.seasons.reduce((a, x) => a + x.cost, 0) * K25), `**${f2(PT.surplus * K25)}**`]],
  [1500, 1100, 1200, 2400, 1100, 1100, 1240], [1, 2, 4, 5, 6], new Set(), 16, false));   // v1.27: may break across pages, header repeated (closes the page-2 gap)
const shown = new Set(PT.seasons.map((x) => x.season));
const absent = []; for (let y = PT.draft; y < PT.window_end; y++) if (!shown.has(y)) absent.push(`${y}-${String(y + 1).slice(2)}`);
const floored = PT.seasons.filter((x) => x.gp > 0 && x.war82 < 0).map((x) => `${x.season}-${String(x.season + 1).slice(2)}`);
add(CAPTION(`Percent of each season's salary cap. He played no NHL game in ${listAnd(absent)}, which ${absent.length === 1 ? "is" : "are"} not shown. In ${listAnd(floored)} his WAR was below zero, so the league minimum salary sets the market value. Arbitration (WAR shown): the season is charged the market value of the WAR forecast for him that season, because it exceeds the qualifying offer. Season WAR in the shortened 2019-20 and 2020-21 seasons is scaled to 82 games.`));


// =====================================================================================================================
// 2. THE STAR VALUE (the pattern, then the measure, then the regression)
// =====================================================================================================================
add(H1("2. The Regression"));
// v1.32 (Thomas's notes 10 to 14): the data first, then the two kinds of specification, the comparison, the adopted
// formula, the regulars, and the tests of added terms
add(P("With each player drafted from 2007 to 2017 linked to his draft position and his NPV over club control, the next step is to determine how that NPV declines with draft position. The distribution of NPV across drafted players and draft positions is examined first. Two types of specifications for this decline are then compared, the adopted specification is estimated, and its stability across draft years is assessed."));
add(P(`The functional form of the regression must reflect the data, and NPV is distributed unevenly. Most of it is generated by the few players who went on to become stars. Of the ${comma(PK.n)} players drafted from 2007 to 2017, ${comma(PK.routes["never played"])} played no NHL game while their club held their rights, and the 5% of the players with the highest NPV over club control accounted for ${pct(PK.top5.share, 0)} of the total NPV. The average NPV declines steeply over the first ten draft positions and is nearly flat after the first round (${F("picks")}). Because no more than eleven players were selected at each position and outcomes are heavily skewed, raw position averages fluctuate sharply between adjacent draft positions. Estimating a smooth relationship across draft positions is, therefore, necessary to separate the underlying decline in NPV from small-sample noise.`));
const FIG2_W = 620;   // v1.32: full width, so the text before Table 2 fills page 4 (checked by rendering)
add(FIGURE("picks", "../pick_doc/fig_pick_npv.png", "Average NPV over club control by draft position",
  "The average NPV over club control of the players selected at each draft position (eleven at most draft positions), 2007-2017 drafts. Percent of the salary cap.", FIG2_W));
add(P("Two types of specifications can describe this decline. The first fits a curve directly to draft position. The second represents each draft position by its probability of producing a star, because stars deliver most of the NPV."));
const sameShare = pct(PK.stars.share_surplus) === pct(PK.stars.top10_share_surplus);   // v1.42: the two shares round alike
add(P(`Bacon (2026b) defines a star as a forward with a career WAR per 82 games of at least 1.8, or a defenceman with at least 1.23. Of the ${comma(PK.stars.skaters)} skaters drafted from 2007 to 2015, ${PK.stars.stars} (${pct(PK.stars.share_players)}) met Bacon's criteria for a star and played at least 200 NHL games. These players accounted for ${pct(PK.stars.share_surplus)} of the NPV generated by the draft picks in those drafts. Among players selected in the first ten draft positions, the ${pct(PK.stars.top10_share_players)} who became stars represented ${pct(PK.stars.top10_share_surplus)} of that group’s NPV${sameShare ? " as well" : ""}. The 2007 to 2015 drafts are used here because their players have had at least ten seasons since the draft, long enough to settle who became a star.`));
add(P(`The probability that a draft position produces a star is referred to as its star probability, which comes from Bacon's draft model (Bacon, 2026b). This model uses logistic regression on draft position to estimate two probabilities for each position: (1) the player becomes a star and (2) the player plays 200 NHL games. Using the same source for these probabilities and for WAR (Bacon, 2026a, 2026b) maintains a consistent definition of performance across players and draft picks. However, a limitation of this decision is that Bacon’s probabilities are estimated using largely the same drafts as the NPVs in this study, so their agreement with these NPVs does not constitute independent confirmation. As a check, his probabilities imply that ${pct(N3.bacon_implied)} of the skaters drafted from 2007 to 2015 would become stars, which is close to the ${pct(PK.stars.share_players)} observed in the data.`));

add(H2("Comparing specifications"));
const ADO = shp("star probability (adopted)");
const LSQ = shp("log of draft position and its square");
const stLog2 = LSQ, sN = shp("star and NHL-player probabilities");
const a4 = (x) => Number(x.toFixed(4));
const SPECS = ["straight line in draft position", "log of draft position", "log of draft position and its square", "star probability (adopted)", "star probability and its square", "star and NHL-player probabilities"];
SPECS.forEach((k) => { if (k !== "star probability (adopted)" && !(a4(ar2(shp(k))) < a4(ar2(ADO)))) throw new Error(`specification ${k}: adjusted R-squared not below the adopted one's`); });
const BEST4 = SPECS.slice(2).map((k) => ar2(shp(k)));
if (Math.max(...BEST4) - Math.min(...BEST4) >= 0.001) throw new Error("the four best specifications no longer agree to the fourth decimal");
if (!(ar2(shp(SPECS[0])) < Math.min(...BEST4) - 0.01 && ar2(shp(SPECS[1])) < Math.min(...BEST4) - 0.01)) throw new Error("the straight line and the logarithm no longer fit clearly worse");
add(P(`To determine which measure of draft position best describes the decline in NPV, six specifications were compared, three in draft position and three in Bacon's star probability (${T("shapes")}). Bacon's model gives each draft position's star probability, but not what that probability is worth in NPV. Regressing NPV on the star probability provides that conversion through its coefficient, the star value. Because a draft pick's NPV is attributed to its chance of producing a star, the three specifications in star probability have no intercept. The fitted NPV of a draft position is then the star value times its star probability, which is zero for a draft position with no chance of producing a star. Specifications (5) and (6) test whether the star probability alone is enough, by adding its square or Bacon's probability of a 200-game career. Each specification was estimated by ordinary least squares (OLS) on all ${comma(PK.n)} drafted players, with robust standard errors.`));
add(TT("shapes", "Six specifications of NPV across draft positions"));
// the highest R-squared and adjusted R-squared, every tie at four decimals, in bold (rows 8 and 9)
const T2BOLD = new Set();
[[8, (k) => r2(shp(k))], [9, (k) => ar2(shp(k))]].forEach(([row, fn]) => { const v = SPECS.map((k) => a4(fn(k))); const m = Math.max(...v); v.forEach((x, j) => { if (x === m) T2BOLD.add(`${row},${j + 1}`); }); });
const tc = (k, term, d) => { const t = shp(k).terms[term]; return t ? cc(t, d, K25) : ""; };
add(TABLE(["", "(1) Straight line in draft position", "(2) Logarithm of draft position", "(3) Logarithm of draft position and its square", "(4) Star probability (adopted)", "(5) Star probability and its square", "(6) Star and 200-game probabilities"],
  [["Intercept", ...SPECS.map((k) => tc(k, "intercept", 2))],
   ["Draft position", ...SPECS.map((k) => tc(k, "pick", 4))],
   ["ln(draft position)", ...SPECS.map((k) => tc(k, "log_pick", 2))],
   ["ln(draft position)^{2}", ...SPECS.map((k) => tc(k, "log_pick_sq", 2))],
   ["Star probability", ...SPECS.map((k) => tc(k, "p_star", 2))],
   ["Star probability^{2}", ...SPECS.map((k) => tc(k, "p_star_sq", 2))],
   ["200-game probability", ...SPECS.map((k) => tc(k, "p_nhler", 2))],
   ["Observations", ...SPECS.map(() => comma(PK.n))],
   ["R-squared", ...SPECS.map((k) => f4(r2(shp(k))))],
   ["Adjusted R-squared", ...SPECS.map((k) => f4(ar2(shp(k))))]],
  [1900, 1290, 1290, 1290, 1290, 1290, 1290], [1, 2, 3, 4, 5, 6], T2BOLD, 15));
add(CAPTION(`Ordinary least squares (OLS) on ${comma(PK.n)} drafted players, 2007-2017; the dependent variable is NPV over club control, in percent of the salary cap. Coefficient (heteroskedasticity-robust standard error, which allows the variance of the residuals to differ across players) [two-sided p-value]. Specifications (4) to (6) have no intercept.`));
add(P(`Every specification explains a small share of the variation, at most ${pct(Math.max(...SPECS.map((k) => r2(shp(k)))), 1)}. Most of the variation lies in which specific players selected at the same position in the sample become stars, which no measure of draft position can predict. The straight line and the logarithm of draft position have the lowest R-squared values, ${f3(r2(shp(SPECS[0])))} and ${f3(r2(shp(SPECS[1])))}. Also, both value the first overall draft pick far below what first overall draft picks returned (${money(shp(SPECS[0]).at["1"])} and ${mil(shp(SPECS[1]).at["1"])} respectively, versus ${money(PK.avg_at["1"])} on average). The logarithm with its square matches the top of the draft more closely, but it turns upward after draft position ${stLog2.first_rise}, which implies that the 200th overall draft pick is worth more than the 137th. ${F("fits")} shows the fitted values of specifications (1), (2), and (4) on ${F("picks")}'s averages.`));
add(FIGURE("fits", "../pick_doc/fig_pick_fits.png", "The fitted specifications against the average NPV by draft position",
  `The averages of ${F("picks")} with the fitted values of specifications (1), (2), and (4) of ${T("shapes")}. Percent of the salary cap.`, 440));   // v1.42: narrower, so it fits under Table 2's paragraph
add(P(`The remaining three specifications based on star probability cannot be distinguished by R-squared, as their adjusted R-squared values differ only in the fourth decimal. Adding the square of the star probability, or Bacon's separate probability of a 200-game NHL career, to the star probability adds nothing statistically significant (p = ${f3(shp("star probability and its square").terms.p_star_sq.p)} and ${f3(sN.terms.p_nhler.p)}). The star probability alone is, therefore, kept because it requires only a single parameter and declines monotonically across all draft positions.`));

add(H2("The estimated star value"));
const EXP50 = N3.example;
add(P(`With the star probability adopted, the star value is its coefficient in specification (4), ${mil(STAR.b)}. It is what a draft pick would be worth at a star probability of 100%. A draft position with a star probability of 10%, for example, has a fitted NPV of ${mil(STAR.b * 0.1)}.`));
const DI = PK.draft_intercepts, diVals = Object.values(DI.values);
const sI = shp("star probability and an intercept"), sP = shp("star probability, draft position and an intercept");
const moveMax = Math.max(...[sI.terms.p_star.b, DI.star.b, sP.terms.p_star.b].map((b) => Math.abs(b - STAR.b)));
add(P(`${T("nested")} adds three terms in turn to test whether the star probability misses anything about a draft pick's NPV. An intercept would give every draft pick a fixed amount whatever its chance of a star. A different intercept for each draft would let deep and shallow drafts differ in level. Draft position itself would capture any decline in NPV that the star probability misses. If the star probability captures how NPV varies across draft picks, each added term should be close to zero.`));
add(TT("nested", "The star value, with each term added"));
add(TABLE(["Term", "Adopted", "+ an intercept", "+ an intercept\nfor each draft", "+ draft position\nand an intercept"],
  [["Star probability (the star value)", cc(STAR, 2, K25), cc(sI.terms.p_star, 2, K25), cc(DI.star, 2, K25), cc(sP.terms.p_star, 2, K25)],
   ["Intercept", "", cc(sI.terms.intercept, 3, K25), `11, ${money(Math.min(...diVals))} to ${money(Math.max(...diVals))}\njointly zero: ${pq(DI.joint_zero.p)}`, cc(sP.terms.intercept, 3, K25)],
   ["Draft position", "", "", "", cc(sP.terms.pick, 4, K25)],
   ["Observations", ...[0, 1, 2, 3].map(() => comma(PK.n))],
   ["R-squared", f4(r2(ADO)), f4(r2(sI)), f4(r2({ rmse_in: DI.rmse_in, params: 12 })), f4(r2(sP))]],
  [2600, 1700, 1700, 1700, 1700], [1, 2, 3, 4], new Set(), 16));
add(CAPTION(`Ordinary least squares (OLS) on ${comma(PK.n)} drafted players, 2007-2017; NPV over club control in percent of the salary cap. Coefficient (heteroskedasticity-robust standard error) [two-sided p-value]. The adopted column is specification (4) of ${T("shapes")}.`));
add(P(`Of the three added terms, only the intercepts for each draft are statistically significant at the 5% level (jointly ${pq(DI.joint_zero.p)}). The draft intercepts run from ${mil(Math.min(...diVals))} in the weakest draft to ${mil(Math.max(...diVals))} in the best. They are left out because a draft pick traded before its draft has no intercept of its own and would have to be valued at the average across drafts.`));

const TYR = N3.traded_draft_years;
if (!TYR || TYR.lo !== 2018) throw new Error("the drafts of the traded draft picks (pick_doc_figures.py v1.4)");
add(P(`Finally, the star value is tested for stability across drafts. A drift in the star value over time would misprice every traded draft pick in the same direction. Such a drift could arise if, for example, clubs improved at drafting over the decade. A linear trend in the star value gives a rise of ${mil(PK.trend.all.b)} per draft (${pq(PK.trend.all.p)}). Excluding the 2015 and 2016 drafts, the two with the highest star values, the trend is ${mil(PK.trend.without_2015_2016.b)} and narrowly misses statistical significance at the 5% level (${pq(PK.trend.without_2015_2016.p)}). One star value is, nevertheless, used for every draft. The traded draft picks belong to later drafts than those in the sample, so applying the trend would require assuming that the rise continued. If it did, a single star value understates the value of those draft picks.`));
// GUARD (2026-12-23): the paragraph says the trend without 2015-16 only just misses 5%, and that those two drafts have the highest star values
{ const tw = PK.trend.without_2015_2016.p, top2 = [...PK.per_draft].sort((a, b) => b.star - a.star).slice(0, 2).map((d) => d.draft).sort().join();
  if (!(tw >= 0.05 && tw < 0.06) || top2 !== "2015,2016" || !(PK.trend.all.p < 0.05)) throw new Error(`star value trend: p ${tw}, highest drafts ${top2}: rewrite the paragraph`); }
// =====================================================================================================================
// 3. A TRADED DRAFT PICK'S DRAFT POSITION
// =====================================================================================================================
add(H1("3. A Traded Draft Pick's Draft Position"));
const M_ = PK.traded.methods;
const nRound = M_["round average (before the season's first game)"] + M_["round average (a later draft)"];
if (M_["actual slot (traded during the draft)"] + M_["slot on the trade date"] + nRound !== PK.traded.n) throw new Error("traded pick methods do not add up");
add(P(`With the star value estimated, the next step is to assign a draft position to each traded draft pick. A draft pick is a selection in a given round, and its position within that round depends on how the club that originally held it finishes the season. Clubs that miss the playoffs select first in each round, in reverse order of regular-season points, except in the first round, where a lottery reassigns the first two or three selections (NHL, 2025). Clubs that make the playoffs follow, broadly in reverse order of regular-season points, with the clubs that reach the conference finals and the Stanley Cup Final selecting last (Kimelman, 2026). Later rounds follow that same order without the lottery (ESPN, 2026).`));
add(P(`Because the standings and playoff results are often unknown on the trade date, a traded draft pick is a position within a round that is still uncertain when it changes hands. It must, therefore, be assigned a draft position using only the information available when the trade occurred. Across the ${comma(PK.traded.n)} draft picks traded from July 2017 to March 2022 (PuckPedia, 2026), each draft pick's draft position is determined in one of three ways depending on when the trade took place (${T("methods")}).`));
add(TT("methods", "How a traded draft pick's draft position is determined"));
add(TABLE(["When the draft pick was traded", "Draft picks", "Draft position used"],
  [["During its own draft", comma(M_["actual slot (traded during the draft)"]), "Its actual draft position"],
   ["For the coming draft, once that season's regular season had started", comma(M_["slot on the trade date"]), "The draft position implied by the original club's standings on the trade date, ranked by points percentage"],
   ["Before that season started, or for a later draft", comma(nRound), "The average star probability of its round"]],
  [3200, 900, 5500], [1], new Set(), 16, false));
add(CAPTION(`The ${comma(PK.traded.n)} draft picks traded from July 2017 to March 2022.`));
add(P("A draft pick traded once its season's regular season has started is given the draft position implied by its original club's place in the standings on the trade date. Clubs are ranked by points percentage, points earned divided by points available, because on any given date clubs have played different numbers of games. The standings on each trade date are computed from the NHL's game results (NHL, 2026)."));
add(P(`For draft picks traded before the season starts or for a later draft, the round average is used because a club's draft position is only a moderate predictor of its position year over year. Across the 2005 to 2026 drafts (NHL, 2026), a club's own first-round position has a correlation of ${f2(LIN.corr1)} with its position in the next draft and ${f2(LIN.corr2)} with its position two drafts later. However, draft position is not purely random from year to year. Rebuilding clubs may be expected to have more valuable draft picks than clubs expected to contend for the Stanley Cup, so the round average loses some information. The round average is kept for its simplicity.`));
add(P("Three features of draft-order determination are left out of this assignment: the draft lottery, the reordering of playoff clubs by their playoff results, and the conditions attached to some traded draft picks (PuckPedia, 2026). Leaving out the lottery overstates the value of the worst clubs' draft picks and understates that of the clubs just above them. A conditional draft pick is valued as the draft pick listed in the trade, ignoring its condition."));

// =====================================================================================================================
// 4. DRAFT PICK xNPV (the flow chart's last box: the star value times the star probability assigned)
// =====================================================================================================================
add(H1("4. Draft Pick xNPV"));
add(P("With each traded draft pick assigned a draft position, its xNPV is the star value times its star probability:"));
add(EQ(["draft pick xNPV = star value × star probability"]));
const PSK = ["1", "2", "5", "10", "13", "20", "32", "50", "64", "100", "150", "200"];
if (!(STAR.b * PS["50"] * K25 < 1)) throw new Error("the 50th pick is no longer under 1% of the salary cap");
add(P(`At the star value of ${mil(STAR.b)}, the first overall draft pick, with a star probability of ${pct(PS["1"], 2)}, is worth ${PS["1"].toFixed(4)} × ${money(STAR.b)} = ${mil(STAR.b * PS["1"])}. ${T("pickvals")} gives the xNPV at selected draft positions.`));
add(TT("pickvals", "The xNPV of a draft pick at selected draft positions"));
add(TABLE(["Draft position", ...PSK],
  [["Star probability", ...PSK.map((k) => pct(PS[k]))], ["xNPV", ...PSK.map((k) => f2(STAR.b * PS[k] * K25))]],
  [1680, ...PSK.map(() => 663)], PSK.map((_, i) => i + 1), new Set(), 15));
add(CAPTION("xNPV: the star value times the star probability, in percent of the salary cap."));

const EX = N3.example;
add(P(`The 2019 second-round draft pick Montreal received was traded before the 2018-19 season began, so it is given the average star probability over round 2's draft positions. That average, ${pct(TPK.star_chance, 2)}, is the star probability of about the ${EX.pick_nearest_avg}th overall draft pick, worth ${mil(TPK.value)}. The draft pick would later become the ${TPK.actual_slot}th overall draft pick. At that position its star probability is ${pct(EX.p_at_50, 2)} and its xNPV is ${mil(EX.value_at_50_M)}.`));
if (TPK.actual_slot - EX.middle !== 3) throw new Error("the example pick's place in its round");
add(P("Every traded draft pick now has an xNPV, as a share of the salary cap, on the same scale as players under contract."));

add(H1("References"));
["Bacon, P. (2026a). WAR methodology. HockeyStats.com. https://hockeystats.com/methodology/war",
 "Bacon, P. (2026b). NHL prospect projection explainer. HockeyStats.com. https://hockeystats.com/draft/guide",
 "CapWages (2026). NHL salary cap and contract database. https://capwages.com",
 "ESPN (2026). How does the NHL draft lottery work? What you need to know. https://www.espn.com/nhl/story/_/id/37555787",
 "Kimelman, A. (2026). 2026 NHL Draft order set through 1st 27 picks. NHL.com. https://www.nhl.com/news/topic/nhl-draft/2026-nhl-draft-1st-round-set-through-pick-no-27",
 "NHL (2025). 2025 NHL Draft Lottery information guide. https://media.nhl.com/site/asset/public/ext/2024-25/2025DraftLotteryGuide.pdf",
 "NHL (2026). NHL Records: draft history; game results. https://records.nhl.com",
 "NHL and NHLPA (2013). Collective Bargaining Agreement between the National Hockey League and the National Hockey League Players' Association.",
 "PuckPedia (2026). NHL contracts and trades. https://puckpedia.com"].forEach((r) => add(P(r)));

// =====================================================================================================================
// APPENDIX
// =====================================================================================================================
add(H1("Appendix A. Glossary"));
[["Arbitration eligibility", "The point from which a player whose contract has expired may take his salary to arbitration. Under CBA Section 12.1(a) it comes after 4, 3, 2, or 1 seasons of 10 or more NHL games for a signing age of 20 or under, 21, 22 to 23, or 24 or older."],
 ["CBA", "The Collective Bargaining Agreement between the NHL and the NHL Players' Association, which sets the rules for contracts, free agency, and the salary cap."],
 ["Club control", "The seasons from a player's draft until he can become an unrestricted free agent, during which the club that drafted him holds his rights."],
 ["Draft position", "A draft pick's overall place in the draft order, 1 for the first overall draft pick."],
 ["Entry-level contract", "The first NHL contract a drafted player signs, at no more than the entry-level maximum for his draft class, for three, two, or one seasons by his age at signing."],
 ["Expected net present value (xNPV)", "An asset's value at a valuation date, as a share of the salary cap. For a draft pick, the star value times the star probability."],
 ["Market value", "What clubs pay for a season of performance, given by the player model's market value regression at one year of term and floored at the league minimum salary."],
 ["Net present value (NPV) over club control", "The sum of a drafted player's season market values less their costs over the seasons his club controlled his rights, each as a share of that season's salary cap."],
 ["Net value", "One season's market value less its cost."],
 ["Market value regression", "The regression that gives the market value of a season's performance, as a share of the salary cap per win of WAR and per year of term, estimated in the player model."],
 ["Qualifying offer", "The offer a club makes to keep the rights to a player whose contract has expired before he can become an unrestricted free agent; each such season is charged a one-year qualifying offer."],
 ["Star", "A player whose career WAR per 82 games is at least 1.8 for a forward or 1.23 for a defenceman, Bacon's definition."],
 ["Star probability", "Bacon's probability that a player drafted at a given draft position becomes a star."],
 ["Star value", "The value of a draft pick per unit of star probability, estimated by regressing drafted players' NPV over club control on the star probability, with no intercept."],
 ["Unrestricted free agent", "A player free to sign with any club."],
 ["Wins above replacement (WAR)", "Patrick Bacon's measure of the wins a player adds compared with a replacement-level player, the performance measure used throughout (Bacon, 2026a)."]]
  .forEach(([t, d]) => add(P(`**${t}.** ${d}`)));

// ---- every table and figure is referred to in the text before or at it --------------------------------------------
const body = TEXT.join("\n");
for (const k of [...TABS, ...Object.keys(APPX)]) if (!body.includes(`${T(k)}`)) throw new Error(`${T(k)} is never referred to`);
for (const k of FIGS) if (!body.includes(`${F(k)}`)) throw new Error(`${F(k)} is never referred to`);

const doc = new Document({
  creator: "Thomas Mihaljevic", title: "Valuing Draft Picks",
  styles: { default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 28, bold: true, font: FONT, color: "1F1E1C" }, paragraph: { spacing: { before: 280, after: 120 }, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 23, bold: true, font: FONT, color: "2F6DB5" }, paragraph: { spacing: { before: 200, after: 80 }, outlineLevel: 1 } }] },
  numbering: { config: [{ reference: "bullets", levels: [{ level: 0, format: "bullet", text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1300, bottom: 1300, left: 1300, right: 1300 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "8A8984", font: FONT })] })] }) },
    children: kids }],
});
module.exports = { VERSION, title: "Valuing Draft Picks", blocks: COMPANION, kids,
  n: new Set([...TABS, ...Object.keys(APPX)]).size + (typeof FIGS === "undefined" ? 0 : FIGS.length) };
// THE GUARD AGAINST WRITING OVER THOMAS'S EDITS (v1.10, 2026-12-15): a rebuild ran in the same command as the status check
// and wrote over his saved notes, which had no other copy. The builder now records the hash of each file it writes
// (30_OUTPUT/pick_doc/last_build.sha256) and refuses to write when the file on disk is not the one it last wrote, or, with
// no record, not the committed version. Save his copy first (git add + commit as his), carry his edits in, then rebuild.
const crypto = require("crypto");
const LAST = path.join(ROOT, "30_OUTPUT", "pick_doc", "last_build.sha256");
const sha = (b) => crypto.createHash("sha256").update(b).digest("hex");
function guardOverwrite() {
  if (process.env.DOC_OUT || !fs.existsSync(OUTFILE)) return;
  const now = sha(fs.readFileSync(OUTFILE));
  let ok;
  if (fs.existsSync(LAST)) ok = fs.readFileSync(LAST, "utf8").trim() === now;
  else {
    const cp = require("child_process");
    const rel = path.relative(ROOT, OUTFILE).split(path.sep).join("/");
    const head = cp.spawnSync("git", ["show", `HEAD:${rel}`], { cwd: ROOT, maxBuffer: 1 << 28 });
    ok = head.status === 0 && sha(head.stdout) === now;
  }
  if (!ok) { console.error(`REFUSED: ${OUTFILE} has changed since the last build (Thomas's edits?). Commit his copy, carry his edits into this builder, then delete ${LAST} or rebuild from a clean file.`); process.exit(1); }
}
if (require.main === module) guardOverwrite();
if (require.main === module) Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(OUTFILE, buf);
  if (!process.env.DOC_OUT) { fs.mkdirSync(path.dirname(LAST), { recursive: true }); fs.writeFileSync(LAST, sha(buf)); }
  if (process.env.LINT_OUT) fs.writeFileSync(process.env.LINT_OUT, TEXT.join("\n\n"), "utf8");
  console.log(`${VERSION} wrote ${OUTFILE} (${(buf.length / 1024).toFixed(0)} KB, ${TEXT.join(" ").split(/\s+/).length} words)`);
  // the banned-pattern check (25_TESTS/doc_check.py) on the file just written; each hit to 30_OUTPUT/doc_check/
  const chkDir = path.join(ROOT, "30_OUTPUT", "doc_check");
  fs.mkdirSync(chkDir, { recursive: true });
  const chkOut = path.join(chkDir, path.basename(OUTFILE).replace(/\.docx$/i, ".txt"));
  const chk = require("child_process").spawnSync(process.env.PYTHON || "python",
    [path.join(__dirname, "doc_check.py"), "--quiet", "--out", chkOut, OUTFILE],
    { stdio: "inherit", env: Object.assign({}, process.env, { PYTHONIOENCODING: "utf-8" }) });
  if (chk.error || chk.status !== 0) console.log(`doc_check did not run: ${chk.error ? chk.error.message : "exit " + chk.status}`);
});
