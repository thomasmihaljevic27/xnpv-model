# LESSONS.md: the incident record behind CLAUDE.md's rules

Each entry below is a rule that was learned the hard way, with the date it happened and what Thomas said.
They were moved here verbatim from CLAUDE.md's "Don't" list on 2026-12-18, grouped by theme; CLAUDE.md keeps
one line per principle, each pointing to its theme here. No entry was reworded, so a date or a quote in an
entry is as it was first recorded ("today" in an entry means the date it gives). `25_TESTS/lessons_move_check.py`
checks that the move lost no item, date or quote.

**Read the theme that matches the work before starting it.** Each theme opens with when to read it.
Writing rules for reader-facing documents are kept once, in the writing-style skill; the documents theme here
holds the incidents that produced them.

**When Thomas corrects something:** add the incident here, under its theme, as a dated entry with his words;
if it is a new principle, add one line to CLAUDE.md's "Don't" list pointing here; if it is a writing rule,
put the rule in the writing-style skill (repo copy and installed copy, same hash) instead.

## Contents

- [Model and code](#model-and-code)
- [Testing and reporting results](#testing-and-reporting-results)
- [Data, runs and files](#data-runs-and-files)
- [Windows laptop and git](#windows-laptop-and-git)
- [Documents and writing](#documents-and-writing)
- [Working with Thomas](#working-with-thomas)

## Model and code

*Read before:* changing the model, its inputs or any script that prices a value, or before saying what the code does.

### Reading what the code does

- **When a rule changes in one model, change it in every model that copies it, or ask at once.** On 2026-12-29 the player model began counting AHL and
  ECHL games towards arbitration eligibility. The pick model kept NHL games alone, and I wrote the difference into "Valuing Draft Picks" as a caveat
  and queued it as an open question. Thomas: "I believe this was an omission on your part. The pics should have been adjusted." A caveat that exists only
  because one model was left behind is a fix to make, not a sentence to write.
- **A code comment saying data are missing is not evidence that they are.** On 2026-12-29 I wrote into "Valuing Players" that
  minor-league games count toward arbitration eligibility "and the data used here do not include them", from an old comment in
  `rfa_terminal_value.py`. The AHL and ECHL seasons were scraped in September and sit in `30_OUTPUT/ep_out`. Thomas: "we have
  the ages of the players and the AHL data and the puckpedia tags". Look for the files before writing what the data lack.
- **Don't describe a parked item from its old wording; read whether the code still does it.** A parked entry from
  2026-10-04 ("the goalie exit hazard on seasons before each valuation, still 2018-2024") was put to Thomas on 2026-11-24 as a
  look-ahead in goaltender values, and he chose to state it as a limitation. The table is still built but no value has read
  it since goaltenders got their own chance of playing (contract_npv v3.4, 2026-10-21), so the limitation did not exist
  (caught 2026-11-25). Before asking him to decide on an old item, find the line of code that would make it true.
- **Don't describe a mechanism you haven't read the code for.** Any document explaining how a
  component works is written from the script that implements it, not from `00_STATE/`, the
  Status Report, or a prior explainer. Those summaries are lossy and they go stale: the first
  pass of the `40_DOCS/` explainer set was written from summaries and got Game Value's inputs
  wrong (expected goals, not actual goals), quoted the aging curve's validation against the
  wrong baseline, reported the draft bootstrap at 10,000 resamples when the code runs 2,000,
  and described a fixed defect (the projection ratio floor) as live and unfixed. Read the
  script's docstring and the constants it actually uses. Where a figure is a run output rather
  than a code constant, cite it from the locked decision record and say so. The same goes for a
  reporting group: the harness's star tier was a 60/40 two-season total with fallbacks
  (`forecast_harness.subjects_at`), and it was described from memory as a three-season weighted
  total (corrected 2026-09-24); since 2026-10-05 (harness v1.4) it is the forecast's 50/30/20
  trailing WAR total. Quote the function that assigns the label.
- **Don't trust a docstring's account of what a script does; read what actually runs.**
  `aging_split_sample.py`'s docstring says the split-sample check compares two things, the raw
  within-player age-delta curve and "the model's own global age profile," via "two era-specific
  AgingModel instances." Its `main()` builds the panel, computes deltas, and prints the era
  comparison. `aging_curve` is never imported anywhere in the file, so the second comparison
  does not exist, and the 0-of-16 / 1-of-16 result covers the raw deltas only. Read the entry
  point and the call path, not the prose above them. (Ported 2026-09-25, same branch.)
- **Don't quote a constant from a rules file or a docstring; read the value the code assigns.**
  This file quoted a skater rate retired twice over, and `skater_forward_projection.py` still
  labels a superseded rate "locked" at the top of the file before overwriting it further down
  (corrected 2026-09-28). The last assignment is the one that runs.

### Changing the model and what reads it

- **Don't say a correction is made "everywhere" before searching for every place that does the same arithmetic.** (2026-12-23)
  Claude put 2012-13 on 48 games in the four season-length tables and told Thomas it "counts as 48 games everywhere". He asked
  "everywhere?". A goaltender's games share in `contract_npv.py` still divided by a written-out 82, in all three shortened seasons.
  Search for the literal number (82) as well as the constant's name, before the run and before the claim. The same day a pin was set
  from an earlier test's figure instead of the run's own, and stopped the last step.
- **Don't blend a second value provider.** Single-provider discipline holds for all player-value
  inputs. MoneyPuck has been used once as a validation benchmark only. Any exception must be
  scoped and documented before it ships.
- **Don't let a valuation see its own season.** A player's value at a decision point draws only
  on information available before that date. Check every new join or metric against this.
- **Don't reopen locked decisions** (D1 through D33 in `00_STATE/DECISIONS.md`, except D22-D27 and D29-D32,
  the draft and prospect decisions retired on 2026-10-04) without a
  deliberate revisit. The skater price per win in force is the Stage 3 rate (locked 2026-07-28):
  left-censored at the league minimum, one intercept, a separate defence slope.
  alpha=0.0132478230, beta=0.0212322891 per win for forwards, plus 0.0028702824 for defencemen
  (0.0241025715), all as cap shares. The retired draft curve and xNPV 0 used it; it now survives as guards.
  xNPV 1 prices on its own line, with term in (directives 4 and 5), re-locked 2026-10-21 on skater_forecast v2.4
  (the forecast audit's decisions; read the value the code assigns in `skater_forward_projection.py`): `XNPV1_RATE`,
  alpha=-0.0043092485, beta=0.0175092736 per forecast win for forwards, plus 0.0040764912 for defencemen, plus
  gamma_term=0.0089103033 a season per year of term; `XNPV1_RATE_TERM_FREE` (0.0081682729 / 0.0311829464 /
  +0.0143706284) is the sensitivity. Goaltenders have their own locked line since 2026-10-21 (`contract_npv.GOALIE_RATE`:
  alpha=-0.0317074413, beta=0.0213830910 per track-record forecast win, gamma_term=0.0081170278; fitted by
  `goalie_value_engine.py` Stage G on the forecast without the age term, applied to the forecast with it). The
  2026-10-20 line (-0.0043026112 / 0.0175297693 / +0.0039447231, term 0.0089105379) is superseded. The 2026-10-14
  crosswalk line (-0.0043651624 / 0.0175356938 / +0.0037579369, term 0.0089300596) and the earlier 2026-10-14
  line (-0.0043530319 / 0.0175137032 / +0.0038753270, term 0.0089195167) are superseded. The 2026-10-05 line (-0.0043574069 / 0.0174691916 / +0.0035971954, term
  0.0089321965) and the 2026-10-02 line (0.0076921739 / 0.0308904772 / +0.0146619104) are superseded. The
  pre-D20 rate (0.0184516 / 0.0202139) and the D20 rate (0.01831864 / 0.01924854) are retired; their
  reproduction guards were removed with the 60/40 checks on 2026-10-14 (Thomas). The Stage 3 constants stay
  in `skater_value_engine.NEW_LOCKED` as the fallback line, no longer re-fitted.
- **Don't change anything upstream of the prospect model or the pick curve without listing the pinned checks it will
  trip.** The pick curve's switch to the ledger carried to 2026 moved one fitted player and the fourth digit of a few
  coefficients, and stopped three things in turn (2026-11-11): `prospect_values.py`'s guard against the defenceman
  test's coefficients, `backtest_cuts.py`'s reference means, and `stata_export.py`'s check against the documents'
  `numbers.json`. The finished tests behind them (`prospect_age_form_look.py`, `prospect_pooled_terms_look.py`,
  `defence_terms_look.py`, `prospect_age_discount_look.py`) are pinned to each other; rebuilt on today's model on
  2026-11-24 (Thomas: "Build"), with the documents' `numbers.json`, so all three checks run again. Before such a
  change, grep for the readers of each output it moves, and tell Thomas which checks will stop and what setting each
  aside costs. `stata_refresh.py` rewrites CSVs before its checks finish: a stopped run leaves the Stata folder half new.
- **Don't say a player-side change leaves the draft pillar alone.** The pick curve and the prospect model price drafted
  players' control seasons at their arbitration price, which the skater forecast sets, so any change to the forecast's
  inputs or training rows moves their outcomes. Moving one 31-game season (the Gustafsson row, 2026-11-24) moved the star
  value in the sixth digit and the prospect fits by 0.0023, enough to stop `prospect_values.py`'s defenceman guard, after I
  had said the draft side would not move. Count the pick curve and the prospects among the readers of every forecast change.
- **Don't say "everything downstream was rerun" after changing a shared default until you have
  searched for the old value by name.** A switch variable only moves the consumers that read it; a
  script that imports the old class directly, or labels it "adopted", stays behind silently. When the
  skater leader changed (2026-09-23), the market comparison still valued on the old class and the
  integration refused the two artifacts ($1.06M apart). Grep for the old class name, not just the
  switch, and make artifacts record which model built them.
- **Don't shorten an estimation window without checking that every category still has both
  outcomes.** The skater exit risk was moved to windows ending before each valuation date
  (2026-09-28). Those windows hold no star exit for pages 2010-2016, so the star effect's best fit
  is minus infinity. The fallback optimizer "converged" at a star exit risk of 1e-5, which passed the
  table's "no cell at exactly 0 or 1" guard, and the laptop's run of the same fit raised a singular
  matrix (2026-09-30). Count each level's outcomes in every window a fit will see, not only the
  windows the first test used.
- **Don't weigh a player's recent seasons any way but 50/30/20 without saying so first.** The model
  reads a player's recent seasons 50/30/20 (last season first; rescaled over the seasons he has, so two
  seasons are 62.5/37.5, not 60/40). The pricing document compared the forecast against a 60/40 total
  the forecast does not use, and Thomas caught it (2026-10-05). His instruction: "when the draft and
  prospect work starts you need to be 100% certain that you are using 50/30/20 when needed." No live code
  reads a 60/40 total since 2026-10-14: the last two places, both checks that priced nothing
  (`skater_value_engine.py`'s July guards and observed-season spine, the goalie engine's RAW regime), were
  retired (Thomas; `skater_value_engine` v2.0, `goalie_value_engine` v1.3). Finished tests in `25_TESTS/`
  that import `trailing_weighted_war` or `W_T1` reproduce only from git before commit 35cbb62.
  Before any code, figure or document reads a trailing total, grep for `0.6`, `0.4`, `W_T1` and
  "60/40" in what it calls, and state which weighting each step uses; a figure stated against another
  weighting says so and why.
- **Don't write that a change reopens no locked decision until each one it touches is checked
  against the code.** D33's first draft said xNPV 1 left D3 and D18 standing. In fact it adds the
  aging changes to a fitted start instead of multiplying the anchor (D3), drops the replacement
  floor for negative anchors (D12 v3), and replaces the exit hazard with the chance of playing
  (D18) (corrected 2026-09-30). List the decisions governing each step the model changes, and read
  what the new code does at that step.
- **Don't build a decided method from its headline; build it from the record's full method.** The
  control-year weight Thomas chose was "the July method", and the decision record says that method
  measures plays-given-qualified only on NHL regulars at the decision. The first build left that
  condition out and gave goalies 0.348 a year against July's recorded 0.788 (2026-10-05). Before
  handing over a build of a recorded method, list every condition the record states, and compare
  the first run's figures with the recorded ones; a large gap is a build error until shown otherwise.
- **Don't add a per-page input to one valuation caller without checking every caller that prices
  the same page.** The sweep, the panel and the dashboard each value a player-season, and the
  dashboard refuses a page whose re-price differs from the panel's by more than $1. A signing date
  keyed on the panel job's own contract gave two values for one page when a player had two contracts
  in a season, and the dashboard's July 1 re-price would have failed every late-signed page
  (2026-10-05). Key the input on what the engine values (`NPVEngine.first_season_as_of`) and route
  every caller through it.
- **Don't let borrowed code bring in settings nobody named.** When a test arm or a promoted model
  reuses code from another model, list every setting that code carries and how each is chosen, and
  check the description of the result against the code, before Thomas is asked to approve it. The
  2026-09-30 "starting rate fix" reused the rebuild's trailing-total builder, which picks its weights'
  decay from the data (47/32/21). D33 described the adopted model as 50/30/20, Thomas approved that
  description, and the fitted decay ran unapproved until he found it on 2026-10-04. Thomas wants
  fewer moving parts, not more: an added parameter is a decision for him, never a side effect.
- **Don't describe an equivalent of the method Thomas asked for; build the one he asked for.** Asked to use a full
  set of interaction terms, the document said the season-by-season fits "give exactly the same coefficients" while
  the code kept fitting each season alone. Thomas: "Just make the regression actually be the interaction terms. I
  feel like I've said this multiple times" (2026-10-16). Change the code to run the asked-for method, keep the old
  route only as a guard, and describe what runs.

## Testing and reporting results

*Read before:* running a comparison or a test, and before reporting any figure, count or verdict from one.

- **Don't credit a multi-part change to one of its parts.** When a candidate adds more than one
  input or term, score each alone and in combination before saying which one carries the gain. This
  was corrected twice: the goalie market price regression credited a level-and-slope pair when the level alone
  carried it (2026-09-22), and the goalie participation replacement credited contract status when its
  before/after-2018 period indicator carried it (2026-09-23).
- **Don't compare scores whose targets differ.** Before comparing two forecasts, or two runs of one,
  price both and the outcome on one declared currency and assert that the target is identical. Each
  run's own market price regression gives a different realised target (corrected 2026-09-22i and caught again
  2026-09-23 before it was reported).
- **Don't report a simulated-minus-expected difference as a mechanism's effect.** A gap between 2,000
  draws and the point forecast is mostly sampling noise. Where the mechanism has an exact form (the
  participation chain's recursion), compute its effect exactly: clipping cost 0.000415 WAR a season,
  not the 0.014 first reported (corrected 2026-09-23).
- **Don't summarise a table with "all", "every" or "none" until you have checked every cell.** A
  universal word is a claim about each row. It was wrong three times in one review cycle: "every
  resample" was 1,999 of 2,000, "better on every measure" hid a worse absolute error, and "all
  upward" hid one contract that moved down (2026-09-23). It recurred: "worse on every declared
  score" hid a slightly better absolute error (2026-09-24). Count, then write the count.
- **Don't let a failed variant stand for the whole idea.** A candidate that loses rules out that
  construction. Say what it actually changed (the carry-forward sensitivity moved the whole last
  supported fit, not just the contract-status effect) and what its loss does not rule out.
- **Don't call a formula change "one change" until the fit's rows and weights are shown identical.**
  Dropping a term changes which rows have complete inputs, and a finite-value filter then changes the
  sample silently. Removing the aging curve's level terms admitted 2,295 extra rows (7,164 against
  9,459) and was reported as a single change (corrected 2026-09-24). Fingerprint the fitted rows and
  assert equality (check 46).
- **Don't frame a diagnostic as a two-way verdict.** "If it predicts the first step, the walk is
  the problem; if not, the group is" overstates both branches: a first-step success does not show
  that repeated application causes the later miss, and a failure does not show membership does. Say
  what each arm localises, compare arms on the same rows and weights, and label any arm that uses
  realised future seasons as hindsight (corrected 2026-09-24).
- **Don't report a row count as the amount of evidence.** Say how many independent units stand
  behind it and resample those units. The star diagnostic's 876 rows were 492 distinct transitions by
  84 players, repeated across forecast pages (corrected 2026-09-24); resampling careers is the honest
  interval.
- **Don't read a cause off a horizon pattern.** A bias that grows with the horizon moves with age,
  with who is still observable, and with how old the training seasons are, all at once. "The older
  training seasons differ" was offered from such a pattern (2026-09-24); it is a reading to test,
  not something the pattern shows.
- **Don't copy a figure into a summary without its row label from the source table.** A closing
  summary gave season-WAR misses of 0.17 / 0.64 / 0.87 "one, three and five seasons out"; 0.17 was
  the valuation-season figure and one season out was 0.42 (corrected 2026-09-24). Read each figure
  off its labelled row, not from memory of the table.
- **Don't build an equality guard from inputs both sides share.** A check that prices every
  forecast's realised target from the FIRST forecast's player, dates and discount factor cannot see
  a mismatch in them: a different player ($2.475M) and a different signing date ($26,000) passed
  (corrected 2026-09-24). Compare the identity fields explicitly, and compute each side from its own
  inputs.
- **Don't compare money with exact equality.** Values that should tie (a floor, one path priced two
  ways) differ at $1e-10, and a percentile reads that as above or below a lump: one contract moved by
  0.544 (corrected 2026-09-24). Round to a declared monetary precision before ties and interval
  membership (check 48).
- **Don't take a runner's label for its comparator on trust.** The stress tests print "what the
  chain does today" over a comparison with the flat benchmark (`A0Production`), and a summary repeated
  it as "beats production's forecast" (corrected 2026-09-24). Check which class the comparison
  actually runs before naming it; the live chain is `production_adapter.ProductionChain`.
- **Don't credit a comparator with rows it did not answer.** An adapter that imports production's
  code still fills gaps: where production has no anchor, `ProductionChain` carries the harness's
  trailing total flat and tags the row `outside_production`. The scorecard called all 40,510 rows
  "production" when 4,632 were that fallback (corrected 2026-09-24). Report the full sample as
  "production plus its fallback" and the answerable sample, same rows for every arm, beside it.
- **Don't call a reused holdout sealed, or a pooled pass per-contract calibration.** The 2022-2025
  pages were examined by about thirty variants before the rebuild (plan decision D); "not scored by
  this run" is true, "sealed" is not. Passing pooled PIT and coverage tests means those tests did
  not detect miscalibration, not that each contract or subgroup is calibrated. And name the metric
  a percentage is on: a 6.1% cut in RMSE is an 11.9% cut in mean squared error (corrected
  2026-09-24).
- **Don't test a runner that spends reserved pages by running it.** A confirmation runner scores
  real forecasts on the pages it unseals, whatever the test fakes around it. `run_xnpv1_holdout.py`
  v1.0 was checked in the cloud with synthetic contracts. The fake contracts made the xNPV 1 figures
  meaningless, but xNPV 0 and the no-contract twin were scored for real on 2022-2025 and read
  (2026-09-30; ledger lines labelled CLOUD CODE TEST). Give such a runner a development-page test
  mode first, and test only through it.
- **Don't state what an option costs against a baseline nobody chose.** Asked how pricing a rookie's
  entry-level seasons at the deal's remaining term compares with pricing them as one-year deals, a
  reply put the difference at "roughly $5M", the whole term premium, when one-year pricing carries a
  year of premium too: the difference is about $2.6M (corrected 2026-10-09). Price each option on the
  table and subtract them; never one option against zero.
- **Don't say the data rejects a form until the test is the right one and does not hang on an arbitrary choice.** Twice in
  one session (2026-10-15): a reply said "the data rejects" a straight-line decline of the slot's value from the shape
  of the estimates, when the held-out test could not tell the two apart (p = 0.33); and it said the data rejects
  production squared alone in every sample, when that test's verdict flipped with where age was centred (p = 0.0027 at
  18.5, 0.063 at 18). Run the held-out comparison before calling a form worse, and check that the verdict survives a
  change of centre or scale that leaves the adopted model's values unchanged.
- **Don't quote a pooled estimate for a subgroup it doesn't describe.** Asked about valuing D+5-and-later skater
  prospects without production, a reply offered draft position alone as significant there ($2.01M, p = 0.002). That
  star value pools skaters and goaltenders: skaters alone give $0.16M (p = 0.64), goaltenders $19.35M (2026-10-16).
  Before quoting a fit's estimate for a group, check it was fitted on that group's rows.
- **Don't name what a leftover is without listing it.** The Findings chapter said 8 three-club trades were left out of the
  regression; the window has 7. The builder had subtracted the regression's trades from the window's and called the difference
  three-club trades, and the eighth was a two-club trade dropped for a missing birthdate (2026-12-23; Thomas: "hold on which two
  team trade is excluded"). List the rows behind a count got by subtraction before saying what they are.
- **Don't call an alternative the better or best model without its test against the current one.** Discounted points
  was reported as fitting better with its discount "statistically significant in every season"; Thomas took it as a
  significant improvement on the adopted model, which it was not (held-out p = 0.40; the forms are not nested, so no test
  of one against the other exists). The next recommendation then leaned on held-out error the other way, and he said the
  replies contradicted each other (2026-10-24). Say what each p-value tests against (no discount, or the current model),
  and state the rule a recommendation applies before applying it.

- **2026-12-29, a split ruled out without testing its smallest form.** I told Thomas that separate coefficients for restricted free
  agents were jointly significant (p = 0.020) with none significant alone, and that leaving them out was fine because they move market
  values little. He asked: "It doesn't really make a lot of sense to me. Like, is this just a simplicity argument?" It was. One flat
  term for a restricted free agent is significant on its own (p = 0.002, -0.24% of the cap); four terms had spread one effect.
  **How to apply:** before saying a group does not need its own terms, fit the one-term form, and give the reason for leaving a
  significant term out in words about what it measures, not its size alone.

- **Don't hold constant a part of the dependent variable and call it a test of the finding.** On 2026-12-30 Claude wrote into Findings that two findings "no longer meet the rule" with the
  main player's cap hit added to the regression. The cap hit is part of the cost in xNPV, and Thomas questioned it: "you're removing most information about the dependent variable". Before adding a
  control, ask whether it is a separate explanation or a piece of the outcome.

## Data, runs and files

*Read before:* running the pipeline, trusting an output, pulling data, or diagnosing an input.

- **Don't rename anything in `20_CODE/` or `30_OUTPUT/`.** Six scripts import each other as
  modules and outputs are read and written by hardcoded filename. A rename is a code change,
  not a filing decision, and it breaks MANIFEST.csv.
- **Don't add version suffixes to live files.** The file in `20_CODE/` is current. Superseded
  copies move to `90_ARCHIVE/YYYY-MM-DD/` under their original name.
- **Don't run a reader on the default folder without checking which folder it reads.** `joint_regression.py`,
  `groups_clustered.py` and `backtest_cuts_more.py` take the extended run as their OUTPUT_DIR; the others find
  `_extended_run` under the live folder themselves (2026-11-24).
- **Don't trust file size as an integrity check.** Pre-rebuild and post-rebuild
  `draft_yield_curve.csv` are both exactly 845 bytes with different contents. Compare hashes.
- **Don't trust an output because a script ran.** Several scripts carry reproduction guards that
  must pass first. Three stale-file incidents have already cost round trips, which is why
  scripts print SCRIPT_VERSION on every run.
- **Don't commit anything from `30_OUTPUT/`.** It regenerates and would drift by construction.
- **Don't commit the PuckPedia exports.** They are confidential vendor data, gitignored by name.
- **Don't read or write Google Drive.** Retired. Local is source of truth, OneDrive backs it up,
  Dropbox is the sync channel.
- **Don't run a test under a practice environment and report it.** The session's practice `.env`
  points OUTPUT_DIR at a scratch folder holding an older `WAR_with_age.csv`. A harness run under it
  gave a current-model RMSE of 0.9529 against the recorded 0.9036, and the runner's own log still
  named `30_OUTPUT/WAR_with_age.csv`, because that label is hard-coded (caught 2026-09-28 before it was
  reported). Before reading a result, check that its log shows the real path of every input and that
  a reference arm reproduces a recorded figure.
- **Don't hand over a scraper after checking only that its pages load.** `ep_extract.py` v3.0 went
  to Thomas with every league slug checked for a 200 response and the draft pass run, but no
  league-season pulled through the package end to end. On the laptop every pull failed: the
  package's clean-up writes "FW" into a true/false column, which pandas 3 rejects (2026-09-28).
  Before handing over any data-pull script, run one real unit of work through the whole path
  (request, parse, cache, database) on the same library versions.
- **Don't name how an input went wrong until you have its write date.** The laptop's
  `WAR_with_age.csv` was diagnosed as having "reverted" to 70.9% birthdates. Its timestamp showed it
  had never been rebuilt there after 2026-07-28 (corrected 2026-10-02). A machine-specific result
  starts with the date, coverage and hash of every input table on that machine; the rebuild runners
  now refuse an age table under 99% coverage (`production_adapter._check_age_coverage`).
- **Don't explain a gap between two counts until you have counted the starting point.** The bio pass
  printed 4,853 needed, then 4,004; with 949 bios stored, the 100 "extra" bios were read as the old
  run still saving while the new one ran, and the 403 blamed on two runs at once. Thomas had stopped
  the old run first; 100 bios were already stored before the first count (2026-10-05). Recompute
  wanted, stored and needed from the code's own functions before naming a cause.
- **Don't take a scraper's error message as the cause; send the request yourself.** The package
  printed "403 Error" and two sessions treated it as Elite Prospects blocking the laptop, slowed the
  pass twice and sent Thomas to wait three days. The page was loading with status 200: the package's
  block test matched "evil" inside "Belleville" (2026-10-08). Before diagnosing a block, request the
  exact page the run is stuck on and read its status code and body, and note which player it is.
- **Don't build around data Thomas can supply.** The desktop lacked the laptop's outputs and the Elite Prospects
  database; the export was written and tested on made-up data in a scratch copy instead. Thomas: "you said yourself this
  desktop is missing data you need, why not just let me transfer data first?" (2026-10-23). When a machine is missing an
  input, stop, list the exact files and the version line each should show, and wait for him to copy them.

- **2026-12-31, a leftover file written over Thomas's draft.** An edit script did not exist, so its output was an old scratch file of the same name (a
  Findings copy); the check printed "reject all equals original: False", nothing stopped, and it was committed and pushed over the Valuing Players draft
  for a few minutes. His copy had been committed just before, so nothing was lost. Rule: a document is written to a new, empty folder, and copied over his
  file only when the undo check says True and the changed-paragraph count is the one expected, in one chain that stops at the first failure.

## Windows laptop and git

*Read before:* handing Thomas a command, or saying a file, commit or branch exists.

- **Don't say something doesn't exist until you have fetched.** A session clone can be several
  commits behind. On 2026-09-11 a review reported that the target-specific aging-yardstick test
  had "no source anywhere in `20_CODE/`, `00_STATE/` or `40_DOCS/`" and recommended cutting the
  sentence that cited it. The test was real: `aging_bandwidth_test.py` and
  `40_DOCS/Aging_Yardstick_Comparison.md`, committed as `4e708ae` the previous afternoon, three
  commits ahead of the branch being searched. Before reporting a file, test, result or commit as
  missing, run `git fetch origin` and search the current tree. "I could not find it" and "it is
  not there" are different claims. (Ported 2026-09-25 from the retired branch
  `claude/wizardly-goodall-25okn3`, which never reached main.)
- **Don't hand over a command for the Windows laptop without checking it there.** Thomas runs
  commands in Windows PowerShell 5.1 inside a working folder that `sync.ps1` stages wholesale
  (`git add -A`). Three round trips on 2026-09-25 came from ignoring that: a script that required a
  clean tree failed on its own untracked copy; `git show ... > file` wrote UTF-16, which Python cannot
  read (use `cmd /c "... > file"`); and a sync run between a check and a push committed a stray `.env`
  backup and moved a pinned branch. Test on a CRLF clone with the same untracked files, keep
  generated or copied files out of the repo folder, and say plainly when not to run the sync.
- **Don't report a remote branch as still there from an unpruned fetch.** `git fetch` without
  `--prune` keeps deleted branches as remote-tracking refs. Three branches Thomas had already merged
  or deleted were listed as his to deal with (2026-10-04). Run `git fetch --prune origin` before
  saying a branch exists.

## Documents and writing

*Read before:* drafting, reviewing or rebuilding any reader-facing document. The rules themselves live in the writing-style skill (`40_DOCS/writing-style/SKILL.md`); these are the incidents behind them.

### Building and editing Thomas's documents

- **Don't hand Thomas a reader-facing document without an agreed spine and the writing-style skill's review
  pass.** "Valuing Draft Picks" ran 11 pages as "an info dump, and a long one at that", and its rewrite still drew 38
  comments, nearly all one of six failures: vague phrases for plain claims, coined labels ("dollar scale", "the
  chain"), claims without their number, results described instead of shown, numbers without their meaning, and
  choices without their reason (2026-10-09). Agree three to five take-aways first, then check each sentence against
  the skill's final checklist (section 1.6 before version 2.0) and clear `doc_check.py`'s BAN list before handing it over. Then run the checks at the end of `40_DOCS/Valuing_Prospects_Feedback.md`, his
  five rounds of notes on "Valuing Prospects" sorted into themes (2026-10-16).
- **Don't queue updates to the supervisor documents.** The documents in `40_DOCS/Supervisor_Drafts/`
  ("Valuing Draft Picks" and the four main documents) are point-in-time snapshots of progress. A work
  queue listed a new version of "Valuing Draft Picks" because its figures had moved, and Thomas dropped
  it: "Those are meant to be point in time snapshots of progress, not anything we need to continuously
  update" (2026-10-14). When the model changes, record it in the state files; write a new short note only
  if Thomas asks for one.
- **Don't let a document grow with each round of tests.** "Valuing Prospects" v4.0 added the meeting's measures, a defenceman
  section and every new test with its own table, and Thomas: "overall it's gotten too big. The additions, while useful, seem
  to be a bit larger than they really should be" (2026-10-27). His cuts and the ones he accepted: totals restated in prose
  ("went from X to Y"), statistics a table already shows, a table of rejected variants (one or two sentences instead), a
  table that repeats another's column, adjusted R-squared beside R-squared, counts and medians, robustness asides, date
  lines. Before handing over a rebuilt document, count its words against the last version and justify each addition.
- **Don't rebuild a document Thomas has annotated without carrying his own edits into the builder.** He edits the text
  in Word as well as commenting (not as tracked changes). v3 of "Valuing Players, Draft Picks, and Prospects" was rebuilt
  from the builder after only his comments were read, and his rewording of five paragraphs, the overview paragraph he
  deleted, the statistical-terms table he deleted and his new Section 2 title were lost. Thomas: "If I made a change to
  the document you should honour that change" (2026-10-21). Before each rebuild, diff the text of his copy against the
  copy he was sent, paragraph by paragraph (deletions included, not only `w:ins`/`w:del`), carry each edit into the
  builder verbatim, and check after the build that each is present. Never write over a file he has open or has saved
  edits into.
- **Don't check the document's status and rebuild it in one command.** On 2026-11-19 a rebuild ran in the same command
  as `git status`, which printed "M": Thomas had saved a rewrite of the defenceman bullet and three other edits, and the
  build wrote over them (a copy taken just before the build saved them). Check the status first, on its own; if the file
  is modified, stop, commit his copy as his, diff it against the last build, carry every edit into the builder, and only
  then rebuild.
- **Don't trust the status-check rule to hold on its own; it failed again.** On 2026-12-15 the v1.10 build of "Valuing Draft
  Picks" ran in the same command as `git status`, which printed "M", and wrote over the notes Thomas had saved in the
  document; no copy survived. pick_doc.js now refuses to write over a file it did not last write. Give every builder that
  writes a file Thomas edits (player_doc.js, prospect_doc.js, findings_doc.js, thesis_doc.js) the same guard before using it.
- **Don't structure a write-up chunk on its own; take its steps from the method flow chart.** Thomas's
  `xNPV_All_Files/0 Method Flow.pdf` (one column per asset, one box per step) is the structure Karl pointed to: "Steps in the
  flow chart should match the steps in the document" (2026-12-16). "Valuing Draft Picks" had three sections that mixed the
  chart's last two boxes; v1.38 has one section per box, titled after it, and a roadmap giving the same steps in the same
  order. Before drafting or reviewing Prospects or the Findings, map each section to its box, and title it after the box.
- **Don't make a separate "suggested edits" copy of a document Thomas is editing.** Three rounds of copies on 2026-12-18 left
  him accepting in one file while the builder and the main file fell behind. Thomas: "Couldn't you just make the tracked edits
  and comments in the main file?" Commit his saved copy first, then put the tracked changes and the replies to his comments in
  the main file itself (the builders' overwrite guard keeps a build from writing over it); carry what he accepts into the
  builder, and check a scratch build against his copy, before the next build.

- **Don't tell Thomas a figure is changed until the file he reads shows it.** On 2026-12-21 Figure 1 of "Valuing Draft Picks"
  was redrawn in 30_OUTPUT and reported as "redrawn", while the document he had open still held the old image (a figure enters
  only at a build, and a tracked change cannot carry one). Thomas: "im literally looking at figure one and it says the green
  line is 'market price of performance'". When a figure changes between builds, put the new image into the main file (same
  size, text unchanged, validated) and say so; otherwise say plainly that it appears at the next build.

### Reviews and sign-off

- **Answering a supervisor's comment is not a new test to declare.** On 2026-12-30 Claude proposed a dated protocol note and an "exploratory" label for a simple split of a reported
  result (the favoured club by the size of the predicted gap). Thomas: "No, it doesn't. Just add what needs to be added to respond to his comments." Make the edit; add no process.

- **Don't move to the next section until Thomas signs off on this one.** In the section-by-section edit of "Valuing Draft
  Picks", Section 1's fixes were built and Section 2's shortfalls listed in the same reply. Thomas: "let's not get ahead of
  ourselves. wait to move on until I sign off. I have to make my own notes too" (2026-12-15). After a section's edits are
  built, show what changed and stop; raise the next section only when he says the current one is done.
- **Don't review a document gently.** A writing-skill review of "Valuing Draft Picks" from another model found what mine had
  not: the sample's starting count, why the window starts in 2007, why least squares on an outcome with 1,144 zeros, the
  general equation before the estimated one, the 10-game cutoff's reason, the traded players' seasons, the missing comma
  around "therefore", and the "why" before each new concept. Thomas: "it seemed much more critical than you were. I would
  prefer this level of criticism" (2026-12-15). A review checks every section against every part of N1 to N7 and the Pass 2
  rules, names each gap with the sentence it sits in and a drop-in fix, and says first where a concept or choice arrives
  before the problem it solves. Check the reviewer's own claims against the code before passing them on.
- **Don't flag a cut as leaving something unexplained until the sentences that remain are read for what they imply.** Thomas
  cut the single intercept's p-value and reason from "Valuing Draft Picks", and I said Table 3's column was left unexplained;
  the sentence he kept, "only the intercepts for each draft are statistically significant at the 5% level", already says the
  single intercept is not (2026-12-16). Before calling a cut a gap, read what the remaining text says by implication.
- **Check what Thomas has already cut before adding from a review.** Applying the merged review of "Valuing Players", I put back the point that
  fewer comparable players remain at older ages, a sentence he had cut when he signed off Aging the same day (2026-12-28; caught before he
  read it). Before a review's addition goes in, search the session log and his last copy for a cut of the same point.
- **Don't state a bias's direction without computing it.** The aging section said an average of only the players who stayed "would understate the
  decline with age". It is the standard survivorship argument, and the data show the reverse from 28 on, because the players who left were already near
  replacement level. The same paragraph's own errors pointed that way, and two reviews missed it (2026-12-28).
- **Don't ask Thomas to sign off a section you have only patched.** After fixing the review's list for Section 2 of "Valuing
  Prospects", I asked whether it was signed off; his note landed on its first paragraph, and a full re-read then found a claim
  Table 1 contradicts, a symbol renamed without a word, the estimator never stated, and subsections opening on facts instead of
  their question. Thomas: "you asked me if section 2 should be signed off on, and like clearly it was nowhere close"
  (2026-12-16). Before asking for sign-off, re-read every paragraph of the section against N1 to N7, his question-first
  openers and Pass 2, and check every claim against its table.

### Structure and flow

- **Where two kinds of case are treated differently: the kinds, then the sorting rule and how it is applied, then each
  calculation.** A second reorder of the control season cost still mixed eligibility, the data and the costs, and named no
  calculation. Thomas: "1. explain the two types of RFA 2. explain the rules and how we determine them 3. explain each case
  and the rules for each case or how we model the process"; "I'm actually gonna stop editing because you just don't get the
  flow here" (2026-12-29). Written into the writing-style skill, N1.

- **Introduce the cases before the rule that applies to each.** Control seasons opened the cost with arbitration and put who
  is eligible, and how the model knows, three paragraphs later. Thomas: "Ordering is bad. We should explain that players are
  either arb eligible or not first, explain how we model that, then explain how that cost is modelled" (2026-12-29).
- **Name a quantity by what it is, and do not state the obvious.** The product of the qualifying rate and the playing rate
  was called a "weight" ("extremely unintuitive. It's the chance they qualify the guy"), and a sentence said a control
  season adds value only when its value exceeds its cost ("No shit") (2026-12-29).

- **State a modelling rule as the rule and its reason in one sentence, and check its boundary against the code.** Section 3
  of "Valuing Players" said contracts signed "on or before the trade date" are valued, while its own trade rules (and the
  code) leave out a contract signed that day. Thomas: "incorrect". The sentence on the chance of playing argued from the
  cap to the rule: "Horrible flow. Just say the chance of playing is applied only to the value side, but not the cost side
  because the club is charged that regardless" (2026-12-29).

- **Open a section by laying out where its quantities come from, not the running order of what follows.** Section 3 of
  "Valuing Players" opened on what had been settled, the two kinds of season, and then the order they would be valued in.
  Thomas: "I just think the flow and ordering is strange here. It really should just layout the two places where
  performance and cost are derived from (contract years and control years)" (2026-12-29). Name the sources side by side,
  say what is the same in both and what differs, and stop.

- **Don't write a chapter's opening from a list of what it must contain; write it from the openings already signed off.** The
  first opening of "Valuing Players" (2026-12-23) followed a paragraph list and met it: definition, eligibility rule, scale, cap
  example, steps, trade. Thomas: "Something when I read it is very off. It doesn't feel like there's a flow and it doesn't do as
  good a job explaining what the process is going to be or why" (2026-12-28). Its first paragraph made four points before the
  problem, its steps said what is done and not why (Karl's note on the Picks opening, already answered there), and a cap-growth
  example split the approach from the steps. Lay the draft beside the signed-off openings, job by job and word count by word
  count, before showing it.
  His 12 notes on the rewrite (2026-12-28; `40_DOCS/Valuing_Players_Feedback.md`, Round 3): the shape was right and the links were not.
  Two paragraphs still opened "abrupt"; the definitions left out restricted free agents; a step named its inputs and not its result
  ("crucially doesn't say what the end product of this information is"); a regression arrived with no purpose ("Introducing things
  without any explanation"). The reason given for a step was a puzzle about units ("This shit makes no sense"): a reason is the plain
  aim of the step. Before showing a section, read each sentence as a reader with only the sentences before it, and test each
  definition on a restricted free agent.
  His 8 comments on Section 1 (2026-12-28; the same file, Round 4), after a review that had passed it: a term defined by its own words
  ("Circular definition"), a cutoff stated before the problem it solves ("Abrupt"), a measure without its source, five paragraphs to
  check two settings ("This is extremely long"), and a rule explained by a phrase only its author understands ("Just awful
  explanation"). The review checked facts and banned words more closely than whether a first-time reader could follow each sentence.
- **Don't hand over a section whose review was of its facts; read it from the first sentence as he will.** Section 2 of "Valuing Players" went to
  Thomas as "ready to read" and he stopped two sentences in: "man you can do better" (2026-12-29). Its second sentence gave the units ("the two must be stated
  in the same unit") as the reason for the section, the reason he had rejected in the same chapter's opening a day before ("This shit makes no sense"). It also
  reported a check before the regression it checks, put contract length in the regression with no expectation, and set three robustness paragraphs between the
  result and its use. Before saying a section is ready, search it for each reason and phrase his recorded notes on that document already rejected.
- **Don't hand over a regression table without R-squared and its observation count.** On Table 6 of "Valuing Players" (2026-12-29): "im also noticing there's no R^2... I shouldn't have to point these things out..." Table 6, the chapter's central regression, had neither. Its earlier reviews
  checked the rows that were there, not what a table should carry. A rule in the writing-style skill (N3) and a check in `doc_check.py` (regression_table). When he reports one missing item, audit every table in every chapter for the whole list, the same turn.
- **Don't report a statistic Thomas has not learned.** On Table 6 and Table B1 of "Valuing Players" (2026-12-29): "I never learned AIC or BIC so these need to be removed." They had been put in as "the profession's own model comparisons" in answer to Karl's
  comment on out-of-sample RMSE, without asking whether Thomas knew them; he has to defend every figure. Removed. A choice that rested on them now rests on a test of the added terms, the size of the change in market value, or the standard deviation of the error.
  A rule in the writing-style skill (N3) and a banned pattern in `doc_check.py`.
- **Don't drop nouns to make a sentence shorter.** Thomas on Section 2 of "Valuing Players" (2026-12-29), at "defencemen average 4.6% and forwards 2.8%" and
  "7.1%, compared with 2.3%": the writing "just decides that simple grammatical concepts like nouns are useless", and "You didn't say what this percentage is so I'm
  going to have to ... guess". The rule to name each figure's unit was already in the skill and was broken in a draft that had just been cut for length. Now a rule in the skill
  (2.2) and a listed pattern in `doc_check.py` (bare_percent). His own edit the same day set the other side: name the unit once a sentence, not beside
  every figure in it (he cut the repeats from the three-characteristics paragraph).
- **Don't offer an explanation the model's own regressions contradict, or type a figure into a text script.** The same section said cap growth explains why long
  contracts pay more, while the regression on every season (each on its own cap) leaves the coefficient at 0.87%. "9% to 20%" was typed in from the old
  pricing. Both came out of the rewrite (2026-12-29); the share is now read from `term_quality_test.csv` (9% to 22% in the first two seasons).
- **Don't define a term far from the finding that uses it, or load a section's opening with its details.** In the Findings
  (2026-12-23) Thomas replaced the proposed opening sentence with his own, said Section 3's introduction had too much detail (it
  should give the flow, the main player and the variables, and point to the table), and moved the definition of a contract
  clause to the finding about clauses.
- **Don't argue from a part of the model the reader has not reached.** Section 2 rejected production squared alone
  on how age is centred, before Section 3 introduces age; Thomas: "Why are we talking about age here at all?"
  (2026-10-15). Give the reason that stands where it is, or move the argument after what it rests on.
- **Don't introduce rejected alternatives as if the model used them.** "Three simpler rules each restrict how the
  value may change" read as rules in the model (2026-10-16). Say they were tested and rejected before describing
  them.
- **Don't open a document with detail that only a later section explains.** Section 1 of "Valuing Players, Draft
  Picks, and Prospects" gave the realised-career cap formula before picks were introduced: "indecipherable unless
  you've already read the document ... The entire document needs to be cleared of writing continuity errors like this"
  (2026-10-21). An opening section introduces the concept, why it matters and how it works in general; each detail goes
  where its context is.
- **Don't describe what an earlier version of the model did in a reader-facing document.** v3 of "Valuing Players, Draft
  Picks, and Prospects" explained the forecast, the chance of playing, the market price regression, term and the control-season cost
  against the model's earlier projection, its trailing-WAR market price regression and the qualifying-offer chain. Thomas: "If you were
  someone reading this paper, would you give a shit what a model that doesn't exist did? No"; "What's important is
  defending the parameters used in the model as it exists and describing how and why they are used" (2026-10-21).
  Defend each choice shortly by why it is right; an alternative tested against the model as it is may stay, briefly; a
  superseded version, and anything no longer in any part of the model (the qualifying-offer chain), is not mentioned.
- **Don't answer "acknowledge it briefly" with more text.** Today's strategy note said variables outside the model are
  acknowledged briefly, and the review of "Valuing Draft Picks" proposed a paragraph each for the larger pricing choices.
  Thomas: "He doesn't want entire paragraphs. The point is to be very choosy about what tested alternatives get talked
  about" (2026-12-15). He then cut nine of Table 2's eleven rows: a choice whose answer is obvious from the setup (negative
  values counted; goaltenders pooled, since nobody knows at the trade what player a pick becomes) is not mentioned, and a
  small one (call-ups, slides, CBA Group 6) is cut. Before proposing that a tested alternative stay, ask whether a reader
  would wonder about it; default to cutting it.
- **Don't pre-empt an objection the reader has not raised unless the argument needs it.** Thomas deleted the paragraph
  and figure answering "the star value ignores regulars" from "Valuing Draft Picks": "really unnecessary and preempting an
  argument that someone would make"; Karl said to remove these where possible, and keep them only when necessary
  (2026-12-16). Before adding a paragraph that answers a possible objection, ask whether the result already answers it (here,
  specification (6) of Table 2 did) and, if so, leave it out.
- **Don't open a section or a paragraph on its first step or its data source; open on the question it answers.** Section 1
  of "Valuing Prospects" began "The first step is to measure ... what he went on to deliver", and the scoring paragraph began
  "Scoring outside the NHL comes from Elite Prospects". Thomas: "It's a lot way too soon without like introducing the concept
  of the section"; the purpose of scoring outside the NHL "needs to be understood by the reader before we say where the scoring
  ... comes from" (2026-12-16). The section opens on what a club acquires and why the quantity is what it is (remaining NPV:
  the control seasons left, where the prospect stands in them); a data paragraph says what the data tell us before naming them.
- **Don't introduce a measure or its data source before the section that uses it.** "Valuing Prospects" explained scoring
  outside the NHL, Elite Prospects and NHLe (with their figure) in Section 1, on remaining NPV, a whole section before production
  enters the regression. Thomas had to comment it, and: "Randomly explaining NHLe before we talk about production is so jarring"
  (2026-12-17); a review of the document had passed over it twice. When reviewing, check each paragraph against the section it
  sits in: a measure, its data and its figure go where the variable is introduced, and nothing earlier names it.
- **Don't let a document address its own reader.** Anything going to Karl (the `40_DOCS/`
  explainer set, status reports, review write-ups) must not name him, reference "the meeting,"
  or frame itself as a response to specific feedback ("this document answers...," "raised
  twice"). Session logs and meeting notes are source material for facts, not for framing. Write
  every reader-facing document as if it stood on its own, explaining how the model works, not
  as a reply to a conversation the reader was already in.

- **Apply the road-mapping rule to the whole document, not only the section under review.** Section 2 of "Valuing Players" opened with a long summary that never
  said what order the section follows, and its sample paragraph began with the data source before saying what a contract had to show. Thomas: "It's important
  that the writing is consistent throughout the whole document in terms of explaining setups and explanations for why things are happening, or that the road
  mapping procedures are being followed" (2026-12-29). Each section says what is settled, what question is left and in what order it is answered; each paragraph
  says why its topic comes up before giving the detail; and when one section falls short, every later one is checked for the same fault.

### Terms and wording

- **Don't sharpen vague wording into a claim the code doesn't support.** Tightening is an edit
  like any other and needs the same check. "The five style measures together receive the same
  total importance as ice time, production level, or trend" is vague; the proposed replacement,
  that each group contributes a quarter of the distance, is false. `_attr_weights()` assigns the
  four groups equal *weights*; what each contributes to a given distance depends on how far apart
  the two players are on it. When a sentence is imprecise but true, the replacement must be
  checkable against the code the same way the original was. (Ported 2026-09-25, same branch.)

- **Don't drop a step from a simplified walkthrough.** A plain-language or high-level
  description of how a value is built still names every operation the code applies to that
  number, in order. The first draft of the two-page overview (2026-09-24) listed the player
  path's steps but left out discounting, although `contract_npv.py` shrinks each future
  season by (1.03)^k. Simplify the wording, not the pipeline: walk the summation in the
  implementing script and check each operation has a place in the text.

- **Don't number seasons after the draft from zero in anything Thomas reads.** Hockey names them from the draft: D
  (written D0 until 2026-12-27) is the draft season, D+1 the season after it. "Valuing Prospects" called the season after the draft "season 0", and
  Thomas had to translate it (2026-10-15). The code's k = 0 can stay; in prose, tables and figures write D+(k+1), and
  say once which seasons a measure reads (a prospect valued in D+1 is measured on D, D-1 and D-2).
- **Don't name a model version by its shape; name it by its terms.** "The curve" and "the full curve" in "Valuing
  Prospects" left Thomas asking how they differed: "The whole thing is a curve" (2026-10-15). Write "linear production",
  "linear and squared production", "production squared alone", and use the same name for one version everywhere.
- **Don't call a draft position "the slot".** The slot is an area of the ice; "slot" for a pick's position read as
  non-specific to Thomas (2026-10-15). Write "draft position".
- **Don't describe a measure by how it is built when the reader asks what it means.** "Years past first eligibility
  ... the age the autumn after his draft, less 18" read to Thomas as valuing a player by his draft age, when within a
  season it also measures the age at which he scored, which is what matters (2026-10-15). Say what the measure
  compares in hockey terms first.
- **Don't write "reliable" for a test result.** Thomas: "Be specific. You mean statistically significant"
  (2026-10-16). Say "statistically significant at the 5% level", with the p-value.
- **Don't personify the model or its parts.** "On the cost side only the discount acts" drew: "The Discount is not a
  noun and it cannot act. This is a MAJOR tell of AI writing. Do not personify things in the model" (2026-10-21). A
  discount, forecast, regression or market price does not act, know, ask, see, read or learn; say what is done to what:
  "A cap hit is in fixed dollars, so on the cost side discounting is present."
- **Don't write "play" for what a player delivers.** Thomas: "Important to use 'performance' rather than 'play'"; a
  forecast of it is "forecasted performance" (2026-10-21). And a pick or prospect delivers no performance until its
  player reaches the NHL.
- **Don't call the value of the control seasons anything but the terminal value** (Thomas, 2026-10-21;
  `rfa_terminal_value.py`).
- **Don't define a symbol by apposition.** "and C his cap hit" reads as if C were a verb; write "C is his cap hit"
  (2026-10-21).
- **Don't use "Decision:" headings.** Thomas: "I am not a fan of these" (2026-10-21). Keep the options and reasons;
  name the topic in the heading.
- **Don't give a circular reason.** "The threshold used throughout the model" as the reason for a threshold, and "a
  club holds an asset for the seasons it controls it", drew "Horribly circular reasoning" (2026-10-21). The reason is
  what makes the choice right, not that the model makes it.
- **Don't call an asset's value "surplus value".** Thomas: "I want to retire using Surplus Value in the document. The project
  is literally called xNPV. We really should be using Expected Net Present Value and xNPV where appropriate" (2026-10-22).
  An asset's value at a valuation date is its expected net present value (xNPV); a drafted player's played career is its net
  present value (NPV), and a prospect's outcome his remaining NPV; one season's value less its cost is its net value.
- **Don't write "last" for the most recent season.** Thomas: "Most recent ... to avoid confusion between last meaning
  previous and last meaning final" (2026-10-21).
- **Don't call the market price "the price line".** Thomas: "'The price line' sucks" (2026-12-18), and "yes they should all be
  changed". Everywhere outside code names: the regression is "the market price regression", what it gives "the market price"
  (a season valued at its market price, the share of the cap clubs pay in contracts for that performance). Code, file and
  column names keep "price_line" (`xnpv1_price_line.py`, the `price_line` column): a rename there is a code change.
- **Don't call it the market price either; it is the market value.** Karl read "Market price" in Table 1 of "Valuing Draft
  Picks" as what the player was paid, when it is the value his performance would command (2026-12-20). Thomas: "rename the term
  to market value" (2026-12-21). The regression is "the market value regression", what it gives "the market value"; the verb in
  "the market prices assets correctly" stays. Code names keep "price_line".

- **Don't call the work a thesis in the documents.** "Valuing Players" named "the thesis's main sample". Thomas: "This is importantly not a thesis" (2026-12-29).
  Name the thing itself (the main sample, the trades studied). The word was in no other chapter.

- **Don't define a concept twice across the chapters.** They will be one document, in the order players, draft picks, prospects, findings. Thomas: "ensure that the
  concepts are only ever defined when they first appear" (2026-12-29). Before defining a term, look for it in the chapters before; use its name there.

### Equations, tables and evidence

- **Don't report a redraw count beside the p-value it makes.** "Lower in 1,997 of 2,000 redraws (p = 0.0015)" says one
  number twice. Thomas: "if the whole redraw thing is really just the p value, you should just state the p value"
  (2026-10-15). Define the p-value once, in a caption, and report it alone.
- **Don't show a model's formula once and then add its terms in prose.** "Valuing Prospects" showed the formula for
  the slot alone, then added production, its square and age in words. Thomas: "you should definitely show the adopted
  formula each time you add a variable to the model" (2026-10-15).
- **Don't write one model's formula with discounting and another's without.** Every model discounts at 3% a year, but
  only the contract formula showed it: `contract_npv.py` divides each season by (1.03)^k, while the pick curve and the
  prospect model add up cap shares, where 3% cap growth and 3% discounting cancel (D11, D17), so their formulas showed
  no discount at all. Thomas asked why picks and prospects were not discounted, and: "when writing out the formulas you
  should just do the full form because it helps to see that there is still discounting in all models" (2026-10-19).
  Write every value formula in full, the same way for each model: each season's value and cost in that season's
  dollars, divided by (1.03)^k (a realised career's seasons multiplied by the stated cap over that season's cap, the
  same discount at the cap's actual growth), then say in one line where the growth and the discount cancel. Never
  present the cancelled cap-share sum as the formula.
- **Don't explain a regression by its specification, or an interaction by its arithmetic.** "It regresses each
  prospect's remaining surplus on his slot's star probability, through zero, with draft-year indicators that sum to
  zero" and "star value for his seasons since the draft" meant nothing to Thomas, and "multiplies production by years
  past eligibility" read as doubling a player's scoring two years on (2026-10-15). Say what is compared with what,
  what the coefficient measures in hockey terms ("each year older lowers the value of each point by $0.064 million"),
  and give one worked number. A negative coefficient beside its square needs the same: say where the curve turns.
- **Don't draw a cumulative share without saying what it is a share of.** "When drafted players reach the NHL" plotted
  shares of the players who arrived, so every line reached 100%, and Thomas read it as everyone reaching the NHL
  (2026-10-15). A cumulative curve of an outcome some never reach is drawn as a share of the whole group, so the
  never-reached share shows.
- **Don't define an interaction's indicator by its value alone; say what kind of variable it is and what it does to the
  coefficient.** "I_{nt} equals 1 when season t is D+n and 0 otherwise" read to Thomas as true of every season any player
  plays ("Sidney Crosby is in his D+21"). He asked for: "I is a set of dummy variables for D+1 to D+5, each which will do XYZ
  to the coefficient theta" (2026-10-27). Name the set of dummies and its groups, say that exactly one is 1 for each row,
  and say that interacting it with the term gives that term a separate coefficient in each group, which is estimated.
- **Don't let a table's baseline go by a shorthand name.** Table 8's "production model without age" was the Section 2
  model, and Thomas asked why the age candidates were not compared with it (2026-10-16). Name the baseline by its terms
  in the title, the row and the column.
- **Don't name a data source without saying who it is and why it is credible.** WAR, Patrick Bacon, PuckPedia and
  the trade ledger were named without either (2026-10-21). His notes are in `40_DOCS/Valuing_Players_Feedback.md`.
- **Don't write a number without saying what it is.** "Start 1.1506 against 1.1611; one to five seasons ahead 1.3598
  against 1.3689" drew: "I can just say random numbers too if I wanted to and act like they mean anything" (2026-10-21).
  Name the measure and its unit each time a figure appears (the forecast's root mean squared error, in WAR per 82), and
  say what a difference of that size means. "Best in the same test" is shown, not asserted.
- **Don't leave a term in an adopted model that is not statistically significant without a reason Thomas has
  accepted.** Position at p = 0.404 in the games share, age squared at p = 0.111 in the chance of playing and linear
  production at p = 0.113 in the prospect model drew: "I'm getting tired of seeing things that aren't statistically
  significant in these results" (2026-10-21). Before a table of an adopted regression goes to him, list each term with
  p above 0.05 and either test dropping it or state why it stays; never show one in silence.
- **Don't state a claim the document does not show.** "Goaltenders' WAR varies far more from season to season" and
  "the signal was judged too weak": "You cannot simply state that, you need to show proof" (2026-10-21). Give the
  figure, or a table, that shows it.
- **Don't label a column or a date by what it should hold; read what the code puts there.** "Valuing Players" v4 headed
  Sissons's column "WAR per 82" when `pick_curve.py` stores season WAR with only the league's shortened seasons scaled, and
  said his control ended after 2021-22 when `price()` stops at `window_end - 1`, 2020-21 (found by an outside review,
  2026-10-22). Name the measure from the line that computes it, and a season range from the loop that walks it.
- **Don't run several tested figures through a paragraph.** Four errors and two p-values in prose drew "Shit like this
  is where a table is helpful" (2026-10-21); so did a list of five comparable players with their weights.

### The writing-style paragraph CLAUDE.md carried until 2026-12-18

CLAUDE.md's "Working style" section summarised the skill in this paragraph, which now points to the
skill instead. Kept verbatim for its history (the skill holds each rule it names):

> In reader-facing documents (anything in `40_DOCS/` written for Karl or the thesis): the writing-style
> skill, version 2.4 (2026-12-16, with the patterns of Sydney Ambury's copy-edit of "Valuing Draft Picks": one fact per
> sentence and doc_check's 30-word LOOK, outside facts cited where stated, terms defined at first use, both ends of every
> window, data or model for each figure, tense; the version-controlled copy is `40_DOCS/writing-style/SKILL.md`). Its seven
> non-negotiable rules (N1 to N7, taken from Karl's own papers) come before every other rule in it. N1 is the structure
> Karl asked for, as Thomas built it in his own rewrite of "Valuing Draft Picks" (2026-12-16): the document is a chain of
> questions; it opens on the problem before the procedure; each section opens on what is settled and the question left
> (no closing bridge repeating it); each paragraph names its kind first; verdicts follow their evidence; detail that does
> not move the argument goes to a table or is cut. Read N1's "Why this structure works" before drafting or reviewing. Those
> documents are written for an economics committee: impersonal (no first person, "we" and "our" included), with the standard
> econometric terms (dummy variable, interaction term, regression, out-of-sample RMSE), each defined once
> at first use, and plain sentence structure. Plain English there governs the sentences, not the
> technical terms; folk English such as "yes-or-no input", "the fit" or "held-out error" is what Thomas
> asked to retire (2026-11-25). Every build of `model_doc.js` and `findings_doc.js` runs
> `25_TESTS/doc_check.py` on the file it writes and prints the count of each banned pattern (each hit goes
> to `30_OUTPUT/doc_check/`); clear its BAN list and read each LOOK hit before handing a document over.
> The installed skill lives in the claude.ai plugin, so a plugin sync can overwrite the merged version
> with the old one: after a sync, compare the installed SKILL.md with the repo copy by hash.

- **2026-12-29: goaltenders written as prose, under new names.** The Goaltenders section of "Valuing Players" described each step in about 850
  words, and called the 50/30/20 average of season WAR "average" where Section 1 calls it trailing WAR. Thomas: "This is so much text that could be
  explained in tables" and "Why call it average when it isn't for players? Terms need to be consistent". Steps that repeat an earlier section go in a
  side-by-side table (writing-style skill 1.3); check the earlier section's names before naming a measure.
- **2026-12-29: a section opening that restates the procedure.** The example section opened "Each step has been applied to Pacioretty in turn, and what
  remains is to sum his seasons ...". Thomas: "just say we can completely value the two players and compare them". Open on what the reader can now do.
- **2026-12-29: limitations he cut.** Thomas deleted most of the limitations moved into the text the day before: the release of Bacon's figures, the
  in-season trade, the thinner record, the low forecast for the best players, the quality behind long contracts, and retirements. Do not add them back; a limitation earns its place
  only where the reader needs it for the choice in hand.
- **2026-12-30, a choice explained past the point (Valuing Players, restricted free agents).** I rewrote the paragraph for three groups of contracts, with a test for each. Thomas rejected most of it: "it goes way too into the
  weeds. The important thing is that RFAs may be priced differently, but we choose to not because of bargaining power dynamics." State what might differ, the choice and its reason; the group-by-group tests stay in the records.

## Working with Thomas

*Read before:* putting a question, a decision or a to-do list to Thomas, and before closing a turn.

- **Don't ask for a decision on something by its name alone.** "Decide whether to keep
  `claude/nifty-euler-u5c5vm`" meant nothing to Thomas (2026-09-25): a branch name, like a model
  label, says nothing about what it is. Say what it does and what keeping or dropping it changes,
  then ask.
- **Don't put a decision to Thomas as a list of version labels.** Script labels for test versions
  (A1, C2, K) are filing labels like model codes. In the question itself, say in hockey terms what each
  option changes and what it costs; a table of labels from an earlier message is not enough. Twice in
  one session he could not decide: the departure-rule choices had to be re-explained, and a question
  offered to "drop K" without saying K was the chance of playing fitted only on contracted seasons
  (2026-10-05).
- **Don't put an item to Thomas without saying what he is asked to do.** A to-do list read back
  to him had an entry that was only a list of meeting topics, with no verb; he could not tell
  whether it was a task, a decision or an agenda (2026-10-04). Each item says do, decide, read or
  bring, and an agenda is labelled as an agenda.
- **Don't add your own angles to an item Thomas asks to queue.** Asked to queue "look into offer sheets with the
  model", the entry added two suggested angles (offer-sheet players against their compensation picks; a cap on
  control-year value). His question was only whether offer sheets are under-used (2026-10-14). Record the item in
  his words, with what the record shows about it; suggest angles in chat, if at all, not in the queue.
- **Don't turn Thomas's own answer, or a settled choice, into a check owed.** A list asked him to
  verify a games-played average he had read off the data himself, to decide yardstick changes that
  had already been tested, and to check a script's handling of future picks after he had decided
  the rule (2026-10-04). If he stated it or the record shows it decided, it is not open. Doubt about
  it is a question to ask once, not a queue item.
- **Don't list a dated to-do from the state files as still pending without checking it still
  stands.** A 2026-09-28 stock-take reported "read through Docs 1-5 and check their page layout"
  as open because the queue still said so; the item was weeks old and long overtaken. When an
  open item is more than a couple of weeks old and nothing has touched it since, say its date
  and ask whether it still applies rather than listing it as live work.
- **Don't attribute a line in a meeting transcript by its speaker label.** The transcription's "Speaker A" and
  "Speaker B" swap between Thomas and Karl mid-meeting. A reply credited Karl's guess (half of the players who
  reach the NHL do it in their first season) to Thomas; Thomas's guess was about 10% of first-rounders
  (2026-10-15). Before saying who said something, check it against what each person would say (Karl asks about
  method, Thomas explains hockey), and when it is still unclear, say so instead of naming either.
- **Don't run Stata unasked.** A check of the export in Stata batch mode drew "why are you running stata commands?"
  (2026-10-23). Running the regressions in Stata is Thomas's work for the supervisor, who asked to see him run them; the
  model's checks run in Python. Write Stata commands for him to run, and say they are untested in Stata.
- **Don't redesign how Thomas works when he asks for something to be simpler.** Asked for the Stata data "pulled in a
  single command at the beginning", a build loaded thirteen files into Stata frames, which left the Variables window
  empty, and the guide grew into an explainer with codebook tables. Thomas: "When I load the data it should just all be
  there in the variables section. I wanted the md file to just be the command I need to write out to get the regression
  for each thing." A second reading, one stacked dataset, drew "I didn't say it all had to be one dataset. I want to
  import csvs" (2026-11-08). Keep the plain, standard route (import a CSV, run the command); when a request admits more
  than one build, ask which before building.
- **Don't leave a variant Thomas asked to see as a side check without asking whether it replaces the main one.** Asked to
  see who is overpaid "without this rule and just if they got that type of asset at all", the any-player version was run
  and added as one bullet beside the main-player table. Thomas: "I thought we agreed to switch to just yes or no on the
  trade types" (2026-11-18). When the variant is his idea and he likes it, ask in the same reply whether it becomes the
  main specification, and say what changes in the findings if it does.
- **Don't close a turn on a side question when the main problem is in front of you.** After the Stata pack was built and
  Karl's papers were compared with "Valuing Players", the wrap-up asked whether to write in the first person. Thomas:
  "it's kinda insane that after all that you choose to ask about impersonal writing. the issue is right in front of you"
  (2026-12-14). The problem was structural, and part of its cause was our own writing-style skill, which banned the
  roadmaps and section openings Karl asks for. End a turn on the decision that matters most to what was just found, and
  when a rule we wrote causes the problem, say that first.
- **2026-12-28: the wrong next section.** With Section 1 of Valuing Players signed off, Section 2 was next, but it was held back for a modelling decision
  and Sections 3 to 5 were reviewed instead. Thomas: "my bad man we need to start section 2. surprised you didn't catch that". The next unwritten section is
  the next task. When a decision affects part of it, draft it on the model as locked, keep the affected sentences separable, and say so; if Thomas asks for
  something further ahead, say what is next before starting it.
- **2026-12-29: comments left aside.** Thomas had said to act only on his model questions "at this time". After his next review the writing comments were still
  held back and listed as open. Thomas: "No, I wanted you to go through all the comments I left so far, since where I left off is about halfway through the
  document." A limit on one round ends with that round: when he saves a new review, work through every open comment in the file.
