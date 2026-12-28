# Valuing Players: the rewrite plan

Agreed with Thomas 2026-12-23 ("yes use that structure"; "Yes, go ahead"). Thomas drafts each passage, then we fine-tune it
together; a section is finished when he signs it off. Karl's commented copy (v1.5, 49 comments of his) is in git:
`8a56c1c:40_DOCS/Valuing Players - Karls Comments.docx`.

## The five take-aways

1. A player is worth what clubs would pay for his forecasted performance, less his cap hit, plus the seasons his club still controls.
2. His last three seasons and similar players both help predict his next one, and the data support the weights used.
3. How much he plays is forecast separately from how well he plays.
4. Clubs pay about 1.75% of the cap per forecasted win, more for defencemen, and about 0.9% per extra year of term.
5. Control seasons add value only when he is worth more than his qualifying offer or arbitration price.

## Structure, and what stays

| Section | Keeps | Goes, or moves |
|---|---|---|
| Opening (no heading) | What a player under contract is, why his cap hit is not his value, xNPV in words, the roadmap, the Pacioretty trade | The standalone data section: WAR moves to Section 1, contracts to Section 2 |
| 1. Forecasted Performance | Pacioretty's worked numbers, his five comparable players, the aging figure, the games-share and chance-of-playing tables; one new table for the weights | Old Tables 1, 3, 4, 5 and 8 (out-of-sample RMSE); Game Value (old Table 9 and its section) |
| 2. The Market Value of a Season | The build-up table, the scatter, contract length as a graph | Other forms (old Table 12) to a short appendix table; the floor's formula to the appendix, two sentences in the text |
| 3. Contract Value and the Terminal Value | The xNPV formula, 3% and its reason, the cost of a control season, the weights table explained | Qualifying-offer bands, eligibility checks, rejected rules; injured reserve (it is in Findings, Appendix B) |
| 4. Goaltenders | One page on what differs | Karl's three regressions (age, chance of playing, market value) to one appendix table |
| 5. Player xNPV | One table: Pacioretty and Tatar | Adam Boqvist, dropped 2026-12-23 |
| Appendices | A: supporting regressions (old A1, A2). B: glossary | Old A3 (terms that are not statistically significant) |

Each limitation is stated where its choice is made; there is no limitations section. The flow chart is redrawn to match, last.

**Market value regression.** The adopted form stays. The chapter says that a separate contract-length premium for players
forecast below replacement fits better (likelihood ratio 42.5, p < 0.001; lower AIC and BIC) and moves the average contract by
0.10% of the cap.

**No restricted free agent example** (Thomas, 2026-12-23: "I've decided against Boqvist's inclusion ... we can just safely
ignore RFA examples"; open to it only if one trade met every criterion). The control seasons of Section 3 are therefore
explained without a worked case.

## To settle before the games-share and chance-of-playing passages are drafted

**The 2012-13 lockout season is counted as 82 games.** The forecast puts 2019-20 and 2020-21 on their real schedules (70 and 56
games) and not 2012-13 (48 games), so the average games share that season reads 42%, compared with about 71% around it. The
regressions read that as players of little experience missing games. Five seasons into the 2018-19 estimation, 19.5% of skaters are
forecast at a full 82 games (Pacioretty and Tatar among them), compared with 0.3% when 2012-13 is left out. The draft side already
uses 48 games (Thomas, 2026-10-09).

Size, with 2012-13 put on 48 games and everything else as it is (2018-19 to 2021-22 valuation seasons, 384 of the 490 traded
players matched by name, the league-minimum floor and the control seasons left out): the average contract moves by -0.01% of the
cap, the average size of a move is 0.03%, and nine in ten move by 0.06% or less. Contracts with four or more seasons left move most: Ryan
Ellis -0.84%, Jack Eichel -0.71%, Patrik Berglund -0.56%, Nino Niederreiter -0.50%. Tatar moves -0.10%, Pacioretty -0.04%. Its
effect on the Findings has not been run. Goaltenders have the same gap and have not been sized.

## The opening, paragraph by paragraph

**Rewritten 2026-12-28** (Thomas: "Something when I read it is very off ... it doesn't do as good a job explaining what the process
is going to be or why"), from the signed-off openings of Picks and Prospects, Karl's comments and his papers' introductions. Four
paragraphs: the asset and why its cap hit does not give its value; xNPV, market value, and the scale; four steps, each with the problem that makes it
necessary (goaltenders are the fourth, as in Prospects); the trade. Out of the opening: the 10-game and one-game rule (Section 1
and the glossary), the $5 million cap example (Section 3, with discounting), Pacioretty's cap hit in figures (Section 3). In the
main file as tracked changes, revised the same day to his 12 notes (`Valuing_Players_Feedback.md`, Round 3), awaiting his read. The list below is the superseded version.

Written into `Valuing Players.docx` as tracked changes on 2026-12-23 (Thomas: "start with the beginning of the players doc");
awaiting his read. From here each section goes into the main document as tracked edits or comments.

Set out 2026-12-23 for Thomas to draft. Four paragraphs, about 400 words, no heading: the length and order of the Picks and
Prospects openings. No equation, no data sources, no results.

1. *What the asset is, and where the chapter sits* (about 80 words). A trade exchanges players, draft picks and prospects, so all
   three need one scale; players come first because the other two are valued through them. Define a player under contract: a signed
   NHL contract, and at least one NHL season of 10 or more games in the last three. A player in the minors with a contract and no
   such season is a prospect. (The goaltender version of the rule goes in the glossary.)
2. *Why his value cannot be read off* (about 100 words). The club gets his performance and owes his cap hit. The cap hit is known
   but was agreed when he signed, on an earlier view of him; what he will do from the trade on is not known by anyone. So the
   chapter has two things to find: how he will perform, and what clubs pay for that performance.
3. *The scale, then the steps* (about 160 words). xNPV in words, first use spelled out: the market value of his forecasted
   performance less his cap hit, over the seasons his club controls. As a share of the cap, with why: $5 million was 6.3% of the
   2018-19 cap and is 5.2% of the 2025-26 cap. Then one sentence a section, each named by what it finds: how he will perform
   (Section 1), what clubs pay for that (Section 2), his contract and the control seasons after it added up (Section 3), what
   differs for goaltenders (Section 4), the values of three traded players (Section 5).
4. *The example* (about 60 words). September 10, 2018: Pacioretty to Vegas for Tatar, Nick Suzuki and a 2019 second-round draft
   pick. His cap hit makes paragraph 2 concrete: $4.5 million, 5.66% of the 2018-19 cap, on a six-season contract that began in
   2013-14, so its price was set at least five seasons before the trade. He is worked through in every section. Section 5 adds Tatar.

Sources: PuckPedia's contract record (start, length, cap hit); `prospect_values.is_prospect` (the player and prospect rule).

## Section 1, paragraph by paragraph

Figures marked (L) come from this desktop's October files and need the laptop's before they are printed.

**Opening of the section**
1. *What is now settled, and the question.* Value starts with what he will do on the ice, and nobody knows that at the trade. Say
   what is forecast: the wins he adds in each season left on his contract.
2. *The whole forecast in four sentences* (Karl: "just spell out exactly how you are going to forecast"). First, how well he has
   played, from his last three seasons. Second, that is blended with players who resembled him. Third, he is aged forward one
   season at a time. Fourth, how many games he plays, and whether he plays, are forecast separately.
3. *WAR.* What it measures, before how it is built; Bacon's name, year and own words cited as his view; why it suits this use; its
   known weakness (playmaking forwards probably underrated). Seasons from 2007-08 because that is where the series starts.

**1.1 His own rate**
4. *The problem.* One season is noisy: Pacioretty went from 3.72 WAR per 82 to 0.04 in one year.
5. *The choice.* Three seasons, weighted 50/30/20 and by games played. Reason: recent seasons say more. Cost: a player who has
   really changed is recognized late. Set by judgement, then checked in Table 1.
6. *Pacioretty worked:* 2.31 (82 games), 3.72 (81), 0.04 (64) give 1.781.
7. *Ten games* decides which seasons count. It is the CBA's line for a season of an entry-level contract, and the same line
   separates players from prospects.

**1.2 Comparable players and the starting level**
8. *Why his own record is not enough: the raw pattern.* Players do not repeat extremes. Skaters whose own rate was above 3 averaged
   3.85 and then produced 3.08; those below 0 averaged -0.47 and then produced 0.00.

   | Own rate | Average own rate | Comparable players' level | What he then did | Player-seasons |
   |---|---|---|---|---|
   | Below 0 | -0.47 | 0.68 | 0.00 | 2,026 |
   | 0 to 1 | 0.51 | 0.84 | 0.53 | 3,007 |
   | 1 to 2 | 1.46 | 1.04 | 1.14 | 1,961 |
   | 2 to 3 | 2.42 | 1.25 | 2.02 | 869 |
   | Above 3 | 3.85 | 1.54 | 3.08 | 470 |

9. *Who counts as comparable.* Same position, same age, earlier seasons. One sentence each on why the four attributes are in:
   how he produces his WAR, his ice time, his level, his year-over-year change (Karl: explain why each variable is included).
10. *How they are weighted*, then his five closest (Stastny, Abdelkader, Vermette, Carter, Connolly).
11. *The guard for thin groups:* the league average counts as ten more comparable players. Judgement, said so.
12. *The blend*, 65% own and 35% comparable players, plus one year of aging. Pacioretty: 0.65 × 1.781 + 0.35 × 1.328 - 0.124 = 1.498.
13. *Table 1, and the walk through it.*

**Table 1. Do the data support the weights?** Outcome: WAR per 82 in the valuation season (columns 2 to 4: less the aging step).
Skaters, 2010-11 to 2021-22, weighted by games, standard errors clustered by player. Coefficient (standard error) [p-value].

| | (1) Three seasons | (2) Own rate alone | (3) Own rate and comparable players, the model's form | (4) The same with an intercept |
|---|---|---|---|---|
| Most recent season | 0.382 (0.015) [<0.001] | | | |
| Season before | 0.232 (0.016) [<0.001] | | | |
| Two seasons before | 0.154 (0.014) [<0.001] | | | |
| Own rate | | 0.726 (0.017) [<0.001] | 0.644 (0.019) [<0.001] | 0.628 (0.018) [<0.001] |
| Comparable players' level | | | 0.351 (0.021) [<0.001] | 0.506 (0.044) [<0.001] |
| Intercept | 0.134 (0.020) [<0.001] | 0.230 (0.017) [<0.001] | none | -0.153 (0.035) [<0.001] |
| Test of the model's weights | 50/30/20: p = 0.99 | | 65/35: p = 0.91 | 65/35: p = 0.002 |
| Player-seasons | 5,500 | 8,333 | 8,333 | 8,333 |
| R-squared | 0.407 | 0.375 | 0.386 | 0.387 |

   - (1) As shares of their sum the three coefficients are 49.8%, 30.2% and 20.1%.
   - (2) Each extra win of own rate is worth 0.73 next season, which is why something has to pull it toward the group.
   - (3) The estimates are 0.64 and 0.35. The gain in R-squared over column 2 is small, 0.011, and statistically significant.
   - (4) With an intercept 65/35 is rejected, and the comparable players get more weight. Say so. The model has no intercept
     because the two weights then read as shares of one player.
   - Column 1 needs all three seasons, so its sample is players who lasted. The weights were set earlier, on seasons inside this
     sample, so this is support and not a fresh test.

**1.3 Aging**
14. *The question:* the starting level is for this season; his contract runs longer.
15. *The rule:* each season adds the average change his comparable players made from that age to the next. The group is chosen
    once, because choosing it again would match real players to a forecast.
16. *Figure 1 and its verdict:* Pacioretty from 1.50 at 29 to 0.64 at 33.
17. *Players who leave the league* (two or three sentences; Karl: survivors may be the right comparison). A departure enters as one
    season at replacement level. In seasons actually played it hardly matters: for players 33 and over the average error is -0.01
    WAR per 82 with the rule and +0.04 without, neither statistically significant.

**1.4 Games share and the chance of playing** (after the lockout question above is settled; every figure here may move)
18. *Why two regressions:* how much he plays when he plays, and whether he plays at all.
19. *Games share.* Raw pattern first: skaters worth 0 WAR or less played 56% of the games, those above 2 WAR 87% (L). Then the
    equation, the build-up table by numbered column, and one concrete reading: 10 points more trailing games share is about 5 more
    games.
20. *Chance of playing.* Raw pattern first: 92% of skaters under contract played, compared with 45% of those without (L); 94% under 23
    and 36% at 35 and over (L). One concrete reading: a forward of average age with 0.5 trailing WAR and half a season of games goes
    from 51% to 89% when he is under contract.
21. *Put together:* Pacioretty in 2018-19 is 1.498 WAR per 82 × 0.833 of a season = 1.25 WAR, with a 97% chance of playing.

**Numbers in the old Section 1 to re-source:** the season-to-season correlation of 0.586 (10,050 pairs; a direct count today gives
0.582 on 10,058), and the chance-of-playing sample (16,420; this desktop's file has 16,421).

## Reproduce

    python 25_TESTS/forecast_standard_regressions.py    # Table 1, the raw pattern's rows, the departures figures (30 seconds)
