# Valuing Draft Picks: where it falls short of the writing rules

For Thomas, 2026-12-15. This review covers the copy Karl was sent: `40_DOCS/Valuing Draft Picks.docx`, unchanged since
commit 0bf181d (2026-11-26) and the same file that went into `xNPV_for_Karl.zip`. It checks each section against the seven
non-negotiable rules of the writing style (v2.1, N1 to N7), against Karl's 45 comments on "Valuing Players" where the
same problem appears here, and against today's strategy note (full tables for the adopted model's build-up; variables
outside the model acknowledged briefly; Game Value cut back. "Valuing Draft Picks" never mentions Game Value, so the third
point does not apply). Each item gives the passage by its opening words, the rule and the part of it the passage fails,
and what a fix needs. You draft the fixes. Nothing in the document or its builder (`25_TESTS/pick_doc.js`) has been changed.

The rules in one line each: N1, lead the reader (goal first, roadmap, the procedure outlined before its parts, a
conclusion); N2, every choice with what, why, cost, how it was set, and its check; N3, every regression set up, shown,
and walked through column by column; N4, the sample built step by step with counts; N5, identification argued in words;
N6, linked prose, one point per paragraph, rounded figures; N7, the expectation and the raw pattern before the regression.

## Decisions before drafting (yours, not wording)

1. **Out-of-sample RMSE as the test between shapes.** Table 3 and the paragraph "The adopted shape has the lowest
   out-of-sample RMSE" choose the shape entirely by out-of-sample RMSE. Karl wrote twice on "Valuing Players" that this is
   not standard in economics: "Scrap this approach and use standard econometric approaches", or, if you keep it, justify
   it against the standard ones. The same question has been open since 2026-12-14 for the price line. The standard route
   here: for the nested additions (the square of the star probability, the 200-game probability), the t- or F-test on the
   added term, which Table 4 already reports (p = 0.672 for the 200-game probability); for the non-nested shapes (straight
   line, log, log and its square, star probability), AIC and BIC on the same 2,316 players. The AIC and BIC figures are
   not computed yet. This desktop's pick data date from 2026-10-23, too old to use, so they have to be run on the laptop.
   Decide: replace, keep beside the standard tests, or keep with a justification.
2. **What to do with Table 2 ("Other choices in pricing a drafted player").** Eleven choices sit in table cells, which
   cannot carry N2's five parts in sentences, and several are choices about things not in the model, which the strategy
   note says to acknowledge briefly. A split that follows the size of each effect: the choices that move the star value a
   lot get a paragraph each in Section 2 where they arise (term at one year, +30% if entry-level seasons were priced at the
   term left; negative NPV counted, +8.5% if floored at zero; goaltenders pooled; pricing before the regression, which is
   a method choice and belongs in Section 3). The small ones (call-ups 5.6%, slides 0.18%, the deceased, Group 6 0.52%,
   2017's final season) go to an appendix table or one sentence each.
3. **The limitations section.** Karl on "Valuing Players": "I would talk about these as they come up, not all here at the
   end." Four of the six limitations repeat text already in the body (cost of control, the round average, goaltenders,
   and in part the later drafts). Moving each into its section leaves the document without an ending, and N1 asks for a
   conclusion in its place.
4. **The reason for the round average.** "The round average is kept for its simplicity" follows evidence that a
   top-five team's next first-round pick was worth 5.76% of the cap and a 25th-or-later team's 2.63%, compared with the
   round average of 3.96%. Simplicity alone is a weak reason next to that gap (N2, why). Either the text gives a better
   reason or a rule that uses the team's current position is tested.
5. **A glossary.** You told Karl one "can add" for "Valuing Players". If it is added, the pick terms join it: club
   control, entry-level contract, qualifying offer, arbitration eligibility, star probability, star value.

## Decided (Thomas, 2026-12-15)

These replace the five decisions above, which stay as they were put to you.

1. **Table 3.** Out-of-sample RMSE is dropped. The table reports each shape's R-squared and adjusted R-squared, and the text
   gives the F-test (or t-test) on each added term. R-squared is computed by one formula for every shape,
   1 - (residual sum of squares / total sum of squares around the mean), because Stata's R-squared for a regression
   without an intercept (the adopted shape) is uncentred and cannot be compared with the others. Adjusted R-squared counts
   every parameter, the intercept included: 1 - (1 - R-squared)(n - 1)/(n - k). Thomas's point on AIC and BIC: where two
   shapes have the same number of parameters on the same sample, AIC, BIC, the log likelihood, and R-squared rank them
   identically. The counts here run from one to three. To run on the laptop (this desktop's pick data are from
   2026-10-23); the Stata codebook then needs the R-squared computed from `e(rss)` for the no-intercept shapes.
2. **Table 2 is removed.** The point of the strategy note is to be choosy about which tested alternatives are mentioned,
   not to give each one a paragraph (my reading of it was wrong). Row by row:
   - End of club control: one sentence where contracts and qualifying offers come up, that a club holds the player's
     rights until he can become an unrestricted free agent.
   - Pricing before the regression: cut.
   - Length of each season's contract: one sentence, each season valued as a one-season contract.
   - Brief call-ups, entry-level slides, NPV below zero, goaltenders, the 2017 draft's final season, CBA Group 6: cut. On
     goaltenders, as with defencemen before: nobody knows at the trade what player a pick becomes, so the document need
     not say how goaltenders are treated.
   - Drafted players who died: one sentence (Appendix A stays).
   - Rights that lapsed: cut (Thomas, after reading the sentence below: "Cut it"). The sentence was the Rights bullet of
     Section 2's pricing rules, so that bullet goes too. The model is unchanged: the 45 players still count as zero.
3. **The limitations section.** Settled by writing style v2.2 (N2): each limitation where its choice is made, the main
   ones recalled in a conclusion that replaces the closing list.
4. **The round average.** Kept as it is: a reasonable length, and the kind of choice the document should discuss.
5. **Glossary.** Each document gets a glossary as an appendix for now; the thesis gets one when it is finished.

The sentence shown for the lapsed rights, cut:

> A drafted player's seasons count toward his pick only while the drafting club held his rights. A player whose rights
> the club let lapse, and who first played for another club, counts as zero (45 players, who held 2.5% of the positive
> NPV of drafted skaters); a player who signed his entry-level contract with the drafting club and was later lost on
> waivers or released counts in full (21 players).

## Three of Karl's comments the writing style did not cover (added in v2.2, 2026-12-15)

I told you this morning that the writing style was up to date. It does reflect his published papers, but three points
from his comments on "Valuing Players" never made it into the rules. All three are rules in v2.2 (Thomas: "Yes, add
them"): the first in N3, the second in 1.3's References, the third in N2 and Pass 1's step 5.

- Model comparison by out-of-sample RMSE (decision 1). The style tells the writer to call it "out-of-sample RMSE"; it
  says nothing about using it only with a justification against the standard tests.
- Citations in the economics form, Bacon (year). The document names "the draft model of Patrick Bacon ... published with
  its method on HockeyStats.com" with no year, and PuckPedia, CapWages, and CapFriendly with no citation.
- Limitations where they arise. The style's own outline for a method (Pass 1, 1.1, step 5, "The limits") puts them at
  the end, the opposite of his note.

## Section by section

### Opening and "The data and their sources"

- "A club that trades a draft pick gives up..." N1, roadmap. The opening says what the document does but has no roadmap
  (a sentence per section) and never lays out the whole procedure before its parts. The procedure has three parts: price
  each drafted player's controlled seasons, regress those NPVs on Bacon's star probability, then place a traded pick at
  the draft position known on the trade date. Karl on "Valuing Players": "Lay out the plan for the reader instead of just
  jumping in."
- The data section stands before Section 1, unnumbered. N1: the data come before the reader knows what they are for.
- "The chance that a player taken at a given draft position becomes a star..." N2. Using Bacon's probabilities instead
  of estimating star probabilities on these drafts is the document's central choice. The reason is given (one definition
  of performance); the cost is not given here. His probabilities are estimated on largely the same drafts, which appears
  only later in Section 3 and in the limitations. The star thresholds (1.8 and 1.23 WAR per 82) need their source. Karl:
  "Explain where these numbers come from."
- "Each draft's selections... come from the NHL's own draft records." N4. The sources are listed, but the sample is
  never built: how many players were drafted from 2007 to 2017, the six deceased removed, the 2,316 left; why the window
  starts in 2007 and ends in 2017 (N2: each endpoint is a choice); the unit (a drafted player). N6: one paragraph carries
  six sources.
- "CBA" is never spelled out (Karl: "Use full term, not abbreviation").

### 1. The Value of a Pick

- N1: no opening sentence of the section's goal (to show why a pick is valued as a chance of a star).
- "A draft pick is a claim..." and "Most of the value that picks produce..." N4 and N6. The two paragraphs make one
  point on two samples: 2,316 players from 2007 to 2017 (5% deliver 80%), then 1,694 skaters from 2007 to 2015 (5.9%
  deliver 83.4%). The reason for the 2015 cut-off is not given.
- To check on the laptop: 83.4% appears twice in that paragraph, for all skaters and for the first ten picks. The
  numbers file on this desktop is from 2026-10-22 and cannot confirm it. If both shares really round to 83.4%, say so,
  because a reader will take it for a typo.
- "The star probability is Bacon's probability..." N2 and N6. Several points in one paragraph (the definition, the
  extrapolation, regulars counted in the star value, the estimate, a worked number). Making value proportional to the
  star probability, which forces a zero chance of a star to zero value, is a choice with a cost. Its reason and check
  come only in Section 3.

### 2. What a Drafted Player Delivered

- "To learn what a draft position returns..." N1: a clear goal. The section ends on Table 2's note without saying what
  it established or leading into Section 3.
- The four rules (value, cost, seasons outside the NHL, rights). N2: what is stated, and the CBA is cited for how it is
  set; the cost of each rule is missing. Terms from "Valuing Players" are used without a pointer to where they are
  defined: "the price line at one year of term", "his starting level rebuilt from the seasons before". Karl asked of the
  same kind of phrase: "Price of a season? What does this mean?" The arbitration sentence is the one he would mark "not
  clear".
- The NPV formula. N3, the "where" sentence: the sum's limits (from his draft season to the end of control) are not in
  the equation. Karl asked the same of the player formula ("does j start at 0?"). "This is the player model's discount at
  the cap's actual growth rather than at 3%" packs the argument into one sentence. One season of Sissons's, walked from
  its own dollars to its share of the cap to the 2025-26 cap, would show it.
- Table 1 (Sissons). N3, expected rows: 2012-13 and 2014-15 are missing, so the reader should be told that seasons
  without an NHL game count as zero. In 2017-18, 81 games at -0.51 WAR are worth 0.87% of the cap because of the
  league-minimum floor; the note should say so, or the reader takes it for an error. "Arbitration (0.36 WAR)" needs its
  meaning in the note.
- "The cost of keeping a drafted player." The section that comes closest to N2: what, why, cost (the model may overstate
  pick value), how it was set, and the check (qualifying offer alone gives 33.67%). Keep its structure.
- Table 2. See decision 2. Under N2 in its current form: "End of club control" gives a check (PuckPedia agrees for 1,151
  of 1,183) in the alternative column; the goaltender row rests on three names (Holtby, Saros, Shesterkin) instead of a
  figure ("no claim without its proof"), and its 55.55% for a first-overall goaltender is implausible and should be
  called so; "Price before regression" is a method argument in a table cell.

### 3. Estimating the Star Value

- N1: no section opening. "The shape of value across draft positions" opens on the pattern, which N7 wants first
  (good), but nothing first says what the section estimates.
- Table 3. Decision 1. Also N3: none of the six shapes is written as an equation (Karl: "Spell out completely using
  equations what regressions you are running and what data you are using"). "Each comparison reports a one-sided
  p-value; below 0.05, the adopted shape is statistically significantly better" belongs in the table note.
- "The adopted shape has the lowest out-of-sample RMSE..." Two kinds of p-value for the same alternatives disagree on
  the page. Table 3 gives p < 0.001 for the star probability and its square and 0.019 for the 200-game probability (the
  adopted shape's RMSE is lower). The text gives 0.886 and 0.672 (the added term is not significant). Each needs to say
  what it tests against. 0.886 appears in no table.
- "Bacon's probabilities are estimated on largely the same drafts..." N5. The concern is named, then followed by 5.9%
  compared with 5.3% with no reading of what that shows. N5 asks for the concern, the experiment that would remove it
  (probabilities fitted only on drafts before 2007), why that is unavailable, and the direction of the bias.
- "Each drafted player's NPV over club control is regressed on the star probability..." N3, parts 2 and 3. The "where"
  sentence (the player index, the error) is missing. The estimator and robust standard errors appear only in the table
  note, with no reason. Karl will ask why the errors are not clustered by draft when the draft intercepts are jointly
  significant (p = 0.026). The likely reason, eleven clusters being too few for clustered errors, needs to be in the
  text. "So a draft position with no chance of a star is worth zero" is a consequence, not a reason: the reason (an
  intercept is not significant and would add 146% to seventh-round picks) comes two paragraphs later.
- "The coefficient is the star value... Table 4 adds an intercept, then..." N3 part 6 and N7. This is the "falls short"
  example in the rules: one sentence covers four columns. Each column needs why the term might matter and the sign
  expected before its result, then what it gives. The next paragraph walks the intercepts; draft position (-0.0014,
  p = 0.494) and the 200-game probability are never walked. Table 4 is the adopted model's build-up and stays whole (the
  strategy note).
- "One star value for every draft." N2 is met (what, why, cost, check through the 16.74% sensitivity). N3: the test of
  equal star values (p = 0.0023) is not named (an F-test that the eleven draft slopes are equal), and the trend regression
  is described but not shown (Karl: "Show the regression results"). N5: the look-ahead, star values estimated on drafts
  whose seasons run past the trades, is the identification issue Karl weighs most, and it appears here only as "The 2015
  and 2016 drafts finished after most of the trades studied". It needs the full argument here, moved from the
  limitations: the concern, the ideal (only drafts finished before each trade), why that leaves two or three drafts, and
  the direction (the star value rose over the period, so the later drafts push values up, and the sensitivity bounds the
  effect).
- "Table 5 gives the resulting value at selected draft positions." N3: the one-sentence introduction is again the "falls
  short" example. Say what the table means: a first-overall pick is worth about a seventh of the cap, a second-rounder
  about 1%.

### 4. Valuing a Traded Pick

- N1: the goal is clear. N4: the 634 picks, July 2017 to March 2022, appear only as a table note. Why that window (the
  back-test's declared window), and how many traded picks it leaves out.
- Table 6's standings rule. N2: the reason for points percentage is not given. Its cost, the lottery and the reordering
  of playoff teams, sits in the limitations; it belongs here, with its direction. The check (97 of 156 within three
  places) is good.
- The round average. See decision 4. Its direction of bias ("undervalues a weak team's future first-round pick") sits in
  the limitations and belongs here. Karl's "did you calculate this?": the correlations 0.44 and 0.34 and the median move
  of 6.0 places have no command in the Stata codebook.
- "A pick for a later draft is not discounted further..." The rules ask for the formula in full: a future season's value
  over (1.03)^k with the cap growing 3%, then where the two cancel. Karl asked for the 3% to be justified on "Valuing
  Players" (your answer: conservative, close to pre-COVID cap growth). The same justification belongs here, beside the
  actual growth the realised careers use.
- Conditional picks valued as if the condition were met: a limitation only. It belongs here with its direction (it
  overstates a conditional pick).
- The Montreal pick worked through is the real case N3 asks for. Keep it.

### 5. Limitations and the ending

- Decision 3. Of the six: "estimated on later drafts" goes to Section 3; "cost of control" repeats Section 2;
  "round average" and "lottery and conditions" go to Section 4; "goaltenders" repeats Table 2; "arbitration eligibility"
  (no AHL games in the records, so eligibility comes late and cost is understated) is new and goes to Section 2's cost
  rule.
- N1, conclusion: there is none. It needs the findings in plain words with key numbers (19.15% of the cap per unit of
  star probability; a first-overall pick worth about 14%; value nearly flat after the first round), what they mean for
  valuing trades, and the main caveats.

## Across the document

- N6, figures: two-decimal shares of the cap run through the prose (33.67%, 24.87%, 18.07%, 74.31%, 55.55%, 16.74%).
  The rule is rounded figures in the text and full precision in the tables. Where a comparison turns on the second
  decimal (19.15% compared with 19.14% for the deceased), keep it.
- Figures Karl may ask to recreate that have no command in the codebook: Table 3's out-of-sample RMSE and its p-values;
  the shares of value delivered by stars (Section 1); Figure 1's percentages of what clubs paid; the standings rule's
  accuracy (Table 6); the position correlations (Section 4).
- Game Value does not appear, so the strategy note's third point needs nothing here.
