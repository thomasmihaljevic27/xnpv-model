# STANDING FLAGS & OPEN QUESTIONS — NHL Trade Market Efficiency

**Draft and prospect flags are moot as model flags (2026-10-04).** Those models restart from scratch
(directive 6); flags below about the yield curve, Rule A/B, bands and pick conventions describe retired
work. Flags about the data (linkage cases, birthdates, id conflicts) still apply.

**Status 2026-12-23 (refresh).** What moved since 2026-11-24; the flags below are as written.
- **Circularity (one WAR source on both sides).** Karl raised it on Valuing Draft Picks; answered by email with the Game Value
  check (2026-12-21), not argued in the document. The Findings chapter does not raise it (Thomas, 2026-12-21: "if Karl has the
  same concerns about circularity then we'll add that at his request"). Ready if he asks: on Game Value the clause (p = 0.005),
  aged 28 to 31 (0.014) and the defenceman (0.001) hold in realized NPV, the former top-10 pick does not (0.064).
- **The star value uses later drafts (look-ahead), on today's model:** the 634 traded picks are worth $407.1M on the pooled star
  value and $332.8M (-18.3%) on the one knowable at each trade (`findings_numbers.py`). Stated in neither chapter (Thomas,
  2026-12-19 and 2026-12-21: "Leave it out").
- **Arbitration eligibility misses AHL games on the pick side.** Sized 2026-12-21 (`25_TESTS/arb_ahl_sizing.py`): 614 of 1,170
  seasons charged at the qualifying offer would be eligible; the star value about 3.5% lower. Open for Thomas (WORK_QUEUE 5).
- **The clause finding and the cap hit.** With the cap hit held constant the trade-day loss is not significant and the realized
  loss is, also with career WAR and best season held constant (2026-12-23). Stated in the chapter.
- **The former top-10 pick was tried after the top-15 fell short.** Reported as a regular finding with no such note (Thomas,
  2026-12-18: "something specific that Carl asked me to investigate"); after March 2022 it holds in realized NPV only.

**FIXED 2026-11-19 (Thomas: "This has to be fixed"; `clause_fill.py` v1.0, `backtest.py` v1.8): gaps filled from CapWages pages; 6 NHL players still unknown, named in clause_fill_log.txt. Kept as a record.** **The clause flag reads a missing clause record as no clause (found 2026-11-19, building a worked example).** In the
findings regression (`one_regression.py` v2.2, 556 trades), 103 of the 577 main players have no clause record at their
page and are counted as no clause: 71 have no contract-spine row (65 of them on the 2017 page, whose contracts come from
CapWages with no clause field), and 32 have a spine row whose clause record did not match (`join_clauses_to_spine.py`;
has_any_clause blank). Among them Phil Kessel (2019, an eight-team trade list in the records for 2014-16), David Backes
(2019) and Loui Eriksson (2021). Main players with a record: 65 clause, 409 none. `backtest.py`'s g_clause and
`who_overpaid_any.py` read has_any_clause == 1, so a blank is a 0. Not measured: how many of the 103 had a clause, or
what the clause coefficient is without them. Open for Thomas.

**The pick curve's scale uses later drafts (look-ahead, measured 2026-10-09).** `25_TESTS/
pick_lookahead_check.py` v1.0. SHAPE: Bacon's star-chance shape fits each era alone (log(pick) added:
2007-2011 +0.27, se 0.53, p 0.61; 2012-2017 -0.17, se 0.65, p 0.79), so a curve shaped on early drafts
would have the same shape (his own model cannot be refitted). SCALE: fitted only on classes drafted
nine or more years before each trade season, it runs 24.1-29.4 against the pooled 31.37 (6-23% lower),
because the 2014-2017 classes carry the highest scales. The picks traded from 2017-07-01 (633 with a
final slot; trades.db ends 2022-03-28) are worth $666.1M on the pooled scale, $557.5M (-16.3%) on the
scale knowable at each trade. DECIDED then SUPERSEDED (Thomas, 2026-10-09): one star value from all drafts; no trend
beyond 2015-2016 (pick_review_checks.py); the knowable scale was
pooled reported as the sensitivity.

**FIXED 2026-10-20 (Thomas: "Fix the QO look ahead"; `rfa_terminal_value.expiry_known`): 20 traded assets moved,
+$10.12M; 126 panel pages, +$46.1M. Kept as a record.** **The forecast reads a later non-qualification (look-ahead, found 2026-10-20).** `rfa_terminal_value.terminal_value`
returns zero control years when the contract's PuckPedia expiry is "UFA no QO". That label records the club's decision
at the contract's end, so a contract valued before then sees a decision not yet made. Up to 68 traded-player assets have
a contract running at their page with the label (Hartman 2019-02-25, Donato, Duclair, Guhle); the panel's contract
pages carry it too. Not measured. The back-test's forecast side carries it (sessions/2026-10-20.md).

**The back-test's outcomes share the forecast's source (2026-10-20).** Delivered value is priced from Bacon's WAR, as
the forecast is. **Game Value check RUN 2026-10-20** (`backtest.py` v1.5, `25_TESTS/backtest_gv_compare.py`): 9 results
hold on GV-adj, 1 is not confirmed (the futures group below its forecast); club net wins agree r = 0.901. Cite with its
limits: Bacon's league mean and spread set the scale; the contract line prices both; goalies and the 2026-27
revaluation are not re-measured; the same games underlie both. Long-term injury relief is not modelled (Ryan Ellis, -$33.45M of
the players' -$226.6M miss); BUILT 2026-10-20 (`ltir.py`, Spotrac's pages, "Label + CBA test"): Ellis's outcome
-$2.19M, the players' shortfall gone. Limits: the CBA reading relieves IR spells at clubs below the cap that may never
have used LTIR; Spotrac's dates are approximate (end dates can stop a game or two short); part of a season's LTIR relief
is lost to the CBA's pool rules (cap space at placement), which "All of it" leaves out.

**Picks and players are costed differently (identification, 2026-10-09).** A drafted player is charged
the entry-level maximum then qualifying offers; a rostered player is charged his actual cap hit. The
chain under-charges: actual pay over the control window runs 3.2x the chain for picks 1-10 and 2.1x for
16-32 (`25_TESTS/top_pick_control_look.py`). Pick surplus is therefore overstated against contract
surplus, which could manufacture a back-test finding that clubs give picks away too cheaply. On the
adopted curve a late first (#20-32, $2.3-3.6M) sits at about the 90th percentile of contract NPVs
($2.19M) and #1 ($23.5M) near the largest ($24.0M). What is traded is mostly late: of 634 picks traded
from 2017-07-01, 4 became top-10 picks, 7 picks 11-15, 50 picks 16-32, 118 picks 33-64, 454 pick 65+.
The arbitration-eligibility sensitivity (MODEL_DIRECTIVES directive 6) bears directly on this. Agreed with Karl
(2026-10-13): build the arbitration rule on both sides (players' RFA control years and picks) and compare. Built
2026-10-13 on both sides, reported beside the headline: the pick star value falls 57.6% (31.66 to 13.42), contract
values with control years fall (813 of 7,817 contract-pages, median -$0.75M). On the arbitration cost both sides are
costed more alike. ADOPTED 2026-10-13 (Thomas) on both sides.

**Players' arbitration eligibility reads a flag set at the contract's expiry (look-ahead, accepted 2026-10-13).**
PuckPedia's `arbitration_eligible` says whether the player can elect arbitration when the contract ends; a valuation
dated earlier in the contract reads it although the seasons that earn it were not yet played. Thomas chose it over
the CBA count from NHL games (which misses AHL seasons: it agreed with the flag on 64.1% of 1,656 RFA expiries, later
on 541). Stated as a limitation; the count is the fallback where a contract has no flag.

**Bacon's star chance and our surplus share a source (circularity, raised 2026-10-13).** The pick curve's shape is
Bacon's star probability by slot, fitted on his WAR over largely the same drafts whose surplus (also priced from his
WAR) sets the star value; the agreement between the two is not independent confirmation. Karl: acceptable as
reliance on published research ("I think it's okay"). Stated as a limitation. CHECKED 2026-10-13 (Thomas chose Game
Value; `25_TESTS/pick_star_gv_check.py` v1.0, rule declared before the run). Game Value covers 2017-18 to 2025-26
only, so it tests the shape, not the dollars. Drafts 2013-2019, 1,337 skater picks; a star = top 20% of forwards /
15% of defencemen per 82 games among the 749 skaters with 200+ games in the window. Star rates on adjusted Game Value
sit within two paired standard errors of the same rule on WAR in all 9 rows (8 pick ranges and the total): overall
5.5% against 6.1% (Bacon's chance 5.3%); picks 4-10 28.6% / 34.7% (29.4%), 11-20 24.6% / 30.4% (14.9%). Of 82 WAR
stars, 63 (77%) are Game Value stars (74 in all). Each star rate regressed on Bacon's chance: slope 1.05 (se 0.11)
on Game Value, 1.10 on WAR; log(pick) adds nothing beside his chance (Game Value p 0.42). Limits: the window (older
drafts seen late, players gone before 2017 missing), Game Value's weakness on defencemen, small top ranges (7 first
overall picks). Not independent of the same games, only of Bacon's model.

**The pick curve's classes overlap the traded picks (look-ahead, 2026-10-09).** The curve is fitted on
realised outcomes of the 2007-2017 classes, and the back-test's trades start in 2017-18, so a 2017 pick
traded then is valued by a curve that contains its own outcome. Read in the meeting and accepted as how
the draft works. To be stated as a limitation, with a check that refits the curve without the class being
valued (WORK_QUEUE 2026-10-09 item 6). Under the new window (to the end of the qualifying-offer chain)
which classes are complete is still to be counted.
**Checked 2026-10-14 (`25_TESTS/pick_class_overlap_check.py` v1.0): the flag does not apply to traded
picks.** None of the 634 traded picks is for a 2007-2017 draft; each is for 2018-2025 (a pick for a draft
already held is a drafted player, not a pick). It applies to drafted players from 2007-2017 traded as
prospects, if the prospect model starts from the slot. Leaving one draft out moves the star value (13.42) from
12.09 (without 2015, -9.9%) to 14.59 (without 2012, +8.7%); 4 of 11 drafts move it 5% or more. The
look-ahead that remains for picks is the one already decided: the star value uses careers completed after
the trade (the trade-season scale was retired 2026-10-09).

**A late-signed contract cannot see itself in its own chance of playing (2026-10-04).** The priced
sweep values each contract at July 1 of its first season, and xNPV 1 reads contract status at that
date. 1,533 of 2,759 priced skater contracts were signed after July 1, so each is valued with its
player "not under contract" for its own seasons, while its cap hit counts in full. Read at the
signing, 1,351 of the 1,530 re-datable values rise; median +$0.33M, total +$622M
(`25_TESTS/late_signing_status_check.py`). This extends the 2026-09-13 flag below (the cost side of
the same date gap). `skater_forecast.py`'s docstring describes signing-dated status; the code reads
it only when an as-of date is passed. Decision owed (WORK_QUEUE).

**Two documented descriptions of xNPV 1 were wrong (2026-10-04).** (1) D33 described the starting
level as "a three-season weighted rate per 82 games (50/30/20)". The code fits the weights' decay per
page from a grid (0.75 on the 2015 page, 0.667 on each later page, so 47/32/21) and the start line's
main input is the weighted season TOTAL; the per-82 blend only picks the decay. (2) The aging
curve's 55/45 starting level has no effect on xNPV 1: it reads only the curve's changes, from which
that level cancels. `participation_model.py`'s docstring still calls the event a ten-game season;
the code uses one game (`forecast_config.PARTICIPATION_GP`).

**Price per win and xNPV 1 are in different units (2026-10-02).** The Stage 3 line is fitted on the
trailing 60/40 total; xNPV 1 supplies a forecast that runs at about 0.67 of the trailing total's spread.
Valued that way, good players look overpaid and poor ones underpaid by construction: a built-in tilt
the back-test would read as mispricing. The fix is a line fitted on the same forecast it prices (the
rebuild's currency did this). Until it is in, no xNPV 1 dollar figure is a finding.
UPDATE 2026-10-02g: the fix was approved and written (`xnpv1_price_line.py`, the `XNPV1_RATE` slot,
qualify rates bucketed on the forecast). CLOSED 2026-10-02h: `XNPV1_RATE` locked from the laptop run.
The switch comparison on it ran 2026-10-02j and was accepted; xNPV 0 was archived 2026-10-02k.

**The defence slope prices a large premium as fair value (2026-10-02h).** On xNPV 1's line a
defenceman's expected win costs 47% more than a forward's ($4.350M against $2.950M). Under Stage 3 it
was 13.5% per trailing win, and it is about 35% per realised win. Defencemen's wins persist less (0.618
against 0.734 of the trailing total), so clubs either overpay for defence production that does not last,
or WAR under-counts defence. With a separate defence slope, a defence-wide mispricing cannot appear in
the back-test; mispricing within defencemen can. For the supervisor review
(`40_DOCS/model_evidence/xNPV1_Price_Line.md`).

**Laptop production age table at 70.9% birthdates (2026-10-02).** The laptop's
`30_OUTPUT/WAR_with_age.csv` was last written 2026-07-28, with no Elite Prospects matches; it was never rebuilt there, not reverted. REBUILT on the laptop 2026-10-02: 99.94% birthdates, and xNPV 0's laptop Brier is now 0.1917, the cloud figure. xNPV 0's exit risk and
xNPV 1's comparable-player curve are both fitted on it.
- Runs it reached: the contract-status test (D33's evidence) and the 2022-2025 confirmation
  certainly; the 2026-09-30 dollar re-score probably.
- Re-run on the rebuilt table 2026-10-02: the contract-status test (now 1,985 of 2,000, a pass) and the
  confirmation (0.9001 against 0.9724). The 2026-09-30 dollar re-score was not re-run as such (its xNPV 0, Model 3 and rebuilt-model rows are re-scored in the contract-status test v1.1); its own figures stand
  only as a record of the faulty table.
- The cause of the reversion is open.

**Confirmation pages 2022-2025 partly seen (2026-09-30k).** A cloud code test of
`run_xnpv1_holdout.py` v1.0 scored xNPV 0 and xNPV 1 without contract status for real on the
confirmation pages; both figures were read. xNPV 1's own figures from that run are meaningless,
because its synthetic contracts were built from seasons actually played. The declared rule was
written before the run and is unchanged. The laptop run remains the confirmation of record. Any
report of it must say the pages were not unseen (ledger lines labelled CLOUD CODE TEST).
- **Second use, 2026-10-05 (Thomas's choice):** the built forecast was scored once on the same pages
  (`run_revalidation_2022_2025.py`), after investigation F and the price-line tests had read realised
  2022-2025 seasons. The 10-02 forecasts were regenerated from 7f91f0e for it (their saved file was
  lost). Any report of the revalidation says it is the second scored use of these pages.

**Draft and prospect stock-take, 2026-09-28k.** New and corrected flags:
- **RESOLVED 2026-10-21: goaltender birthdates complete** (`goalie_birthdates.py` v1.0: the NHL's records for 277 of 280
  goaltenders, PuckPedia's for the other three; the two agree on all 1,193 goaltender-seasons both cover; the two Matt
  Murrays told apart). The flag as it stood:
- **Goalie birthdates, counted (corrects "109").** 98 of the 280 goalies in `Goalies_WAR.csv` have no
  birthdate (goalie ages come only from contract-export birthdates matched by name); 93 of them were
  last seen before 2018; 356 of 772 goalie-seasons 2007-08 to 2016-17 lack an age. "109" was the
  number last seen before 2018. Route tested: the NHL stats API goalie-bios endpoint (one request per
  season) returns 96 of the 98 with NHL id and birthdate; guard the two Matt Murrays; Chris Gibson and
  Georgi Romanov remain. Not wired in.
- **PuckPedia id error: Nick Henry** (EP 201705). PuckPedia gives NHL id 8462234 and birthdate
  1998-04-15; the NHL draft record (2017, 94th) gives 8479997 and 1999-07-04. PuckPedia looks wrong.
  `ep_nhl_bridge.py` marks it a conflict and assigns no id. **RESOLVED 2026-10-14** (`ep_nhl_bridge.py` v1.1):
  his Elite Prospects bio also gives 1999-07-04, so the draft record's 8479997 is kept (status
  conflict_resolved); the exception asserts it still matches the sources on each run.
- **Duplicate Elite Prospects profile: Tyler Vesel** (EP 121879 from the draft page, 186888 in
  PuckPedia; both NHL 8478082). Merge before reading his production. **RESOLVED 2026-10-14**
  (`ep_nhl_bridge.py` v1.1): PuckPedia's 186888 is read as 121879, the id holding his 16 skater seasons
  (186888 has no rows in ep_prospects.db). The bridge now has no conflicts and no NHL id claimed twice.
- **Recreated pick-trade script does not reproduce July's per-trade figures.** The sample reproduces
  (119/56/39/35/17); pooled discount 0.459 / 0.512 against 0.486 / 0.510. Only 8 of 17 bundles can be
  balanced by a discount in (0, 1]; the sweetener-to-gap correlation is 0.02 / 0.24 against 0.735. 3
  of the 9 unbalanced trades have a zero current-year gap (same band); 6 unexplained. Do not cite
  either set of per-trade numbers until re-run on the break-test curve.
- **Break-test bands still price within-band trade-downs at zero** (D29). Compare against a smooth
  decreasing fit before choosing.
- **TopDownHockey_Scraper 6.1.69 league pulls fail under pandas 3.0.2** (its clean-up writes "FW" into a
  true/false column). `ep_extract.py` v3.1 reads the league pages itself and uses the package only for
  bios. Re-check if the package or pandas is upgraded.
- **Resolved:** the NHLe slug crosswalk (verified); CLAUDE.md's stale skater rate (replaced).

**Merged to main; changes document; goalie exit risk blocked, 2026-09-28j.** Branch
`claude/aging-model-questions-fl340y` merged into `main`. New `40_DOCS/Model_Changes_September_2026.md`
(plain-English account of the aging, age-table, birthdate and exit-risk changes). Two more birthdate
corrections are in `age_join.py` (take effect at its next run). The goalie exit risk is still
2018-2024: a pre-valuation version needs goalie birthdates for pre-2018 retirees first. **Decided 2026-11-24 (Thomas: "Limitation only"):** not built. **CORRECTED 2026-11-25:** moot. Since contract_npv v3.4
(2026-10-21) goaltenders are priced on their own chance of playing, fitted on seasons before each valuation; the exit-risk
table is still built (`self.h_g`) but no value reads it, so there is no look-ahead and no limitation to state.

**D18 revised: skater exit hazard fitted per valuation page, 2026-09-28h.** Adopted by Thomas.
`contract_npv.py` v1.5 builds the skater table per page on transitions 2007 to t0-2
(`exit_hazard.pre_valuation_window`); goalies unchanged. Adopted production equals the tested arm on
the harness. The laptop re-run of `contract_npv.py` and `contract_npv_panel.py` is owed. Laptop
contract comparison of the aging revision: 1,097 of 2,981 contracts moved (887 down), net -$295.1M,
all on the skater curve path.

**Exit hazard fitted before each page: tested, 2026-09-28g.****D3 revised: aging curve fitted per valuation page; age join fixed; group weights swept, 2026-09-28c.**
Thomas adopted the pre-valuation aging pool. `AgingModel(before=t0)`, `skater_forward_projection.py`
v1.4 (`curve_for`, `ratio_path(..., t0)`), callers updated, `production_adapter.py` v1.2. Adopted
production equals the tested pre-valuation arm on all 40,510 harness forecasts. `age_join.py` now
reads `SOURCE_DIR/ep_birthdates.csv` and stops if it is missing. **Laptop re-run owed:** `age_join.py`
then the player chain; every valuation moves. Expected, once re-run, from the harness arm "older
careers added, pool from seasons before the page": season-WAR RMSE 0.8626 on the full grid, against
0.8675 for the pre-revision chain and 0.8825 for the revision on today's age table.
`25_TESTS/aging_weight_sweep_test.py`: across 65 proportions of the four group weights, equal ranks
28-32 of 65 and no proportion moves error by more than 0.4%; the declared best-set rule fails. The
walkthrough workbook now refuses to run until rebuilt per page. The exit hazard is still fitted on
every season (open).

**Older careers missing from the aging pool, 2026-09-28b.** `age_join.py` reads the Elite Prospects
birthdates from `OUTPUT_DIR/ep_out/ep_birthdates.csv`; the file is in `10_SOURCE/`, so Pass 4 is skipped
silently and 1,278 of 3,199 skaters (mostly pre-2018 retirees) have no age. `25_TESTS/aging_ep_pool_test.py`
v1.0 applies Pass 4 by rule: coverage 70.9% to 99.9%, pool 7,531 to 10,057 profiles, yardstick 2.5264 to
2.5253. `run_aging_choices_test.py` v1.1, live chain, season-WAR RMSE: older careers added -1.39%
(2000/2000); added AND pool limited to pre-valuation seasons -0.56% against the chain as it runs
(1972/2000). The look-ahead-free, fixed version beats today's figure. The production path fix and
the pre-valuation decision (revisits D3) are open with Thomas. Report section in
`40_DOCS/model_evidence/Aging_Choices_Test.md`. Production unchanged.

**Aging choices scored on both models, 2026-09-28.** Six supervisor questions on the current aging
curve (yardstick pool; square-root weights; one yardstick for both positions; the weight formula;
the pool using later seasons; the league weight of 10). The rebuilt curve has no comparables
machinery and refits per decision date, so it answers five by construction and the look-ahead by
design. `25_TESTS/aging_arbitrary_choices_test.py` v1.0 (held-out careers, nineteen single changes
plus the look-ahead) and `50_REBUILD/code/run_aging_choices_test.py` v1.0 (both models on the harness;
`aging_additive.py` v1.5 exposes degree, age band and pair weight, defaults identical). No hand-set
choice moves error by more than 1%; a flat weighting is worse and a halved yardstick better in all four
held-out comparisons; league weight 0.01-20 is within 0.06%. The rebuilt curve's recorded settings are
not beaten by more than 0.013%. **The live chain's aging pool restricted to pre-valuation seasons
raises season-WAR RMSE 1.73% (0/2000)**: that is the look-ahead's contribution. The rebuilt model
is 5.2% lower in RMSE than the current chain as it runs, and 6.8% lower than it without the
look-ahead, on the 35,878 rows production answers. Found: `WAR_with_age.csv` has no Elite Prospects
matches (1,278 of 3,199 skaters ageless), so the current pool leans to long careers; not scored.
Report `40_DOCS/model_evidence/Aging_Choices_Test.md`. Production unchanged; D3 unchanged.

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


## Independent rebuild review (2026-09-15)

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

**Fourth repair verification, 2026-09-15:** reviewed `4b9723a` in isolation. All 17 repair
checks pass with no skips. Independent full-run audit confirms identical coefficients across
18 comparable quarters and zero shared-currency repricing differences for all 12 named cases.
The all-rejected request returns zero rows and one rejection record; empty input also passes.
The two preceding findings are closed. See `40_DOCS/model_evidence/reviews/Fourth_Repair_Verification_Codex.md`.
No new blocking defect found in the changed paths. Next milestone is the remaining simulation,
A3, control/goalie, uncertainty, dollar reconciliation and final-validation work. Rejection
CSV reporting still is not a complete per-run sample audit. Candidate implementation remains
unmerged; production code and the previously verified forecast specification are unchanged.

The earlier rebuild claims of improvement against the live chain and no leakage anywhere are
superseded by `40_DOCS/model_evidence/reviews/Player_Rebuild_Candidate_Review_Codex.md`. The original stress runner
reproduces its results, but it uses a flat comparator and a rate-only look-ahead check. Confirmed
defects include rate/games unit mismatch in shortened seasons, a 60% participation fallback after
the sixth forecast year, market windows dated by starts instead of signings, inconsistent
participation conditioning, and missing sample-completeness enforcement. Dollar illustrations
read future actual caps without discounting. Forecast-page protection does not seal market
selection. These issues affect the basis for interpreting the previously reported star/young
residuals and currency comparisons; fix and rerun development work before further selection.

## Ground-up review follow-ups (2026-09-14b; recommendations only)

- Market experiment samples use contract start year rather than signing date (`anchor_shrink_test.rate_sample`, inherited by `market_line_search`). Early extensions can expose unavailable performance. **QUANTIFIED 2026-09-14d (`signing_date_audit.py`):** of the locked 2,349 contracts, 85 (3.6%) were signed before the t-1 season began and 616 (26.2%) during it, so 30% read some production the signing team had not seen. Concentrated at the top: 19.2% of 3+ contracts and 11.8% of 2-3 signed before t-1 began, against 1-2% below 1 WAR; early signers are paid more at the same trailing WAR in every tier. The production rate itself (`skater_value_engine.stage0`) is built the same way. Until the sample is dated at the signing, the September 14 market-line figures are not signing-date out-of-sample evidence.
- **Component persistence (2026-09-14d, `component_persistence_test.py`).** Shooting WAR is 49% of the covariance of WAR/82 with year-to-year r 0.35 and 44% carried into the next season; even-strength offence r 0.66, 90% carried. A component-wise rolling anchor cuts next-season error 7.0% (8.1% and 8.9% at horizons 1 and 2) against 5.7% (7.2%, 7.9%) for the pull-back L, and removes the 3+ over-projection. Test only; the structure for reliability-based shrinkage in `40_DOCS/model_evidence/Player_Model_Rebuild_Plan_Fable.md` Phase 1.
- Full rebuild plan with phases, acceptance tests and the decisions it needs: `40_DOCS/model_evidence/Player_Model_Rebuild_Plan_Fable.md` (2026-09-14d). Proposal only; the competing plan from the 09-14c session is `40_DOCS/model_evidence/Player_Model_Rebuild_Plan.md`.
- First forecast-season uncertainty is zero in `_proj_sd_war(0)`; later uncertainty is held flat beyond year three. Both need recalibration for a forecasting model.
- Applying a new-signing term-price equation to remaining years on existing contracts requires separate validation.
- The salary-informed forecast diagnostic is not an accuracy ceiling for statistics-only models or an identified private-information estimate. Recent rolling experiments retain full-history aging fits.
- Full proposed architecture and qualifications: `40_DOCS/model_evidence/Ground_Up_Player_Model_Review.md`. No production decision changed.

<!-- Extracted from PROJECT_STATE.md on 2026-09-09 (v3.2 restructure). Pure move, no content change. -->
<!-- Karl's identification axes to watch on every design choice, the triaged open
     questions, and the original-conflicts resolution record. A flag is a standing
     watch-item on a design axis; an open question is a specific undecided thing. -->

---

## Standing flags (Karl's identification axes — watch on every design choice)

- **NEW 2026-09-24 — the star residual is a known, quantified bias in the forecast.** For the
  three-win-and-up tier the adopted leader's rate per 82 is right at the valuation season and 0.27,
  0.63 and 0.92 low one, three and five seasons out (season WAR 0.42, 0.64, 0.87 low), located in the
  aging curve's step on realised inputs (hindsight diagnostic; 84 players; survivor selection not
  removed). Eight repairs scored, none adopted. Star-contract valuations warrant scrutiny for it; it
  does not by itself establish a dollar under-valuation of any given contract (membership, pricing,
  term and control rights all enter). Evidence: `40_DOCS/model_evidence/Star_Residual.md`.

- **NEW 2026-09-23g — a feature that exists only where it has support makes a cliff where it
  stops.** The participation model keeps a contract column only at horizons where enough training
  rows carry each value. Visible contract status is observable only for seasons from 2018, so on
  development pages it enters for the first four to six seasons ahead and not beyond. Past that the
  forecast silently becomes the no-contract one, and a player under contract for eight seasons is
  forecast at 0.93 to play in season seven and 0.45 in season eight. The per-horizon support rule is
  right for the fit; applied across a contract's term it produces paths no player follows.
  **The general form:** when a feature's availability varies by horizon, check the forecast's shape
  across horizons, not just each horizon's score. Evidence: `40_DOCS/model_evidence/Skater_Contract_Test.md`.
  **Scored 2026-09-23h:** carrying the last supported participation fit forward (the whole fit, not
  the status effect alone) removes most cliffs but scores worse on both primary scores, so the cliff
  stays as a stated property of the baseline. A smoother curve is not evidence of a better forecast.
  The loss rejects that method, not every extension of the status effect, and does not show the cliff
  is realistic.

- **NEW 2026-09-22f — the score decides the winner when half the outcomes are zero.** The rebuild
  has ranked forecasts by mean absolute error in season WAR. Almost half the goalie cells, and many
  skater cells, are seasons not played, scored as zero. There absolute error rewards the forecast
  closest to the **median**, and squared error the one closest to the **mean**. The goalie share model
  shows the difference directly: on a real rate it improves squared error (lower in 66-70% of
  resamples) and worsens absolute error (lower in 0-1%). The NPV sums **expected** dollars, which is a
  mean, so a forecast feeding it should also be judged on squared error and on calibration by
  subgroup, not on absolute error alone. **Not a change to any recorded result**: every earlier
  comparison stands as scored. From now on, report both scores and the bias by subgroup wherever a
  candidate feeds dollars, and treat a split verdict as a decision to surface, not a win to claim.
  Evidence: `40_DOCS/model_evidence/Goalie_Rate_Forecast.md`.
  **DECIDED 2026-09-22g:** squared error is the primary score for point forecasts entering an
  expected-value sum; mean absolute error and bias by horizon and role or tier are reported alongside.
  The hierarchy is declared before each comparison. **And WAR is not dollars:** the salary floor and
  control options make dollars nonlinear in the WAR path, so pricing the mean path need not give
  mean dollars. Candidates that feed valuation are also scored on expected dollars and on the
  simulated distribution.

- **NEW 2026-09-22i — coverage is not calibration when the distribution has a lump, and a score is
  not a comparison unless the target is common.** Two errors in one runner:
  - **The lump.** The salary floor put about half of each contract's simulated dollars on one value,
    so an 80% interval honestly held about 90% of the model's own draws. Reading 93% as "too wide"
    was wrong. The randomized PIT is uniform under calibration with or without lumps, and check 40
    demonstrates both on a forecast calibrated by construction.
  - **The moving target.** Each forecast was scored against realised dollars priced on its own line,
    so the target moved with the forecast.

  **The general form:**
  - test distributions with a transform that handles ties, and compare interval coverage with the
    model's own coverage, not the nominal level;
  - declare one scoring currency before comparing, and assert that the target is identical across
    arms.

  Evidence: `40_DOCS/model_evidence/Goalie_Control_Years.md`.

- **NEW 2026-09-22h — a fit clipped after its search returns a curve nobody scored.** The
  persistence fit chose its decay rate on the error of an unconstrained fit and then clipped the
  winning weights into range, so the curve it returned was never compared with the data. On the
  goalie 2018 page it turned correlations of 0.25, 0.21 and 0.06 into 0.95. The same pattern sits
  behind the singular-design flag: a number that satisfies a constraint because it was forced to,
  after the choice was made, is not an estimate. **The general form:** impose constraints inside the
  search, choose on the error of what is returned, and check that the returned object is the one
  scored. Evidence: check 39, `40_DOCS/model_evidence/Goalie_Control_Years.md`.

- **NEW 2026-09-22h — a model that is only ever asked about its own page hides a dating bug.** The
  goalie models took the page from the fit. That was harmless in the harness, where fit page and
  asked page coincide, and wrong the first time a calibrator replayed them on earlier pages. **The
  general form:** predict-time state is read from the information set passed in, never cached from
  `fit`, and every model that can be replayed carries a test that asks it about an earlier page.
  Evidence: check 38.

- **NEW 2026-09-22g — one named forecast, one implementation.** The goalie price runner rebuilt the
  share of the schedule instead of calling the scored arm's rule. The two agreed wherever the share
  model had a fit and parted where it fell back, so every check passed while the priced forecast
  differed from the tested one in 435 cells. **The general form:** a consumer that prices, simulates
  or reports a forecast must call the same code the scoring harness called, and a parity check must
  compare consumer and scored arm on every page and horizon, including the fallback, borrowed and
  clamped paths. Checks that test each side alone cannot see a split between them. Evidence:
  check 37, `40_DOCS/model_evidence/Goalie_Rate_Forecast.md`.

- **NEW 2026-09-22d — a fit that "converged" on a singular design is not an estimate.** When every
  player the contract export knows is under contract, `under_contract` is exactly `1 - contract_unknown`
  and the participation design loses a rank. The regularised optimiser then either reported
  convergence with an arbitrary split between the two columns or raised an error and fell back, and
  which one depended on the machine. The arbitrary split reproduces the training rows and extrapolates
  wherever the columns stop mirroring each other -- on the page itself. It moved a recorded Phase 2
  result (contract data "hurts", now withdrawn) and made two independent runs of the goalie model
  disagree. Fixed by a deterministic rank rule and check 35. **The general form: a convergence flag
  says the optimiser stopped, not that the parameters are identified. Any design built from indicator
  columns that can become complements on a subsample -- by page, by horizon, by position -- needs a rank
  check before the fit, and a result that differs between machines is a symptom to trace, not noise.**
  Evidence: `40_DOCS/model_evidence/Goalie_Participation.md`, `run_contract_ablation.py`.
  **Qualification (review, 2026-09-22):** dropping the redundant column makes the fit reproducible;
  it does not supply the missing information. Where training has no known-but-expired contracts,
  which column is dropped decides how the model extrapolates to them. That is a modelling
  assumption, stated, not an estimate.

- **NEW 2026-09-23 — the contract export is a snapshot, and every feature built from it inherits
  that.** Every contract in the PuckPedia export ends in 2018 or later. On any page before its era,
  "the export knows him", "he is under a visible contract" and "he has a birthdate" all mean "he
  went on to sign a deal that ran into 2018 or later": survival. The goalie participation model
  learned it and predicted retired goaltenders near-certain to play. **The general form:** before
  using a vendor field on historical rows, find the vendor's coverage rule (here, end year >= 2018)
  and state the feature only where that rule makes it observable for everyone, survivor or not.
  **Open for skaters:** the skater contract features read the same export and have not been
  re-measured under the observable definition. **Measured 2026-09-23e:** the skater export carries the same survival signal, more mildly
  (under a visible contract, 97-100% played early against 90-92% from 2018); see `Skater_Contract_Test.md`. **Correction 2026-09-23b:** the "observable" replacement carries a
  before/after-2018 period indicator (the export's coverage year), and that indicator, not contract
  status, carries its gain. A replacement for a coverage-contaminated feature must be scored input by
  input, and a period term tied to a vendor's coverage year is a property of the source, not of the
  sport. Evidence: `40_DOCS/model_evidence/Goalie_Participation_Top.md`.

- **NEW 2026-09-22 — whether a join finds a record can itself be the outcome.** Goaltender
  birthdates come mostly from the contract export, so a goaltender HAS a birthdate largely because he
  was still playing in the contract era. Goalie anchors with one go on to play at about 0.90 at every
  horizon; those without at 0.56, 0.26 and 0.12 at zero, three and five seasons out. A model that
  drops rows missing age -- a routine and apparently neutral step, and the skater participation
  model's rule -- therefore fits survivors only, and a "has a birthdate" flag is the future written as
  a column. Skaters have 98% coverage and barely feel it; goaltenders have about half. **The general
  form, to check on every join in this project:** when the coverage of a merged source varies, test
  whether coverage predicts the outcome before dropping the uncovered rows or using coverage as a
  feature. Anywhere a vendor file covers the players who stayed, the gaps are not missing at random.
  Evidence: `40_DOCS/model_evidence/Goalie_Participation.md`.

- **NEW 2026-09-22 — a coefficient is not a price until the change it prices is defined.** The
  goalie price line first reported the coefficient on the season-average forecast as "dollars per
  win". It is a partial slope: first-year production held fixed, the restricted interaction left out.
  One more expected win in every season moves the fitted annual price by $2.022M for a skater and
  $2.167M for a goaltender, a ratio of 1.07 against the partial slopes' 1.18. **Every price quoted in
  the write-up must say what changes and what stays fixed**, and must say it is an annual price
  before the floor rather than a contract value where that is what it is. The same review found the
  specification comparison had skipped the simpler alternative: a goaltender LEVEL alone delivers
  all of the held-out improvement, so the two-term result and the claim to have settled D7 for
  goaltenders are withdrawn. **The general form: when a richer specification beats a poorer one, the
  intermediate step has to be tested before the extra terms are credited.** Evidence:
  `40_DOCS/model_evidence/Goalie_Price_Line.md`.

- **NEW 2026-09-17, CORRECTED 2026-09-18 — a locked constant ages, and production's goalie
  projector runs high.** Scored on development pages against its own imported implementation,
  production's goalie forecast carries a **+0.101 WAR bias at every horizon**, while a rule that
  measures the league average at each page and fits the kept weight carries **+0.036** at the same
  error. The first version of this flag put the bias at +0.218 and claimed an improvement in error;
  both came from comparing against a reimplementation of production rather than production, and the
  error claim is withdrawn -- nothing in that bake-off beats the real projector. **What stands is a
  DIAGNOSTIC rather than a defect** (qualified after a second review): the +0.101 has a
  career-bootstrap interval of -0.129 to +0.315 that contains zero, and the shared participation
  estimator predicts 64.1% of these seasons played against 55.3% observed -- a gap illustrated at
  +0.167 WAR, which is a scale for the participation term and not a decomposition of the bias --
  carried by every candidate. Only the DIFFERENCE
  between candidates' biases is attributable to their forecasts. The reason to keep watching it is
  the general point: a forecast multiplied by a price line and summed over eight seasons is hurt by
  a standing bias in a way it is not hurt by noise, because noise averages out over a contract and a
  roster and a bias does not -- but a pooled error is not that bias until it has been separated from
  the participation term, and no dollar price may be moved to cancel it before then. **The general form to
  watch:** every constant estimated once on a window and carried since -- the skater rate, the
  goalie league average, the replacement level, the hazard -- is a claim about a league that keeps
  moving, and a rolling refit is the test. Evidence: `40_DOCS/model_evidence/Goalie_Bakeoff.md`.

- **NEW 2026-09-17, WITHDRAWN AND REPLACED 2026-09-18 — what is unstable about goalie ageing is the
  drift, not the age slope.** The first version of this flag said how a goaltender ages "is not
  identified on the available evidence", on a candidate that **never used age**: it applied the
  average change at a pivot age to every goaltender alike, and adding twenty years to every subject
  moved the forecast by exactly zero. Fitted properly, the age slope is **negative on every
  development page** (-0.005 to -0.088 WAR a season per year of age): older goaltenders decline
  faster, on every window this project holds. What flips sign is the **common drift**, the level the
  whole population moves by, from +0.117 in 2015 to -0.106 in 2021 -- which is not an age effect and
  is itself worth watching, because a rule carrying a fixed level assumption inherits it. The age
  slope still does not improve the forecast (+0.065 WAR of error, 0% of resamples), which is a
  statement about this implementation on 82 goaltender-seasons a year and not a finding about
  ageing. The selection concern is now partly measured (2026-09-22b): the slope is fitted on
  within-goaltender changes among goaltenders WITH a birthdate, and that subsample is heavily
  survivor-selected -- anchors with a birthdate play at about 0.90 at every horizon against 0.12 to
  0.56 without. So the negative slope describes survivors, and nothing about goalie ageing should be
  quoted from it without that qualification. Evidence:
  `40_DOCS/model_evidence/Goalie_Bakeoff.md`.

- **NEW 2026-09-17, CORRECTED after review — a right priced as an obligation is priced wrong, and
  the correction is large where the contracts are short.** 398 development contracts leave the club
  holding the player's rights after expiry. Forced to take every control year, those rights are
  worth **-$0.217M** on the contracts holding one. With the right to decline they are worth
  **+$0.268M**. **Being able to walk away is worth $0.422M a contract** across all 398, and that figure is a lower
  bound: the stopping policy priced here is an approximation to optimal stopping, so a club that
  stopped optimally would do at least as well. Any
  valuation of a control year, a club option, a buyout or an arbitration walk that prices it as a
  stream rather than a stopping rule is biased downward, and by more where the player is marginal.
  **The value of the club's INFORMATION is a much smaller and separate thing: $0.066M**, measured
  against a baseline that prices the same way and uses the same policy, so that only the
  conditioning differs. The first version of this flag quoted $0.27M as the value of deciding as you
  go; that number compared three changes at once and is withdrawn. Where real clubs sit between
  deciding in advance and knowing the path is a back-test question and is not tested. Evidence:
  `40_DOCS/model_evidence/Control_Years.md`.

- **NEW 2026-09-17 — an outcome of the decision being priced was an input to pricing it, in this
  tree AND in production.** The export's expiry status records what a club eventually did with its
  rights: "UFA no QO" is a club that declined to qualify the player, years after the signing being
  valued. The rebuild's first control-year pass read that column and gave those contracts no rights
  at all, which is the model being told the answer to the question it is asking. Fixed here:
  ownership is eligibility alone and the label is now an outcome kept for evaluation. **Production's
  `rfa_terminal_value.py` reads the same column the same way** -- its docstring states that "UFA no
  QO (team already declined to qualify) -> terminal value = 0" -- and of the 187 contracts where
  production carries no terminal value while this tree finds a right, **130 carry one of the two labels it zeroes outright** (97 "UFA no QO", 33 plain "UFA"). Any
  claim about production's control-year value, and any back-test that uses it, has to carry this.
  **The general form is the one to watch on every remaining design choice:** a status column in a
  vendor export is usually a snapshot of the present, not of the decision date, and eligibility,
  expiry, clause and status fields need dating before they are used as inputs. Evidence:
  `40_DOCS/model_evidence/Control_Years.md`, `20_CODE/rfa_terminal_value.py`.

- **NEW 2026-09-16, CORRECTED AND NARROWED 2026-09-17 — the exit hazard alone does not explain
  production's long-contract pessimism.** Reconciled contract by contract against the production
  spine, the gap between the rebuild and production is monotone in term and reaches **+$33.6M on
  an eight-year deal**, where production says the average contract destroys $28M and the rebuild
  says it creates $5M. Holding cost, discounting and terminal value and setting the survival
  multiplier to one, the hazard is worth **+$2.29M of that $33.63M** at eight years and **+$1.69M
  of $15.86M** at six: roughly nine-tenths of the long-term disagreement survives removing it.
  Within each term the two systems still rank contracts substantially alike (0.69-0.89 from three
  to eight years), so this is mostly a level disagreement about long contracts rather than a
  reordering.
  **What this does NOT establish**, and what the 2026-09-16 version of this flag wrongly claimed:
  it does not put the disagreement on the value side, because nothing here tests the aging path or
  the price line, and because the two systems differ in ways that can themselves vary with term
  (production values from 1 July of the first contract season against the rebuild's signing date;
  production carries terminal control value on 185 rows; the two disagree about cost on 46; the
  engine valued a different contract than the one requested on 10). 912 of 1,141 pass the four
  asset tests, but **217 of those have a valuation year away from the signing year, and 17 of the
  22 eight-year contracts do** -- the dating difference bites hardest exactly where the
  disagreement is largest, and no screen removes it. It also does not test whether
  the hazard historically offset over-projection against realised outcomes, which is what the
  standing note actually claims; that needs outcomes and there are none in this comparison. The
  first version's decomposition subtracted an undiscounted column and so removed the discounting
  along with the hazard, producing negative hazard effects that cannot occur; it is withdrawn.
  Evidence: `40_DOCS/model_evidence/Production_Reconciliation.md`, `run_production_reconciliation.py`.

- **NEW 2026-09-16d, revised after review — a miss about a player does not wash out over the
  years of his deal.** The same player's standardised miss correlates 0.39 to 0.43 between adjacent
  seasons at every page in the window. How that splits between a permanent misjudgement and one
  that fades is **weakly identified early** -- 0.00 permanent fitted on what 2015 could see against
  0.25 on 2025 -- while the total adjacent correlation barely moves, so the split is a parameter of
  a chosen dependence model and not a measured fraction of every forecast mistake. Removing that
  dependence, on common draws with participation held, narrows a seven-year contract's value by
  41%. Any statement about how uncertain a long contract is that was built on independent seasons
  is too narrow by roughly that much.
- **NEW 2026-09-16d — the value of the average path is not the value of the contract, and the gap
  is where the floor binds.** Averaging path values rather than valuing the average path is worth
  +$0.18M on the average contract, +$0.23M on a one-year deal and +$0.22M for a player forecast
  between nothing and half a win, falling to nothing for stars and long terms. It is the league
  minimum and the censored price line, both convex from below, and it changes no sign on this
  sample. The point valuation was approximating this quantity, not making an error.

- **WITHDRAWN 2026-09-16b, the day it was raised — "the elite tier fails on a second independent
  axis".** It rested on each forecast cutting its own tiers, so the columns held 51, 68, 18, 19
  and 18 contracts and the spread across them was a change of population rather than the same
  contracts changing sign. On one declared grouping every column's top group is negative and the
  ordering of all five groups is identical in all five columns. The currency-shape reversal
  (straight against log) stands on its own evidence and is unaffected. Recorded rather than
  deleted: the earlier version was published.
- **NEW 2026-09-16b — the models disagree about WHO the stars are far more than about what a
  contract is worth.** Under each model's own tiers the top group holds 51 contracts for
  production's forecast, 68 for a flat trailing blend and 18 for the adopted candidate. Contract by
  contract the same models correlate 0.974-0.988 and agree on sign for 88-97%. Any category
  statement in the thesis therefore needs its membership rule declared in advance, or it is partly
  a statement about the classifier.
- **NEW 2026-09-16b — the elite group's direction is stable and its magnitude is not.** On a fixed
  grouping the top group is negative under all five forecasts but ranges -1.74 to -4.55 $M, on 18
  contracts, with no uncertainty estimate attached and no realised outcome scored. The term framing
  moves the same group by $8.76M to $9.70M between term-in and term-free, which remains an open
  judgement rather than an estimate.

- **NEW 2026-09-16, revised after fact check — long-horizon subgroup miscalibration, causes
  unresolved.** The measured statement, and the one for the write-up: nominal 80% ranges hold
  82-84% of outcomes overall but **61% for the 3+ tier five seasons out and 66% for players 22 and
  under**; 18.5% of played star seasons five out exceed their own page's 95th percentile against
  an intended 5%; participation probabilities are miscalibrated for those same groups
  (22-and-unders under-predicted at every horizon, 0.677 against 0.804 five out; 3+ 0.781 against
  0.883; 34-and-overs over-predicted 0.491 against 0.373 at the valuation season). **The
  respective roles of participation, games played, the rate forecast and selection are
  unresolved**, and a calibration table cannot resolve them. Selection is a plausible contributor
  but is not identified: the harness already keeps departed players as zero seasons rather than
  dropping them, and the aging curve already attempts a correction, so this is not simply the
  error from testing on survivors. Do not start another tuning cycle on this development sample.
  `40_DOCS/model_evidence/Coverage_Decomposition.md`.
- **NEW 2026-09-16 — the games forecast is a larger error source than anyone had noticed.** In a
  common-unit accounting that closes, the share of the schedule is the largest single component of
  the 22-and-unders' point bias three seasons out (-0.207 of -0.340) and the whole of the 3+
  tier's bias at the valuation season (-0.178 of -0.172). It has been treated throughout the
  rebuild as the quiet half of the rate-and-games pair. This is a measurement, not a ranking of
  causes; the substitution order decides where interactions land.
- **WITHDRAWN 2026-09-16, the day after it was raised — the causal reading of the coverage gap.**
  Nine claims are withdrawn in `40_DOCS/model_evidence/Coverage_Decomposition.md` section 5, among them
  that the three levers were ceilings (doubling the spread alone takes star coverage five out from
  60.8% to 88.3%, past every figure reported as a bound), that the gap was therefore three
  distinct defects, that the centre is the wrong lever for young players, that their bias was
  almost entirely participation (it is mostly games, and the original table compared four
  quantities in four different units), that the participation error was one-directional, that
  participation helped every under-covered group (this branch's own output printed two
  counterexamples while the sentence was being written), and that a flat Brier score shows
  subgroup errors cancelling, which is not how a squared-error score behaves. The star rate
  finding and the participation miscalibration survive. Recorded rather than deleted: the earlier
  version was published and read.

- **NEW 2026-09-15c — the 2027-28 ceiling: production calls it published, Thomas calls it an
  estimate.** `20_CODE/skater_forward_projection.py` and `20_CODE/goalie_value_engine.py` both
  carry 2027 = $113.5M, commented as a published 2025 MOU figure. Thomas's statement on
  2026-09-15 is that 2027-28 is estimated at about $113M and is **not confirmed**. Under D11
  only the valuation season's own ceiling is ever read and there is no 2027-28 page in the
  panel, so nothing currently priced depends on it — it becomes live the day such a page is
  built. The rebuild tree deliberately leaves 2027 out and extrapolates it at 3%, so the two
  cap tables now differ on one season. **Decision owed before any 2027-28 valuation is built or
  cited.** 2026-27 at $104.0M is confirmed and is in both.

- **NEW 2026-09-15c, revised after review — the band under-covers the two populations the model
  is already worst at.** At the stated 80% the 3+ tier is covered 0.608 five seasons out and the
  22-and-unders 0.663, while the 34-and-overs reach 0.977. The sharpest statement of it: **18.5%
  of played star seasons at five out finish above the 95th percentile of the shape their own page
  was fitted with**, where 5% is intended; 11.6% for the 22-and-unders. Two things are visible in
  the misses and **the share carried by each is NOT established**: the star middle sits at +0.51
  where the band's own middle is −0.11, which points at the star residual, and the star and young
  right tails reach +3.64 and +3.55 against a pooled +2.56, which points at the band. The
  diagnostic conditions on the player having played while coverage includes non-participation, so
  a whole component is outside it. **The band was not widened**: doing so would hide a known bias
  behind a bigger interval. Centre first, then re-measure the tails.
- **NEW 2026-09-15c, revised after review — three open items carried by the interval layer.**
  (a) The realized spread runs **0.94 to 1.11 times the fitted one across the seven development
  pages**. This is a description, **not an estimate of in-sample optimism**: each page's fitted
  and realized misses are different mixtures of seasons and players, and looking at the ratio
  cannot separate that from overfitting. An earlier version of this flag called the pooled 1.045
  a measured 4.5% of optimism, which it is not. **No inflation is applied and none should be**
  until an experiment that isolates overfitting is run. (b) The shape of a miss is **pooled
  across horizons**. The per-horizon table does not contradict it (5th/95th move from −1.85/+2.46
  at the valuation season to −1.55/+2.75 nine out, around a pooled −1.72/+2.56) but that is one
  sample's description, not a test. It is **not** poolable across tiers and ages, per the flag
  above. (c) **RESOLVED 2026-09-16d, and not the way this item expected.** It asked for separate
  rate and games bands so the simulation could draw them jointly. They are not needed: the quantity
  with a fitted spread is the season total GIVEN he played, and that miss already contains both a
  player who was healthy but worse and one who was as good but hurt. The joint object the
  simulation needs is (participation, conditional season total), and `npv_simulation.py` draws
  exactly that, so an exit on a path is now a zero rather than a product of averages. The existing
  production flag — first-season uncertainty zero, later uncertainty flat — is answered by this
  layer for the rebuild tree; it stays open for production itself, which still carries the old
  rule.
- **NEW 2026-09-15c — the predictive distribution's mean must be the point forecast, and once was
  not.** The scaled misses were kept uncentred and average about +0.10 because the shape is
  right-skewed, so the distribution's own mean sat up to 0.23 wins above the forecast column
  beside it. Every existing guard passed: the columns were untouched, and the zero-spread identity
  cannot see an off-centre shape because it removes the shape. **A simulation reads the mean, not
  the column.** Fixed by centring on the mean of the interpolated quantile function, with the
  amount removed (+0.0968 on the last development page) reported as a measured forecast bias
  rather than absorbed. Centring rather than moving the point forecast is a **choice**: treating
  the residual mean as a bias correction would change the forecast and move every score in the
  variant register, and belongs in the forecast's own phase. Revisit if the star-residual work
  moves the centre.
- **WITHDRAWN 2026-09-15c, the same day it was raised — "a one-season shock matters more at long
  horizons".** Raised on a test whose helper refitted the model on the perturbed data while its
  own text said the fit was held fixed, so it measured retraining and input response together.
  With the fit frozen the pass-through **falls** with distance, 0.23 at the valuation season to
  0.15 five seasons out, which is what theory expects. Recorded rather than deleted: the flag was
  published and a reader of the earlier state files will have seen it.
- **NEW 2026-09-15 — the elite tier is not identified, and the currency choice decides the
  headline.** Surplus at 2+ forecast wins a season is +$3.00M under a straight price line and
  −$0.78M under a log line, on 37 contracts (six above three wins). The log line beat the straight
  line out of sample by 0.81%, about $6,000 a contract, so the data marginally prefers the
  specification that reverses the finding. A named-player check makes the consequence concrete:
  under the log currency Connor McDavid at $12.5M is overpaid by $51M, and Kucherov, Marchand and
  MacKinnon are all bad contracts. **The straight line is primary for valuation on face-validity
  grounds and the log line is retained for price prediction, and that reversal is domain evidence
  overriding a marginal statistical preference, not a statistical result.** What can be claimed is
  that clubs get more surplus from good-but-not-elite players (half a win to two wins a season, 524
  contracts, holding under both currencies). What cannot is that elite production is underpaid.
- **NEW 2026-09-15 — the Stage 3 rejection of a curved price line was right for the wrong reason.**
  Curvature does appear once the market sample is dated at the signing rather than the contract
  start, which is exactly where the signing-date audit found the sample worst (58% of 3+ contracts
  signed before their trailing seasons finished). Any future curvature claim must use signing-dated
  forecasts.
- **NEW 2026-09-15 — inverse-probability weighting cannot fix the aging curve's survivorship.**
  A player retires because of the season we never observe, so the outcome causes the missingness
  and reweighting the survivors corrects the wrong thing; it moved the curve the wrong way at every
  age. The imputation approach states the assumption instead (a departing player was at about
  replacement) and works, but the result is a **bound on decline, not a point estimate**, and
  should be reported as one. The assumption matters enormously for fringe players (0.51 wins of
  curve movement across the sweep) and barely for stars (0.094), which is the right way round.
- **NEW 2026-09-15 — the aging level term is 89% measurement error if fitted naively.** Regressing
  the change from t to t+1 on the rate at t puts the same noise on both sides; the yearly change
  correlates −0.447 with the same-season level and −0.052 with the level one season earlier. Fitted
  naively the curve claims a 3-win 27-year-old loses 0.8 wins a year. The lagged level identifies
  it, and the effect that survives is real: a 3-win player at 35 declines nearly twice as fast as a
  0.5-win player. **Any level term in any curve in this project needs the same check.**
- **NEW 2026-09-15 — contract-export coverage tracks the calendar, and using it as a predictor
  teaches the model about the era.** Coverage of the players being valued runs 11% (2015) to 99%
  (2021) and 97% on the sealed pages. In the participation model the contract feature costs
  0.26%-0.91% rather than helping, because on early pages the unknown flag is an era indicator. It
  also means **a model leaning on contract state would do better on the confirmatory pages than the
  development ones**, the opposite of the usual direction, so a good confirmatory result would be
  partly a coverage artifact. Does not bear on Phase 4, where the contract is the object priced.
- **NEW 2026-09-15 — the WAR export's six components stop summing to the total from 2023-24.**
  Exact through 2022-23; from 2023-24, 97.9% of rows carry a residual that grows with the player's
  WAR (r = 0.79 forwards), about 2% of WAR at the median, largest 0.332 wins. Cause is vendor-side
  and unknown. The rebuild carries it as a seventh unallocated component, which the fit then shrinks
  entirely to the norm as carrying no signal. **Production reads the total so its levels are
  unaffected, but `component_persistence_test.py`'s covariance shares are computed over pairs
  including 2023-24 onward and carry the residual inside them; effect unquantified.** Not taken back
  to the vendor.

- **NEW 2026-09-13 — aging-curve coverage audit.** Full write-up: `40_DOCS/model_evidence/Aging_Curve_Coverage_Audit.md`. (1) 1,765 of 1,976 `flat_no_curve` skater pages were a labelling bug on one-season-left pages, value-neutral, fixed in `skater_forward_projection.py` v1.3; the D21 path-mix figures overstate curve misses. (2) Real misses are 211 pages (about 3%): 99 pages / 82 players rookie cameo (the short-first-season flag below, now counted), 68 / 41 never a 20+ GP season, 44 / 37 injury or demotion gap. (3) **Selection issue:** a player's first qualifying season never enters the comparables pool, so at age 20 only 34 of 87 defencemen with a 20+ GP season are eligible comparables (Q. Hughes, Seider, Sanderson, Letang absent), and at 21 Makar, Fox, Josi, Subban are absent. The young pool is selected on early arrival; direction of bias unmeasured. (4) The pool is thin where young contracts are priced: the league-wide position curve carries 78% of a 19-year-old defenceman's estimate, 31% at 20, 49% at 37. Three options listed in the doc; each changes the locked curve and needs a deliberate revisit with held-out error, a λ re-test and full-chain movement.
- **NEW 2026-09-14 — whole-chain sweep (`40_DOCS/model_evidence/Pipeline_Experiment.md`).** (1) A rolling pull-back of the starting point (fitted on seasons before each valuation) removes the level tilt on 2020-25 pages: bias +3.5% → −2.9% overall, +24% → −4% at 3+, WAR error −5.7%. The 09-13b star overshoot was the 2018-19 pages, where stars held their level. (2) **The exit hazard is estimated on the wrong population**: 10.6%/yr on all 10+ GP seasons against 5.3% among players holding a contract for next season, and the chain prices only the latter; it over-predicts exits at k≥1 (11.7% vs 7.0%). Fixing it alone worsens error because it had been offsetting over-projection; with the pull-back (L+H) every level is within 5% of unbiased and net NPV moves −$645M instead of −$1.2B. (3) Games played carry their own market price (~$2.1M for a full vs half season at the same WAR); with games in the line the price per win falls from $2.03M to ~$0.8M, so the production line charges wins for availability. A games-aware value line cuts relative error 6-12 points above 1 WAR but redefines value (D6-D9). (4) The market line is not tilted by level; contract length predicts cap hit strongly (−31% error alone, −39% in the best line with term, games, one-season flag and RFA; `market_line_search.py`). **Whether term enters the value line is a framing decision (corrected 2026-09-14):** one-year replacements each season (term-free; the term premium is a mispricing to measure) or one replacement for the remaining term (term in the line; the premium becomes fair value and aggregate NPV rises $3.3-4.1B). (5) Age in the starting-point pull-back (LB3A) keeps the tilt at zero and makes the package near NPV-neutral. All locked; nothing adopted.
- **NEW 2026-09-13b — the comparables blend is nearly an age-group average, and the best players are over-projected in season totals.** Effective comparables are ~92% of the eligible pool; a 3+ WAR/82 player's at-level comparables carry 8% of the weight. The pooled weight of 10 is not the cause (~5% share, every tier). Top 50 comparables with the pooled weight kept improved held-out error modestly and consistently; locked, so a candidate for the curve revisit only. On held-out careers, 3+ players' season-total projections run +0.46 to +0.62 WAR per season high (conditional on survival); the curve explains ~0.1 of it, the raw trailing valuation anchor the rest. **Confirmed in dollars in the production chain** (`npv_realized_by_tier.py`, in-sample, contract part only): no overall bias (+$0.04M per season), but value is over-projected for players valued at 1+ WAR and under-projected below 1, rising to +$0.98M per season (13.9%) for 3+ and +$1.49M (20.9%) for sustained stars; +$0.82M / +$1.21M without Gaudreau 2022. This is the production (value) side of NPV, not the salary regression: it overstates the best players' NPV. Back-test consequence: a trade of a star for lesser assets would be scored in the star side's favour by construction. **Fix test (same session, `40_DOCS/model_evidence/Anchor_Shrink_Test.md`):** pulling the starting point back (calibrated 2009-2017) removes the tilt and helps the middle of the league but overshoots stars, because forwards and newly signed stars have held their level better since 2018 (contract-start stars kept 89% vs 72% in 2009-17). Refitting the market line on pulled-back WAR changes nothing (the market already discounts recent runs) and together with the pull-back returns today's NPVs. **The star over-valuation is currency-dependent:** it holds when realized wins are priced at today's line, and largely disappears if they are priced per delivered win. The back-test's realized-value currency must be decided first. `40_DOCS/model_evidence/Aging_Comparable_Limit_Test.md`, `sessions/2026-09-13b.md`.

- **NEW 2026-09-14 — the aging curve's comparable side retains about a fifth of who the player is, and the ratio path amplifies what it removes.** Measured with `25_TESTS/aging_comp_weight_audit.py`, on synthetic age cells pending a real run; the bandwidth is a pooled within-position pairwise median that does not depend on the age partition, so it transfers, and it reproduces the 2.526 in the production docstring. (1) **Retention slope** — the share of a player's deviation from his position-and-age cell that survives into the comparable estimate — is 0.193 for forwards, 0.167 for defencemen, falling to 0.180 / 0.151 after the pooled weight. The anchor keeps 0.631 of a forward's deviation, and 0.637 is all that removing `SHRINK_K` entirely could buy. The kernel is near-flat by construction: `h` is the median pairwise distance of the whole cloud, so the Kish effective comparable count is 369 against a pool of 460 and the estimate is close to an unweighted cohort average. For a median elite target at 3.73 WAR/82 the comparable estimate lands at 1.58 and only 7% of the weight comes from players within half a win per 82 of him, against 37% for the `lo` band. (2) **The fixed pooled weight of ten is a level-blind red herring**: it is worth 4-5% at every level band, and elite players' similarity-weight sums are not deflated (median 194 against 236 for the mid band). Where it bites is thin **age** cells, already measured in the coverage audit above (78% at 19, 31% at 20, 49% at 37) — and elite players on eight-year deals age into that thin end, so the pooled term and (3) meet in the back half of a max-term contract, untested. (3) **The shrinkage does not cancel out of the ratio path, it is amplified by it.** `skater_forward_projection.ratio_path()` takes `base = levels[0]`, the mean-reverted level, and applies `l / base` to the player's unshrunk 60/40 raw-WAR anchor. The numerator's age-conditional deltas are in absolute WAR units and do not scale with the level, so a shrunken denominator steepens the projected percentage decline for exactly the players shrunk most, compounding over long terms. The module docstring's "we take only its SHAPE ... the units stay regression-native" holds only if the deltas scale with the level. **Direction of the net bias is not established** — the level shrinkage and the level-blind absolute deltas push opposite ways — which is what `25_TESTS/aging_elite_shrinkage_test.py` exists to measure. Nothing changed: `LAMBDA`, `SHRINK_K` and the bandwidth rule are locked, and any move is a deliberate revisit with a lambda re-test and full-chain movement. Full record: `sessions/2026-09-14.md`.
- **NEW 2026-09-14 — a supervisor-facing document points at the wrong lever.** `40_DOCS/Supervisor_Drafts/Data, Production, and Aging.docx` illustrates the pooled weight with comparable weights summing to twenty, then to five, implying the broad position-and-age average takes a third to two-thirds of the estimate. The measured share is 4-5%. The document is also silent on the retention slope, which is the quantity that actually governs how much of a player reaches his own projection. Correct before it goes further. This is the same class of defect as the first `40_DOCS` pass: written from a summary rather than from the script.

- **NEW 2026-09-14 — the discount rate and the cap-growth assumption are one constant, so a recovered club discount rate is not separately identified from D11.** `contract_npv.py` sets `G = CAP_GROWTH` (line 197) and `CAP_GROWTH = 0.03` (`skater_forward_projection.py` line 225), so g discounts and also grows the ex-ante ceiling path. The two cancel on the value term (D24) and the surviving `cost / (1+g)^k` is the model's entire credit for a flat cap hit becoming cheaper in cap-share terms. The size of that credit is set by g: an eight-year deal at a flat cap hit equal to its t0 value carries +$6.16M of NPV at g=3%, +$9.71M at 5%, and +$13.77M at 7.6%, holding survival and aging aside, against realized ceiling growth of 7.6%/yr from 2023-24 to 2026-27. **Two consequences.** (1) The 3% path compresses the model's reward for contract length, which is the channel the long-contract negative-NPV finding runs through, so part of that finding is a candidate g artifact. Stage 2 tested whether length belongs on the value side and found a decisive null; it did not test the growth assumption, so this is an untested competing explanation rather than a contradiction of it. (2) Under-crediting far-dated cap relief and clubs over-discounting the future leave the same residual in the same direction, so any attempt to recover club or era discount rates from trade data (`04_Discount_Heterogeneity_Sequence.md`) must sweep g at {3%, 5%, 7.6%} and report whether the ordering survives. D11/D17 are locked, so a change is a deliberate revisit; the sweep is the cheaper route and is sufficient to make the back-test result readable. Related: the published-ceiling flag below, which records the same constant from the level side rather than the term-gradient side.

- **NEW 2026-09-13 — D11 grows the cap 3% from t0 even where the future ceilings were already published.** For the 2025-26 page the path is $98.4M / $101.3M for 2026-27 / 2027-28 against the published $104.0M / $113.5M; the 2026-27 page projects 2027-28 at $107.1M against $113.5M. League minimums already use the published schedule, so the two sides of the floor treatment are inconsistent for t0 ≥ 2025. Context: ceiling growth averaged 3.4%/yr from 2015-16 to 2019-20, 0.6%/yr through the escrow-repayment years to 2023-24, and 7.6%/yr from 2023-24 to 2026-27. The level is back on the pre-COVID trend in 2026-27 (+1.2%) and only 2027-28 is clearly above it (+6.9%), so most of the post-escrow surge is catch-up. D11/D17 are locked, and g is also the discount rate, so any change is a deliberate revisit.
- **NEW 2026-09-13 — the contract being played is not gated on its signing date.** D28 gates extensions only. A contract signed after July 1 for the season about to start (late RFA deals, in-season signings) is on that season's page from July 1. Look-ahead on the cost side, small in days; unmeasured.
- **NEW 2026-09-13 — the 2026-27 page is built on the May 21, 2026 PuckPedia export.** Every July 2026 signing is missing, so the page holds 626 contracts against 850-900 on the others. Refresh the export and re-run `contract_npv_panel.py` and `player_dashboard.py` before reading that page as a league view.

- **Aging identity and yardstick test (2026-09-10).** The target-specific median-distance experiment found a career-key collision between Erik Gustafsson and Erik Gustafsson 88, including two qualifying seasons at age 23. Test-only exclusion from training and evaluation; production identity handling still needs review. The alternative slightly worsened errors. This is exploratory evidence from current reconstructed data and existing settings, with evaluation conditional on observed >=20-GP seasons. The full-era test admits other players' future seasons; a historical-window check removes those and reaches the same direction. It does not validate survival, dollar values, or the complete contract pipeline. Details: `40_DOCS/Aging_Yardstick_Comparison.md`. **Update 2026-09-13b:** production has no Gustafsson collision; `skater_value_engine.norm_name` keeps digits, so "Erik Gustafsson 88" is its own career. The 09-10 run used the standalone fallback cleaner in `aging_curve.py`, which strips digits. Open item is now the fallback's disagreement with the engine's cleaner, not the production identity.


- **VERIFICATION GAP, NOW COMPOUNDED (updated 2026-09-08).** The Stage 2-5 changes were never run
  locally or cross-checked the way Stage 1 was, and that gap is still open. It is now compounded:
  every script had its paths replaced on 2026-09-08 and nothing has been run end to end since. The
  2026-07-28 figures are carried on the reasoning that only paths changed, which is exactly the
  class of reasoning the reproduce-before-extending rule exists to reject. Until the player chain
  is re-run, treat every figure in this file as unverified on the current codebase.
- **Scripts wrote to the current working directory (found and fixed 2026-09-08).** Six scripts
  resolved paths relative to wherever they were launched, two of them writing load-bearing
  artifacts. This is the mechanism behind the stale duplicates found on disk, some predating the
  2026-07-28 rebuild by three weeks. Standing lesson: a stale duplicate is usually created by a
  script with a relative path, not by a person copying a file.
- **This file now lives on three surfaces (new 2026-09-08).** Local working folder (git-tracked),
  Dropbox `00_STATE`, and the Claude project. Local is authoritative and is now the git copy, so an
  edit made anywhere else is lost on the next pull. Update local first, refresh Dropbox from it,
  then replace the Claude project copy by hand. The project copy does not update itself and has
  already been found serving stale files twice.

- **NEW 2026-07-28 — the yield-curve tail versus the minimum tradeable unit.** The curve prices a pick in the 151-224 band at 0.00853 of the cap, roughly $0.81M. That number is the mean of a lottery: **the median outcome is zero, 74.5% of those picks produce nothing, and the top 5% hold 42% of the band's entire value across eleven cohorts** (round 1, for contrast: median $4.74M, 7.1% produce nothing, top 5% hold 16.3%). The same pick is also the *smallest unit of consideration a club can add to a trade*, since cash cannot be traded. Two readings are observationally equivalent in the pure-pick sample: either the tail is overvalued relative to what clubs treat it as worth, or the curve is right and clubs systematically undervalue late picks. Approximating the rebuilt steeper curve moves the implied discount only from 0.486 to 0.503, so **staleness is not the explanation**. This touches every back-test trade containing a small makeweight, which is most of them.
- **NEW 2026-07-28 — short first seasons lose the age−1 curve base.** Supersedes the Samoskevich note. The MIN_GP=20 panel filter excludes a short rookie cameo, so a player whose first season was (say) 7 games has no age-21 observation and any valuation basing at 21 falls through to flat. Direction is conservative, but it hits precisely the population the young-extension negative-NPV finding lives in. Needs a materiality count before the paper. **COUNTED 2026-09-13:** 99 panel pages, 82 players (see the coverage audit above).
- **UPDATED 2026-07-28 — the one-directional-corrections flag is now PARTLY ANSWERED.** The flag recorded that six of ten Stage 1 fixes moved values up and none moved them down, which is the kind of uniform sign a supervisor is right to be suspicious of. **The 2026-07-28 evening run is the first change set to move values DOWN:** median contract NPV fell from +$0.76M to +$0.32M and the distribution tightened at both ends (p10 −8.15→−7.97, p90 +2.97→+2.52), driven by the lower intercept and the tighter retention gate. Forwards fell, defencemen rose on the higher defence slope, and fringe terminal values fell hardest. Visible in named players rather than only in constants: Sandin (D) $12.67M→$14.22M, Samoskevich (F) $14.43M→$13.51M with terminal $11.12M→$10.44M, Rantanen (D) −$73.97M→−$73.18M. **This is direct evidence the corrections are not uniformly signed by construction, and belongs in the robustness section.**

- **Discount rate r — RESOLVED (estimated and locked 2026-07-05, D15-D18; stale flag text corrected 2026-07-14 on Thomas's confirmation).** Structure: survival-weighted value side (exit hazard from the panel by quality × age) + 3% cap-growth denominator, fundamentals-only — GM impatience deliberately excluded (D15) so the back-test can still detect over-discounting as a finding. Kept in this list as a closed record because every pillar's NPV depends on it; see Resolved Decisions D15-D19.
- **Value_t circularity** — the dollars-per-win rate is Bacon-derived, so the risk was "testing" the model against a yardstick made of the same vendor's material. **RESOLVED WITH STATED LIMITATIONS (primary validator run 2026-07-14; was Fatal → Important 2026-07-04).** The Phase 4b primary check executed: the Bacon-derived trailing projection correlates r=0.576 (n=6,027, stable across all nine seasons) with GV-adj, a metric with zero Bacon inputs, in win units with no dollar conversion on the outcome side. Three limitations are load-bearing for how this is cited: (1) it is **convergent validity, not proof the dollar level of a win is correct** — the test runs in win units by design and can only show the projection tracks an independent measure; (2) validation is **strong for forwards (r=0.648), partial for defencemen (r=0.302)** — the known structural weakness of shot-and-shift data on defensive value, to be stated wherever this result appears; (3) the claim is **no shared model or vendor, not no shared reality** — both metrics describe the same underlying games, and the paper must say so before a referee does. **Robustness leg RUN 2026-07-14 — Phase 4b is now FULLY CLOSED.** GV-raw confirms rather than merely fails to contradict: rebased r=0.609, zero-sum r=0.564, bracketing the GV-adj primary (0.576); all three validators land in a tight 0.56-0.61 band across all nine seasons, and the t+1 horizon degrades gently in all three. One honest note preserved: GV-raw correlates as well as or slightly better than GV-adj — explained by GV-raw retaining team-context signal that the RAPM adjustment strips and that Bacon WAR also carries; a finding about what each metric measures, not grounds to revisit the locked primary choice. Rebased-D at 0.442 is treated with caution (the rebase's documented offensive-D inflation plus deployment correlation), not cited as the best defence number. Still flag anything that would re-entangle the input rate and the outcome measure.
- **Look-ahead bias** — enforce the trailing-season rule (t-1, t-2) everywhere; flag any trade-season-row or current-vintage leak.
- **Selection bias** — trades happen only on mutual agreement, inflating apparent mispricing; no-trade counterfactual unobserved. Structural limitation (to be documented in the model overview).
- **Undrafted prospects are all on NHL contracts (LIMITATION, decided 2026-11-08, Thomas).** The prospect model values
  undrafted players with draft position at zero, and every undrafted player in the data has already signed an NHL
  contract, so the sample is selected on signing. Stated as a limitation; not investigated.
- **The chance of playing before 2019 cannot see contracts (LIMITATION, decided 2026-11-08, Thomas).** The contract
  export starts at 2018-19, so outcome seasons before it carry `contract_unknown` = 1 and no contract status. Stated as
  a limitation; those valuations are not read differently. (Unruled since 2026-10-05.)
- **Goalie playing-time endogeneity** — goaltender starts are allocated on perceived quality (weaker goalies get benched, stronger ones start more), which inflates naive season-to-season WAR correlations computed on the full population. Confirmed 2026-06-30: restricting to GP>=20 drops the goalie persistence correlation materially, and restricting further to contract-signing-anchored established goalies drops it further still, from r=0.30 down to r=0.08-0.09. Any goalie predictability/persistence statistic must state its population (full league, GP-filtered, or contract-signing-anchored) before being compared to another figure or cited in the paper.
- **Monopsony events** — NTC/NMC-forced trades are a separate back-test category, never residual mispricing. An UPPER BOUND was established 2026-06-30 (53 of 205 clean trades carry a clause-holder flag), but the **forced-trade detection rule is not yet implemented** — presence of a clause is not proof it caused the move.
- **Cap regime breaks** — flag long-term contracts from the 2020-2022 flat-cap window; they need the regime indicator.
- **Retention amendment (2025-26)** — the 75-day re-retention restriction changes third-party-broker strategy; flag any pre/post bridge.
- **Same-name collisions** — flag name-based joins touching Aho / Pettersson / Murphy / Anderson. Separately, WAR.csv merges two different players each under **Ryan Johnson** and **Nathan Smith** — left unmatched in the age join; exclude (don't disambiguate) until split by ID.
- **WAR_with_age.csv nhl_id pollution (2026-07-19)** — the age join's fuzzy/EP-fixed stages stamped **33 NHL IDs onto the wrong lookalike's rows** (Rick Nash carries Riley Nash's ID; Todd Bertuzzi carries Tyler's; Jeff Schultz carries Justin's). Any ID join through this file must require **name agreement** (the 3a linkage does). **COUNTS CORRECTED 2026-07-27 (item 1.8):** measured directly on the file, **23 identifiers carry more than one name, covering 217 rows and 47 players** — not the 33 / 322 / 69 the review recorded, nor the 113 / 36 recorded here previously. All three figures were in circulation; the measured pair is the one to cite. The guard is now built (`join_on_id_and_name()` in `age_join.py`, with a self-test that fires every run), so an ID-only join through this file raises instead of attaching the wrong player. Spillover: wrong birthdates on some of those rows feeding the locked aging curve and exit hazard — some genuinely mis-aged (Schultz aged 17, true 21), some age-correct. Likely immaterial to λ=0.55; audit of age_join.py is **Thomas's open call**.
- **Duplicated loader logic across two files (NEW 2026-07-27, found during item 1.5)** — `skater_value_engine.py` and `skater_forward_projection.py` each build their OWN copy of the season-WAR lookup rather than sharing one. Fixing only the value engine changed nothing downstream, because the projection is the file that actually prices contracts. Any future change to how season data is loaded, filtered, or de-duplicated MUST be applied in both, or it will appear to work and quietly do nothing. Same class of trap as the three historical stale-file incidents.
- **Corrections have run one way (NEW 2026-07-27)** — six of the Stage 1 fixes moved contract values upward and none moved them systematically down. Each is defensible alone; the pattern is what invites a question. Present Stage 1 as a set with a stated net effect in the robustness section rather than as separate corrections scattered through the methodology.
- **Qualifying-offer salary substitute (NEW 2026-07-27, item 1.10)** — ~25% of qualifying offers are computed from average annual value because no final-year salary exists, which switches off the CBA's 120%-of-cap-hit ceiling in exactly the cases it was written for. Direction: offer understated → control-year cost understated → **surplus overstated**. Now tagged in the output (`qo_salary_source`) and counted in the run log. Not fixable with current data; needs per-season salary coverage extended.
- ~~**Stage 2-5 review changes not locally verified (NEW 2026-07-28)**~~ — **CLOSED 2026-09-09.** All four are now run locally and reproduce: the new skater price equation (Stage 3 rate, in force through `skater_forward_projection.py`), the retention-calibration fix (Stage 4, 21.3%→27.0% buckets unmoved), the rebuilt draft curve (to the cent), and the Stage 2 length-term null test (`term_premium_test.py` — decisive null, every spec constant exact, value-side share 0.000). Not provisional any more. GV-raw robustness legs of the Stage 2 test remain an optional, un-run extension.
- **Checked 2026-11-24:** the pick curve keeps the two apart; the skater forecast does not (forecast_config.MERGED_WAR_NAMES
  holds only Ryan Johnson and Nathan Smith), and WAR_with_age gives the 2013-14 PHI row to the b.1992 player (NHL id 8476979,
  age 21). No traded valuation reads it (his trades are valued on the three seasons before pages 2019, 2020, 2022); it
  enters his 2015 and 2016 dashboard pages and one season of the forecast's training rows. **FIXED 2026-11-24 (Thomas:
  "Fix it"; `war_rows.py`)**: the row moved to "Erik Gustafsson 88" in age_join, player_season_table, skater_value_engine and
  exit_hazard; prospect_values.season_table still reads both as one (its name rule drops digits), read by no trade.
- **Erik Gustafsson = third WAR.csv merged name (2026-07-19)** — joins Ryan Johnson and Nathan Smith (13-14 PHI row is the undrafted b.1988 player; 15-16+ is the 2012-drafted b.1992 player). Standing rule applied: 2012 #93 pick excluded from the curve. Also: **Goalies_WAR splits traded goalies into one row per team per season** (78 duplicate name-seasons) — always SUM within name-season.

---

## Open questions (triaged)

**Sorted 2026-11-24 (Thomas: "go ahead with cleanup as recommended"). Nothing below is open now; each item's text is
kept as written.** No decision changed.
- Stated as limitations in the final paper (WORK_QUEUE item 8): league-average against team-specific value; forced trades
  and the cost of a clause (two items); in-season production not used before a trade (the model values once a season);
  point-in-time data (one current download of WAR and of the NHL-equivalence factors, a look-ahead not measured).
- Settled by later work: outcome measurement (the window decided 2026-10-20; playoffs a stated limitation); long deals past
  UFA eligibility (a terminal value only follows an RFA expiry: `rfa_terminal_value.py`, guarded in `backtest.py`);
  replacement level by position for goaltenders (their own price line since 2026-10-21); LTIR (relief modelled 2026-10-20).
- Closed 2026-11-24 with the parked list: the v3 WAR-to-cap-hit report (superseded by the price line); the league-minimum
  floor stress test (dropped).
- Moot: the negative-anchor backcast and the mean-reversion weight (xNPV 0, archived 2026-10-02); PuckPedia's early trade
  coverage (the declared window reads CapFriendly's `trades.db` from 2017-07-01; PuckPedia's trades are used only after
  2022-03-28); slug normalization.
- For the write-up, not the model: the efficient-market null (the results that are not findings).
- Optional, not pursued, none blocking: a player-specific discount rate, cap-inflation shocks, contender against rebuilder
  value, signing bonuses, the ELC slide.


**[DROPPED 2026-10-04, Thomas: belonged to xNPV 0, archived. xNPV 1 reads only the aging curve's
yearly changes, from which the 55/45 level cancels.] IMPORTANT — should the mean-reversion blend
weight vary by player type? (new 2026-08-28.)**
Lambda is locked at 0.55 and applied universally to every skater. It was recovered by player-split
cross-validation on the pooled panel, so it is the single weight minimising average held-out error,
not a weight tested for whether it should differ by quality tier, position, age, or career stage.
Raised verbally in the supervisor meeting and previously unlogged anywhere. The question has real
content: a star with a long stable record arguably warrants less shrinkage toward the comparable
norm than a fringe player with two noisy seasons, and the current design gives them the same.
Resolving it means re-running the cross-validation within strata rather than pooled. Any change is
rate-adjacent, since the anchor feeds the projection that feeds the price equation. Not started.


**Fatal**
- *(none open)* — the discount rate r, the sole Fatal item since 2026-06-30, was **estimated and locked 2026-07-05** (Phase 1a; D15-D18). Structure: survival-weighted value + 3% cap-growth denominator, fundamentals-only, exit hazard estimated from the panel. See Resolved Decisions D15-D19 and the Work Queue Phase 1 block. No Fatal-tier open questions remain.

**Important (new 2026-07-28)**
- ~~**Stage 2-5 review changes not yet locally verified.**~~ **CLOSED 2026-09-09** — all four ran locally and reproduced (Stage 3 rate, Stage 4 retention, rebuilt draft curve, Stage 2 `term_premium_test.py` decisive null). See the DECISIONS.md verification-gap entry and the v3.3 change-log line.
- ~~**Scripts and run logs stale relative to two full sessions of changes**~~ — **CLOSED 2026-07-30.** The risk was real and it fired at least twice: a chat read the superseded OLS constants out of the project mirror during the Lane Hutson session, and the project was still serving the pre-rebuild draft curve plus output from a rejected goalie patch. The Claude project no longer holds model outputs or scripts at all; it holds only decision-cadence files. Scripts live in Dropbox `20_CODE/` and are attached per message when worked on.

**Important**
- Value_t circularity — **FULLY RESOLVED 2026-07-14** (primary + robustness legs both run; see Standing Flags for results and the three citation guardrails). The paired validator design executed in full: GV-adj 0.576, GV-raw rebased 0.609, GV-raw zero-sum 0.564 — three affirmative answers in a tight band. Moves to the Decision Log; kept here one cycle as a closed record.
- League-average vs team-specific value: the residual blends mispricing with team-fit premiums, private-information rents, and monopsony. Empirical separation is an open back-test design problem.
- Forced-trade detection rule not yet implemented. UPPER BOUND established 2026-06-30: 53 of 205 clean trades carry a clause-holder flag, but presence of a clause is not proof it caused the move.
- **No data path yet for the NTC/NMC friction-cost discount** (carried forward from the retired `00_Immediate_Work.md`, 2026-07-29). This is headline contribution one and the only one still data-blocked: the cap-space.com scrape produced clause *coverage* but nothing yet supports a revealed-preference estimate of what a no-trade/no-move clause costs an asset. Distinct from the forced-trade detection rule above — that's about identifying which trades a clause caused; this is about pricing the clause itself. Self-contained, parallelisable with Phase 4c retention pricing.
- **In-season production is not used before a trade (NEW 2026-09-13).** The model re-values once per season, so a trade in game 81 is valued on the page built before that season began. Phase 4a-ii splits realized season value around the trade date; it does not update the forecast. The obstacle is identification, not effort: Bacon WAR exists only as season totals, and scaling the finished total by pre-trade game shares uses post-trade games (look-ahead). An in-season update would have to come from Game Value alone, which needs a scoped exception to single-provider discipline and is weak for defencemen. Proposed, not decided: keep the annual clock as the main specification and run a GV-based in-season anchor as a robustness leg.
- Point-in-time metric availability: single current-vintage export, no archived season snapshots. The 2018 window limits but does not remove look-ahead. The constraint Karl is most likely to press; mitigated, not solved. (Added 2026-10-18, the bug sweep: the same holds for the prospect model's NHL-equivalence factors. `nhle_temporal.csv` is one download (2026-05-24) of Bacon's era-varying factors, and a season's factor is estimated partly from later seasons, so a prospect valued at a trade reads a factor that was not available then. Not measured.)
- Long-term deals crossing UFA eligibility need separate terminal-value handling.
- Outcome-measurement design: the realized-outcome window and playoff-vs-regular-season weighting are not fixed (a Cup rental != a seven-year accumulator).
- Efficient-market null not yet stated as a possible finding (Work Queue Phase 6).
- Trade-data completeness: the PuckPedia trades export has only one 2017-18 trade (earliest 2018-06-23); realized sample effectively runs 2018-19 -> 2025-26. Intended window is 2017-18 — verify against PuckPedia and re-pull the early window before finalizing the sample (low priority).

**Important (new 2026-07-05)**
- **`WAR_AAV_Regression_Report_v2` is superseded** (see Phase 1b decisions D6-D9): its headline numbers pooled goalies into the skater sample, undocumented. A v3 report restating the skater-only rate, the market-distinctness result, and the regime finding is owed but not yet written — flag if anyone (including future Claude sessions) cites v2's RFA/UFA-distinctness or flat-cap-break figures as current.
- **Value_t floor at league minimum (D10) is implemented but not yet stress-tested** against the back-test: whether floored seasons behave sensibly inside a multi-season NPV (once Layer 2/1d exist) hasn't been checked.

**Important (new 2026-07-27, from the Stage 1 work)**
- ~~**The 83 never-played goalie rows**~~ — **CLOSED 2026-07-29 (evening).** The fix is applied and verified; see the v2.9 changelog entry. What follows is the history, retained because the attribution was wrong twice and should not be re-derived. **SUPERSEDED first on 2026-07-29 (afternoon):** The figure of 83 could not be reproduced from the files: the `no_observed_war_history` tag covers **748 rows and 286 players**, with 203 rows carrying a blank trailing figure. Re-derived, and the underlying defect turned out to be a **missing cascade branch** rather than a pricing choice — a goaltender with no t−1 season but a usable t−2 or t−3 fell through to the no-history branch, which is how Carey Price, Corey Crawford, Ben Bishop, Spencer Knight, and Carter Hart were all tagged as never having played. `patch_goalie_stale_anchor.py` was written to fix it and **has not been run.** It hard-codes `GOALIE_LEAGUE_AVG = 2.189172466` first (the constant had to be broken loose before the rows it reads from could be repriced; alpha/beta are NOT hard-coded and refit identically to twelve decimal places), then adds `STALE_TARGET = 0.650` and `STALE_GATE = 0.312`, then the cascade branch, then the target routing. **Two live items replace this one:** run the patch, and decide the 93 cascade-gap rows (the session that produced the script ended waiting on that decision). Nothing downstream of the goalie branch should be regenerated until the patch runs.
- **Negative-anchor backcast at k=1 slipped after the curve rebuild** — the curve now trails hold-flat by 1.4% at one year out for negative anchors (n=233), where it previously led by 0.2%. It still wins clearly at k=2 (+5.2%) and k=3 (+8.0%), and D12 v3's evidence base is unaffected, so no action taken. Watch it if the population grows.
- **Review Stages 2-5 — RESOLVED 2026-07-28, moved to Resolved Decisions.** All items closed; see the "Player Model Review — Stages 2-5" block. Kept here one cycle as a closed record, per the project's convention for recently-resolved Important items.

**Optional**
- Single discount rate vs player-specific risk (does a 36-year-old carry the same r as a 24-year-old?). NOTE: assumed a baseline r already existed -- see the new Fatal item, r has never actually been estimated at all yet.
- Cap-inflation shock handling beyond the flat-cap regime indicator.
- Contender vs rebuilder marginal-win value.
- Signing-bonus structure / front-back-loading (absent from data; equal-AAV contracts valued identically).
- LTIR as a strategic asset (currently only a dead-cap accounting effect).
- ELC slide rule (extra team control not cleanly captured by the 3+4 window).
- Replacement-level variance by position (position-blind intercept may understate a #1 goaltender).
- Slug normalization pre-flight feasibility.
- Left-truncation — **RESOLVED 2026-07-19 (D25):** fitting cohorts 2007-2017, complete D+9 windows only; 2005-06 dropped rather than backfilled.

---

## Resolution record & remaining housekeeping


*Conflicts raised 2026-06-30 were resolved by Thomas the same day:*

1. **Back-test window** — intended **2017-18 onward** (Thomas to verify and, if needed, re-pull the missing early window; low priority). Data currently effectively begins 2018-19.
2. **ELC valuation** — resolved: **only RFA and UFA regressions exist.** ELC value = project production, price it at the RFA rate (what they would earn as an RFA), then subtract the slotted ELC cost. ELC is folded into the RFA regression; no separate ELC rate. (Reverses an early, abandoned line of thinking.)
3. **The `..._Paper_v6` file** — it is the model **overview / scoping document**, not a manuscript. Out of date and being replaced. No paper is written until the model is built.

*Remaining housekeeping (refreshed 2026-07-28):*
- The items (a)-(d) below this line as of v2.5 were all applied to Craft successfully on 2026-07-27 (the "Craft connection issue" session reconnected and pushed the full Stage 1 update set across seven hubs). That entry is now historical.
- **Craft is unreachable again this session (2026-07-28)** — same intermittent failure mode noted in at least three prior sessions (2026-07-03, 2026-07-05, 2026-07-27 before reconnecting). Craft therefore does not yet carry the Stages 2-5 closure (new rate, retention fix, rebuilt draft curve) documented in this file's v2.6 update. A paste-ready `CRAFT_UPDATE_2026-07-28.md` has been prepared covering: Decision Log (Stages 2-5 close-out entry), Player Model Progress Log (item-by-item narrative), Standing Flags (local-verification-gap flag), Open Questions (verification gap + script staleness, both new Important items), Work Queue (review roadmap fully closed), Regression Results (new skater rate), and the Draft Picks Progress Log (rebuilt curve). Apply next time the connector is reachable.


## Repository review follow-ups recorded 2026-09-09

- **Qualifying-offer effective-date mismatch (supervisor-detail pass):** the official 2025 NHL/NHLPA MOU item 1 starts September 16, 2026; item 32's revised QO bands state no earlier start. `rfa_terminal_value.py:qualifying_offer()` switches on `offseason_year >= 2026`, i.e. summer 2026, before that date. Review/correct the timing or document a transitional basis before describing it as verified legal implementation. Fuller Doc 3 records the discrepancy; no code or locked decision changed. Primary source and checks in `sessions/2026-09-09g.md`.

These are newly identified review items, not changes to locked decisions. Detailed evidence and proposed document language are in `40_DOCS/Repository_Review_and_Doc_1_Edits.md`; scope and checks are in `sessions/2026-09-09c.md`.

- **Draft Rule B position mismatch:** `draft_yield_curve.py` uses the position-specific slope for value but the forward slope for trailing cost. Source mismatch confirmed; aggregate effect unmeasured. The primary Rule A curve is separate. Review and rerun the sensitivity comparison before citing its small difference as settled.
- **Aging self-exclusion is incomplete at the global layer:** target-player direct comparable weights are zero, but global levels/deltas include all careers and enter shrinkage. Actual-method synthetic check confirms the dependency. Real-panel materiality is unmeasured; Docs 2/5 should not claim no own-future contribution anywhere.
- **Surplus ratios and the null need deliberate review:** common gross-value changes do not generally cancel after subtracting fixed costs; near-zero/negative denominators are problematic; exchangeable positive sides do not imply ratios average 1. The locked comparison statistic remains unchanged pending a deliberate decision.
- **Game Value validation wording:** construction without Bacon differs from validation on unseen games. Final xG refits on all regular seasons. Raw and adjusted validators share source data. Midseason allocation remains unimplemented and needs a signed/near-zero-total rule.
- **Docs 2-5 rewrite completed 2026-09-09:** these qualifications now appear in the explainers; model fixes remain open. Additional code-grounded checks surfaced in the rewrite: draft cameo costs and floors scale by GP/82 but the value intercept does not; skater projected contract years receive an expected-floor uncertainty correction that terminal and goalie years do not; qualifying-offer costs use timing proxies and salary fallbacks rather than reconstructing actual negotiated renewals. Effects are unmeasured. See `sessions/2026-09-09f.md`; no locked decision reopened.

**Stability-test scope clarified (2026-09-10d):** The 0/16 forward and 1/16 defence era counts come only from observed within-player WAR/82 changes. aging_split_sample.py's docstring also describes comparing fitted pooled profiles, but that leg is unimplemented. Supervisor Docs 2 and 5 now state the implemented scope; the results do not measure the effect of full-panel estimation on historical valuations.

- **2026-09-10f:** Control-year qualification survival starts at one in rfa_terminal_value.py; contract_npv.py adds discounted adjusted terminal surplus without multiplying by signed-contract survival. D14(c) deliberately avoids using both annual gates in control years, but the effect of departure before expiry has not been isolated. Docs 3 and 5 now explain this behavior; no model change. The pooled term-test null also coexists with a small positive forward-subgroup coefficient, now preserved in both explainers.

**2026-09-15b — two flags from the rebuild review, one closed and one open.**

*Closed.* The shortened-season units defect in the rebuild tree: the per-82 rate was taken from
the D20-scaled total and so carried the schedule adjustment twice, which broke the season
identity by 82/70 in 2019-20 and 82/56 in 2020-21 and, more damagingly, put rates from those
two seasons on a different scale from the rest, contaminating every trailing anchor that blends
across the boundary. Repaired and asserted. This was a rebuild-tree defect only; the production
chain does not build a per-82 rate this way.

*Open, and it is an identification flag rather than a bug.* The rebuild's market holdout is
spent. Both market runners swept contract start years 2018 through 2025 on every development
run and selected on each year they touched, including the years the forecast side was
reserving. Sealing the pages and not the cohorts was never a split sample. No market result on
a 2022 to 2025 start cohort can be presented as out-of-sample. The forecast holdout is believed
intact on the evidence of the code and the reports, and is now recorded rather than
reconstructed. See `40_DOCS/model_evidence/Holdout_Inventory.md` for the decision owed.

**2026-09-15b — a published improvement figure that did not reproduce, and now does. RESOLVED
the same day.** Raised when the rebuild's improvement over the flat benchmark at five seasons
out came out at -23.6% against the -43.5% published in `Phase5_StressTests.md`, and recorded
then as not reproducible rather than as a correction, with age coverage named as the likeliest
cause. That was right. The birthdate join takes PuckPedia plus an Elite Prospects file, the
Elite Prospects file was missing, and coverage was 69.2% against the 98.3% on record. With the
file in place coverage is 98.346% and the published figures reproduce exactly: **-15.8% at the
valuation season and -43.5% five seasons out**, both to the decimal. No published figure was
wrong and nothing needs re-deriving.

Two things worth keeping from it. First, a thin age join starves the aging model specifically,
so a coverage shortfall shows up as a shrunken improvement rather than as an error, which is
the kind of failure that looks like a finding. Second, and this is the standing part: **the
rebuild tree has a silent dependency on a source file that is not in the repository and whose
absence degrades results without failing anything.** The birthdate builder takes the Elite
Prospects file when it exists and proceeds without it when it does not. It should say which
coverage it achieved and refuse to proceed quietly at a materially lower one, in the same way
the horizon and grid guards now refuse rather than default.

**Still open, and unchanged by the above: every one of these figures is measured against the
flat-carry benchmark, not the live chain.** The comparator finding stands in full.

**2026-09-15b — the star residual is inverted, not repaired.** Measured against the live chain
on development pages, production over-projects a three-win player by 0.68 wins a season and the
rebuilt chain under-projects him by 0.57. The magnitude is 16% smaller and the sign has flipped.
Under-projection is the safer direction for a surplus estimate on an expensive player, but any
claim about star contracts still rests on a forecast wrong by more than half a win a season.
Earlier reports describe this residual as an over-projection, which it no longer is. Do not add
model flexibility to chase it without re-reading the sign first.

**2026-09-15b — young players are where the rebuild does least.** Both chains under-project
players 22 and under, production by 0.39 wins a season and the rebuilt chain by 0.25, and the
rebuild's error advantage on that band is 2.6% against 53.8% at 34 and over. The negative-NPV
finding on early extensions lives in exactly this population, and the direction of the error
pushes against that finding rather than supporting it.

**2026-09-15b — the below-replacement gain was an artifact, and is withdrawn.** The rebuild was
reported as improving on production by 28.6% for below-replacement players. That figure came from
a production adapter that multiplied negative anchors along a decay path, where locked decision
D12 projects them to replacement. Against production's actual rule the improvement is 2.6%. Any
claim that the rebuild fixes the pricing of below-replacement players should be treated as
withdrawn until something re-establishes it.

**2026-09-15b — on young players the rebuild is now slightly behind production.** Against the
corrected comparator, players 22 and under show a 0.4% increase in mean absolute error, against
the 2.4% improvement reported earlier. Both chains under-project that band, production by 0.34
wins a season and the rebuilt chain by 0.25. This is the population the negative-NPV finding on
early extensions lives in.

**2026-09-15b — a general lesson worth keeping.** Two of the four P1 defects in the verification
were the same mistake: reimplementing a production rule that could have been called. The adapter
restated the anchor and the multiplier, and both restatements were wrong. Where a comparison
against production is the point, call production.

**2026-09-15b — dating the market at the signing costs the first two years of the sample.** A
price line fitted only on earlier signings needs earlier signings to exist. The first quarter
with enough of them is 2017-10-01, so 275 contracts signed before that cannot be priced at all,
and every named illustration from 2016 is gone with them. This is the repair working rather than
failing, and it is a real restriction on what the dollar side can speak about. Any future request
to "get the 2016 cases back" is a request to reintroduce the look-ahead.

**2026-09-15b — twice now a check has been written too close to the fix to fail on it.** Check 12
asserted the two properties a broken adapter still had. The extrapolation invariance check kept
horizon five in both of its requests, which was the one horizon that made the remaining defect
invisible. Both passed while the defect stood. A check should be run against the code that
preceded it before it is trusted, and where that is impossible it should be varied along the axis
the fix acts on.

**2026-09-15b — three passes running, a claim in prose outlived the code it described.** The
comparator was called today's chain after it stopped being production's forecast; the adapter was
said to import production's rules while it restated two of them; the named table said one price
line while fitting two. Each time the code moved and the sentence stayed. The rule that follows:
where a paragraph asserts a property of a calculation, name the check that holds that property in
the paragraph, so the two are edited together or not at all.


## The remaining-term rule sets the level of every traded contract's value (found 2026-11-12; open for Thomas)

A contract season is priced on the term remaining at the valuation date (directive 4 as built: `contract_npv.py` v2.1,
`skater_forward_projection.py`), while its cap hit was set on the whole term. A contract fair at signing with T seasons,
valued with R left, is therefore short by gamma x R x (T - R) of a cap ($0.851M a season per year of term run down, at the
2025-26 cap) with no change in the player. Measured (`25_TESTS/contract_value_by_age.py`, session 2026-11-12): multi-year
contracts average -$1.77M one season after signing and -$7.82M four seasons after, and the rule's shortfall alone gives
-$1.88M and -$7.71M; the 938 traded skater contracts sum to -$1,079M as valued and to about +$285M with each season
priced on its contract's original term. The back-test's outcome uses the forecast's term, so it carries the same
shortfall: outcome minus forecast is unaffected, but the level of both is. Findings that a club acquiring a player
comes out behind (age 28 to 31, defencemen, deadline rentals, clause players, cap dumps, picks and prospects for
players seen from the other side) are stated at this level. An approximate adjustment shrinks them and reverses none
of the four protocol groups checked. Not decided: whether a mid-contract season is priced on the remaining term, the
original term, or no term.

Update 2026-11-15 (`25_TESTS/term_quality_test.py`): longer contracts out-perform their signing-dated forecast by
$0.08M to $0.17M a season per extra year of term (statistically significant at the 5% level in a contract's first and
second seasons, with the forecast, position, signing status and age held), against the $0.851M the term premium pays:
a tenth to a fifth of the premium is quality the forecast misses. The remaining-term rule is the closer of the two;
the original-term sensitivity overstates mid-contract players. Still Thomas's choice.
Decided 2026-11-15 (Thomas: "Keep term left"): the model keeps the remaining-term rule; the original-term run is reported
as a sensitivity (an upper bound). Closed.

## The lockout season counted as 82 games in the player forecast (found and corrected 2026-12-23)

**Corrected, 2026-12-23** (Thomas: "just use the correct model ... just use the correct numbers"). 2012-13 is on its 48-game schedule
in every live script (82/48; 48 games for shares); the switch `XNPV_LOCKOUT_SCHEDULE` is gone. Two things came with it:
- **The goaltender pull toward the league average is 60% (was 65%)**: the model's rule is the lowest cross-validated error, and on the
  corrected data that is 60%, barely (RMSE 2.7550 against 2.7554). A goaltender WAR is priced at 1.887% of the cap (2.138% before).
- **A goaltender's share of games the season before**, in his chance of playing, was divided by 82 in all three shortened seasons
  (`contract_npv.py`, found when Thomas asked "everywhere?"). It now uses each season's schedule (`GoalieProjector.games_share`).
Whole chain re-run on this desktop into `30_OUTPUT/_lockout_corrected` (`python 25_TESTS/lockout_sensitivity_run.py corrected
--restore-clauses`; the two clauses whose CapWages pages are only on the laptop restored from the record), compared with the old model
by `lockout_sensitivity_compare.py`. The old model rebuilt here still gives all 844 Findings figures back within 0.0005. Results:
- The four findings hold (trade-day xNPV, realized NPV, % of the cap): clause -1.76, -2.73; aged 28 to 31 -1.18, -1.73; defenceman
  -0.79, -1.58; former top-10 pick -2.07, -2.54. All hold on the seasons played; after March 2022 the same pattern as before.
- Crossing 5% in one measure, so not findings: goaltender, realized (-1.45, p 0.055 to 0.038); two seasons left, trade day (p 0.052 to
  0.0496). Any player rule: defenceman, trade day (p 0.048 to 0.051). Six characteristics, not four, are significant on one value only.
- Star value $18.29M to $17.10M (19.15% to 17.90% of the 2025-26 cap). Its rise across drafts no longer rests on 2015 and 2016 alone:
  1.68% of the cap a draft (p = 0.003), 1.12% without them (p = 0.0505; was 0.83%, p = 0.155). Paragraph reworded; Thomas to accept.
- Pacioretty -3.03 to -3.08, Tatar -6.93 to -7.10, Suzuki 4.34 to 4.14, the pick 1.01 to 0.95 (% of the cap).
- Forecast errors: start 1.1506 and one to five ahead 1.3569 unchanged; games share 0.2652 to 0.2597; season WAR 0.8054 to 0.8068;
  chance of playing (log loss) 0.4000 to 0.4058. The last comes from 2015-16 valuations of players who left after 2012-13: their games
  share used to read low, which happened to suit players about to leave.
- OPEN for Valuing Players, Section 1: seasons since debut is no longer significant in the games-share regression in 10 of 13 seasons
  ahead (3 of 13 before). Tested 2026-12-28 (`25_TESTS/games_share_debut_test.py`): without it the season WAR error is 0.8065, compared with
  0.8068, and no worse in 99.95% of redraws, so the 2026-10-21 rule would drop it. The mean change is 0.002 wins a season. Not changed;
  Thomas decides.

**The test before the decision, kept as run** (the pull held at 65%, the goaltender games share not yet fixed):

`forecast_config.PRORATION` and `SEASON_LEN` (and `skater_value_engine.PRORATION`, `goalie_value_engine.PRORATION`) rescale 2019-20
and 2020-21 only (D20). 2012-13 was 48 games, so its average games share reads 0.421 (about 0.71 around it), and the games-share
regressions carry it: the seasons-since-debut coefficient four seasons ahead in the 2018-19 estimation is 0.0526, 0.0069 without that
season; 19.5% of skaters are forecast at a full 82 games there, 0.3% without it. The draft side has used 82/48 since 2026-10-09.
Sized in memory (`25_TESTS/lockout_season_sizing.py`; its assumptions are in its docstring): traded players' contracts move by
-0.008% of the cap on average, 0.030% in average size, 0.064% at the 90th percentile, 0.84% at most (Ryan Ellis, 2021). That sizing left out control
seasons and what the correction does to the other models; the run below has both. No record says 2012-13 was left out on purpose. Correcting it touches D20 and moves every chapter's figures.

**Run on the whole chain, 2026-12-23** (Thomas: "Yes, test it"), 2012-13 on its 48-game schedule beside the model as it stands
(`25_TESTS/lockout_sensitivity_run.py`, compared by `lockout_sensitivity_compare.py`; `XNPV_LOCKOUT_SCHEDULE=48`):
- Baseline check: the model as it stands, rebuilt on the desktop, gives all 844 figures of the Findings file back within 0.0005.
- The four findings hold, none moving by more than 0.02% of the cap. Nothing in the main regression gains or loses finding status.
  Two coefficients cross 5% in one measure only: goaltenders, realized (p 0.055 to 0.050, main player rule); defencemen, trade day
  (p 0.048 to 0.051, any player rule).
- The star value falls 6%, $18.29M to $17.20M (19.15% to 18.01% of the 2025-26 cap; its standard error is $1.74M). Nearly all of it
  comes through the forecast-consistent arbitration cost of control seasons. By season since the draft: 18.16 to 17.22, 16.53 to 15.69, 9.65 to
  9.30, 2.68 to 2.66. The star value knowable at each trade moves more: from 18% to 25% less for the picks than the pooled one.
- Traded players: mean -0.02% of the cap, mean size 0.03%, 90th percentile 0.07%. Largest: Ryan Ellis -2.11, Ryan O'Reilly -1.64,
  Patrik Berglund -1.08. Pacioretty -0.05, Tatar -0.17, Suzuki -0.20.
- Trade-day value as a predictor: slope 0.749 to 0.750, favoured side right 56.9% to 56.6%, R-squared 0.309 both ways.
- Market value regressions re-estimated: skaters 1.751% to 1.744% of the cap a win; goaltenders 2.138% to 2.157%. The goaltender pull
  toward the league average would be re-estimated at 60%; 65% was held, so adopting the correction carries that decision too.
- 365 of the Findings file's 818 decimal figures differ at two decimals.

## PuckPedia's arbitration eligibility mark appears to follow the contract's outcome (found 2026-12-29; RESOLVED the same day: the model counts eligibility from games)

The model takes eligibility from PuckPedia's mark on each contract (1 = every control season, 0 = from the second).
`25_TESTS/arb_eligibility_check.py` counts professional seasons from NHL games and the AHL and ECHL cache and compares, on
skater contracts ending 2018-19 to 2025-26 (1,969 of 2,585 can be counted). Where the club qualified the player, count and
mark agree on 90.2% of 1,640. Where it did not, they agree on 26.1% of 329: most had enough seasons and are marked not
eligible. So a valuation dated before the expiry reads something recorded after it, and the first control season of a player
later let go is costed at the qualifying offer alone, which is too cheap. A count would use only what was known at the trade.
Not changed: a model change is Thomas's call, and the size of the effect on trade values has not been measured.

**Resolved (Thomas, 2026-12-29: "Yes, switch it").** `20_CODE/arb_count.py` counts his professional seasons known at the valuation; the skater
and goaltender control seasons, the rights and the back-test's outcomes all read it. The mark stands only for a player who cannot be counted
(25 of the 596 readings behind the back-test to March 2022). The model on it was `30_OUTPUT/_model_2026-12-29b`; `_model_2026-12-29c` since the drafted players are counted the same way. The 2026-10-13 reason for accepting the
mark (a count without AHL games came too late) no longer applies. What is left: the pick curve still counts NHL games alone (WORK_QUEUE 5).

**Measured 2026-12-29 (Thomas: "Measure it"), before the switch.** `25_TESTS/arb_count_run.py` runs the trade chain
and the back-tests with eligibility counted from professional games (NHL, AHL and ECHL) known at the valuation; run with the mark instead, it
gives the model's five extended outputs back exactly. `arb_count_compare.py --findings` compares.
- Trades to March 2022: 27 of 646 players' values change (24 down, 3 up; median change 0.21% of the cap, largest 2.57%, Ryan Hartman 2018).
  5 of 567 trades change which club is ahead. Players later not qualified fall 0.13% of the cap on average, those qualified 0.03%.
- All trades to March 2026: 41 of 1,242 values change; 6 of 1,085 trades change which club is ahead.
- Findings: the same three characteristics meet the rule (trade-day xNPV and realized NPV, % of the cap): contract clause -1.77 and -2.79
  become -1.74 and -2.75; age 28 to 31 -1.22 and -1.85 become -1.16 and -1.78; former top-10 pick -2.03 and -2.51 become -1.99 and -2.36.
  Age 28 to 31 is still the only one that holds in both measures after March 2022. No coefficient moves by more than 0.23 of its standard error.

## Restricted free agents may be priced differently in the market value regression (tested 2026-12-30; left out by decision)

One set of coefficients prices every contract. On the 2,577 contracts a dummy for restricted free agents alone is not significant (p = 0.221), because players let go by
their clubs before unrestricted free agency are paid less and sit in the comparison group. With a dummy for each group (`25_TESTS/player_chapter_checks.py` v1.0) restricted free agents are paid 0.235% of
the cap less a season (p = 0.003), early unrestricted free agents 1.108% less (p < 0.001), and the other players' market values are 0.111% low.
**Decision (Thomas, 2026-12-30):** not added, "because of bargaining power dynamics". Valuing Players says so in one short paragraph;
do not lengthen it. If Karl asks, these are the figures.
