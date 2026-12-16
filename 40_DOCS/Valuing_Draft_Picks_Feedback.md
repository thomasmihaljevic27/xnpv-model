# Thomas's edits and notes on "Valuing Draft Picks"

Round 1 (2026-12-16): his saved edits to v1.27 and 16 Word comments, committed as his in 546c5a5 and carried into
`25_TESTS/pick_doc.js` v1.28 verbatim (the build reproduces his text with no difference). He judged the edits an
improvement and asked for the way they guide the reader to be recorded, so the same moves can be made in "Valuing
Prospects" and the findings document.

## How his edits guide the reader

1. **The problem before the procedure.** The opening now says what a draft pick is, then why its value is uncertain
   (the player is unknown, and often so is the pick's overall selection), then what the study must therefore solve.
   The three-step roadmap follows in its own paragraph. The reader knows why the method exists before reading it.
2. **Each step named by what it finds.** The roadmap's second step gains "to determine the relationship between player
   value over team control and overall draft pick selection" before naming the regression.
3. **A hand-off at the start of each section: what is settled, then the next question.** Section 2: "With each player
   drafted from 2007-17 connected to his draft position as well as value provided over club control, we can now find a
   functional form ...". The specification paragraph: "With star probability by draft selection chosen as the
   independent variable ..., we can now make a decision on our functional form". Section 3: "With the regression
   settled, one remaining question is whether the relationship between value and draft position is stable over time."
   One frame each time, so the sections read as a chain of questions, each answering what the last left open.
4. **A topic sentence that says what kind of paragraph follows, with a connective.** "Conversely," opens the cost
   paragraph after the market price. "Gaps in the data prevent ..." marks the arbitration paragraph as a limitation.
   "Additionally, realities of prospect development require modelling choices to be made ... This results in two
   decisions. First, ... Second, ..." names the paragraph's job and counts its items before the detail, and puts each
   reason before its rule ("because a minor-league salary does not count against the salary cap, a season played outside
   the NHL is not counted").
5. **Results after the evidence they read.** The two paragraphs that say which specification wins moved below Table 2;
   Figure 4 moved back above the drift paragraph; the paragraph on what the assignment leaves out (lottery, playoff
   reordering, conditions) moved to the end of Section 4, after all three methods are described.
6. **A claim beside its evidence.** "Despite its name, the star value does not measure stars alone" moved out of the
   definition paragraph into the regulars paragraph, where Figure 3 shows it. The definition paragraph now ends on what
   the formula gives: "When multiplied together, the result is the expected NPV of a given draft pick."
7. **The counterpoint marked.** "However, that rise rests on only two drafts."
8. **Cut what interrupts the line of argument.** Out: the six specifications written as equations (Table 2 shows their
   terms), the equations inline in the Table 3 and drift paragraphs, the reasons for OLS and robust errors, the 2017
   draft's lost season (29 of 217), the 121 players first in the NHL with another club, the 233 goaltenders, the
   reference to Table A1, the worked 2015-16 Sissons season, Table 5's accuracy figures, the round average's values at
   the positions teams went on to pick, and the direction of the error on conditional picks. Most of these had been
   added to answer an outside review's questions: an answer to every "how exactly" question is not flow. The main text
   keeps the decision and its main reason; the rest lives in a table, or goes.

## Where the edits sit against the house rules (to settle before the next build)

- First person: "we can now" (2), "our regression" (3), "our sample", "our functional form". The writing-style skill
  (v2.2) is impersonal; the hand-off frame survives without it ("With each drafted player linked to his draft position
  and NPV, the next step is to find ...").
- Terms: "value provided" (2), "player value over team control", "team control" (the document says club control),
  "overall selection" and "draft selection" (the document says draft position), "2007-17" (elsewhere "2007 to 2017").
- Grammar: "is are draft picks, which is"; "grant a club with"; "requires our sample be comprised of"; "prevent ... to be
  fully modelled"; "determined by the spread of the data, which NPV is spread very unevenly"; "When multiplied together"
  (no subject); a double space in the opening; "Additionally" (doc_check BAN).
- Fact: "a junior league player": drafted players also come from European leagues, the NCAA and US high school.
- Logic: the specification paragraph says star probability is already chosen, then compares six specifications, three
  of them without it. The comparison is what chooses it (note 10 below is the same problem from the other side).
- Reasons lost in the cuts: "Leaving out the lottery overstates the value of the worst teams' picks" no longer says why
  (the lottery can only move them later). Table A1 is no longer cited in the body.

## His notes, as written

| # | Anchored on | His note |
|---|---|---|
| 0 | "pick" | Really gotta be consistent that when "pick" appears it is "draft pick" |
| 1 | "First (Section 1), the NPV that each pick delivered is calculated by pricing each player drafted from 2007 to 2017 over the seasons his club controlled him." | Something like "we must link each draft pick over the sample to every player and find their NPV" |
| 2 | "Third (Section 4), the draft position of a traded pick is determined by what was known on the trade date, with the pick valued at that position." | More like we have to determine how draft picks traded when their overall selection is uncertain will be assigned an overall selection number |
| 3 | "50th" | Any time a specific pick is mentioned like here, use "Xth overall" |
| 4 | "controlled him" | These should all read "controlled his rights" |
| 5 | "When a club drafts a player, it holds his rights for a period of time set by the NHL's Collective Bargaining Agreement (CBA), so the model must also grant a club with a player's rights in accordance with those rules" | This is close to Karls concern that we jump right into points without setting them up properly |
| 6 | "Each season's market price is the price of the WAR he delivered." | Something like "each players value produced in a given season is given by his market price..." |
| 7 | "Second, a season of fewer than 10 NHL games, the threshold the CBA also uses for sliding an entry-level contract, is scaled by its games over 82 ..." | clunky |
| 8 | Table 1's caption ("Percent of each season's salary cap. 2012-13 and 2014-15 are not shown ...") | This is so excessive |
| 9 | "Figure 1 compares the model's cost of drafted players with what clubs in fact paid their first-round picks ..." | Is it possible this belongs before the sissons table |
| 10 | "The best functional form for our regression is determined by the spread of the data ..." | I think the ordering of these is way off. We need to say: 1. what does the data look like, here we look at the relationship between NPV and club control 2. because we need to estimate this relationship somehow, what are our options? This could be where bacon and star value is introduced |
| 11 | "Bacon's probability of a 200-game NHL career without becoming a star rises with the star probability ... (Figure 3) ..." | These will need to be changed to describe the figure below once changed |
| 12 | Figure 3's title and caption | But isn't Bacon's probability 200 games no condition on not being a star? I was just thinking we would show the decline from 1 to the end of the draft as a line chart for both Star and 200 Games probs. Maybe show a simple correlation? |
| 13 | "(1.82)    N = 2,316    R-squared = 0.1635" | Something about the way this is presented bothers me |
| 14 | "Only the intercepts for each draft are statistically significant ..." and the intercept paragraph after it | These could be condensed and merged perhaps |
| 15 | "Standings on each trade date are computed from the NHL's game results (NHL, 2026)." | Just a sentence all alone, idk if it belongs in this paragraph |

## Round 1, how each note was answered (v1.29 to v1.37, all signed off 2026-12-16)

- 0, 3, 4: "draft pick" for the asset, "draft position N" or "Nth overall" for a place, "controlled his rights", throughout.
- 1, 2: the roadmap's first and third steps reworded. 5: the club-control paragraph opens on why those seasons count (then his own
  rewrite). 6: market price as the value a player produces. 7: the call-up paragraph rewritten. 8: Table 1's caption cut.
  9: Figure 1 moved under the cost paragraph.
- 10: Section 2 reordered: the data, the two kinds of specification, the comparison, then the adopted formula. 11, 12: Figure 3
  redrawn as both of Bacon's probabilities by draft position (his 200-game probability includes stars). 13: the separate display
  of the estimated equation removed. 14: Table 3's repeated 200-game column dropped and its paragraphs merged.
- 15: the standings sentence placed in a paragraph on the standings rule.
- After the notes: Figure 2 split so the star probability is not shown before it is introduced; Section 3 folded into Section 2
  (Thomas: the draft-to-draft test answers what the draft-intercept argument already settles; the trend kept because a drift
  could be forecast and every traded draft pick is from a later draft).
