# DECISIONS — NHL Trade Market Efficiency

**Change log, 2026-09-23f (skater contract valuations read contract state at the signing):** Review of
`1b7d9a7` merged (`150bca1`). The skater valuation caller, `attach_forecasts`, read participation's
contract state at 1 July of the page. **Fixed:**
- `contract_price_model.py` v1.5 reads it at each contract's signing for any model that reads
  contract data;
- `ability_forecast.py` v1.9 adds `p_play_signed`, with the beyond-fit tail on
  `predict_beyond_fit`'s own rule, and `reads_contracts`;
- the leader, which reads none, is unaffected bit for bit.

**Check 42** drives the real caller. It reproduces Chara 2021 at 33.7% (1 July) against 58.9% (at
signing). A 1 July copy must reproduce the page valuation exactly, including a seven-year deal's
extrapolated tail, and the leader must be unmoved. It fails when the date is ignored or the tail's
decay is dropped. Suite **42 passed, 0 skipped, 0 failed**.

**Rerun** (`run_skater_contract_test.py` v1.1; season results unchanged):
- **First-season participation on 1,458 priced contracts:** the leader predicts 0.782 against 0.900
  played (-0.118 [-0.136, -0.101]); contract only 0.845 (-0.055); as known 0.902 (+0.002).
- **Dollars on the leader's line:** leader $3.533M; contract only / observable $3.517M (100%, both
  lines; bias -0.597 -> -0.549); as known $3.500M (100%, set aside on identification grounds);
  period only 0%.

**The 23e dollar table and its "keep the leader" recommendation are withdrawn.** Revised
recommendation, pending Thomas: adopt visible contract status only for the skater leader's
participation. The stated assumptions are vendor completeness from 2018, and training at 1 July
against valuing at the signing (5.5 points still low). This skater result also bears on the goalie
baseline (goalie observable $6.880M against none $6.932M on its fixed line); flagged, not reopened.
No production code changed; no locked decision reopened.

**Change log, 2026-09-23e (matched skater contract-data test):** `run_skater_contract_test.py`
v1.0; `ability_forecast.py` v1.8 (the participation mixin carries `CONTRACT_STATE` and
`PART_EXCLUDE`, with defaults that reproduce every recorded run). The leader (`A1HingeExposure`, no
contract inputs) is compared with four matched versions that differ only in participation's
contract inputs: as known, observable, period only, contract only.

**The skater export carries survival too, more mildly.** Under a visible contract, skaters played
the next season 97-100% of the time on the 2010-2016 pages, against 90-92% from 2018.

**Participation and season WAR** (40,510 forecasts each):
- **leader:** 0.1340 / 0.8155;
- **as known:** 0.1326 / 0.8147 (100%/100%);
- **observable:** 0.1328 / 0.8150;
- **period only:** 0.1340 / 0.8156 (29%/27%; no gain, unlike goaltenders);
- **contract only:** 0.1328 / 0.8151 (100%/100%).

The leader's and the old definition's figures reproduce the 2026-09-22 ablation exactly.

**Contract dollars**, point valuations and realised production on the leader's line, 1,176 ended
terms: RMSE is leader $3.533M, as known 3.525 (89%), observable 3.541 (12%), period only 3.537 (0%),
contract only 3.528 (91%). The sensitivity line gives the same ordering.

[WITHDRAWN 2026-09-23f: valuations read contract state at 1 July, not the signing; see 23f.] **Recommendation (not adopted; Thomas's decision): keep the leader without contract inputs.**
Visible contract status is the only input that helps on the declared scores, but by 0.05% of season
WAR RMSE and $5k of $3.5M in dollar RMSE (91%, not 95%). It would rest on an unverified vendor
completeness assumption, and the goalie baseline also reads none. Contract status only is recorded
as the best-supported alternative. Caveat: under the observable definition, visible status is zero
for every pre-2018 row, so it is not fully separable from a period contrast; the period indicator
alone doing nothing makes that unlikely to drive it. Point valuations only; the matched path
simulation was not rerun. No production code changed; no locked decision reopened.

**Change log, 2026-09-23d (goalie participation baseline adopted; goalie branch frozen):**
**Adopted on Thomas's confirmation:** no contract inputs as the provisional goalie participation
baseline (`run_goalie_participation.PART_VARIANT = "none"`, v1.6), with production's ability
forecast. It is not the dollar-accuracy winner: on one fixed line it beats the old specification in
32% on squared dollar error (RMSE 6.932 against 6.882; bias -0.007 against +0.566), and for the rate
forecast in 10%. The trade-off is recorded at the switch.

The other specifications stay runnable by name, and every control-year output now carries its
specification's name (v1.4). Check 34's signing-date test is pinned to a contract-reading
specification (`repair_checks.py` v3.0).

**The goalie chain was rerun on the baseline:**
- **participation:** Brier 0.1958 against 0.2470 flat; season WAR MAE 1.410;
- **rate runner:** production's total stays the more accurate season forecast (RMSE 2.065, rate arms
  1%);
- **price line:** level only 0.006882, beats no terms in 100%; slope 33%; UFA ratio 0.77;
  priced-contract participation now 5 and 11 points low in the first and second seasons;
- **control years:** informed $1.051M / $1.091M on 21 contracts; contract PIT mean 0.486; floor
  excess +5.0 [-2.3, +12.9].

**The goalie branch is frozen as a sensitivity** (`40_DOCS/model_evidence/Goalie_Branch_Baseline.md`); the
deferred items are listed there. Earlier goalie reports carry a pointer to it. Suite **41 passed, 0
skipped, 0 failed**. No production code changed; no locked decision reopened; D7 not settled.

**Change log, 2026-09-23c (goalie participation review closed; baseline recommendation recorded):**
Closure `c2c57ef` merged. Qualification applied: no 2018 step is clearly detected in the annual
residuals, which does not prove none exists (report reworded; 23b entry marked). The review added
the missing dollar arm. No contract inputs, production forecast, fixed line: RMSE $6.931M (current
$6.882M), bias -$0.006M, beats current on squared error in 32%; it also worsens the rate forecast's
squared dollar error. **Recommended provisional goalie participation baseline: no contract inputs**
(simplest; no vendor-specific 2018 boundary; no completeness assumption), with the production ability
forecast. It is not the winner on the declared dollar-accuracy score; the other specifications stay as
sensitivities. **Recorded as pending Thomas's confirmation; nothing adopted.** Adopting it means
rerunning the goalie price line, rate arms and control years on it. No code changed this entry.

**Change log, 2026-09-23b (goalie participation: the period indicator separated from contract status):**
Review of `c4ddcf0` (`9cddb43`) merged. `run_goalie_participation.PART_VARIANTS` names five
participation specifications, read by the scored arms and the price runner together; the default is
unchanged. `run_goalie_participation_top.py` v1.1 scores all five; `run_goalie_control_years.py`
v1.3 takes `--participation <variant>`.

**The correction.** Under `contract_state="observable"`, the "unknown" column is a before/after-2018
period indicator, the same for every goaltender targeting a season. Scored apart:
- **period only:** Brier 0.1927, season WAR RMSE 2.062;
- **contract only:** 0.1956, 2.065;
- **none:** 0.1958, 2.065;
- **observable (both):** 0.1940, 2.062.

In paired resamples:
- period only beats none in 100% (Brier) and 99% (WAR);
- contract only beats none in 67% and 51%;
- period only beats observable in 91% on Brier, tied on WAR (55%).

**The attribution of the gain to contract information (2026-09-23) is withdrawn.** Removing the
export-membership signal stays supported: every replacement beats current in 99-100% and removes the
confident-fifth over-prediction.

**The period term is not a level step.** [CORRECTED 2026-09-23c: no step at 2018 is clearly detected; that
does not prove none exists.] The no-contract model's observed-minus-predicted by target
season is within +-0.06 every year with every interval including zero. The indicator's gain sits at
three to five seasons out on the later pages, tied to the vendor's coverage year rather than to
goaltending.

**Contract dollars, one fixed line:**
- **production:** squared error current 6.882, observable 6.880 (51%), period only 6.932 (33%);
  bias +0.566 / +0.187 / -0.064;
- **rate:** squared error 6.923 / 6.961 (24%) / 7.033 (10%).

No replacement improves the primary dollar score; period only is worst on it and best on bias. **The
2026-09-23 "noise dominates the dollar error" reading is withdrawn:** the experiment shows this change
does not lower squared dollar error, not why.

**Check 41 reworded:** contract state is the export's, true only under the completeness assumption.
Suite **41 passed, 0 skipped, 0 failed**.

**Which replacement is a decision, not a result; nothing adopted.** Skaters flagged the same way. No
production code changed; no locked decision reopened.

**Change log, 2026-09-23 (why the goalie participation model was too sure):** Closure of the
control-year review recorded (`ea720e6`), with one wording correction applied: "calibrated" for the
pooled season diagnostics is now "the pooled diagnostics did not detect miscalibration in the
statistics tested" (report rewritten; 22i entries marked). **Diagnosis**
(`run_goalie_participation_top.py` v1.0):
- **Where:** the confident fifth's over-prediction (0.95 predicted, 0.86 played) is concentrated on
  the 2018-2020 pages and the 2023 target season (0.95 against 0.59). 81% of the missed cells are
  careers that had ended, not a key break (1%).
- **Mechanism:** the contract export is a snapshot. Every contract in it ends in 2018 or later, so on
  early pages "known to the export" and "under a visible contract" mean the goaltender went on to
  sign into the export's era; up to 2015 every goaltender under a visible contract played at
  horizons 0 and 3. From 2019 nearly all are known, and the known-but-unsigned play about half the
  time. Where the support rule dropped "under contract", "known" alone gave retired goaltenders
  0.92-0.96. This is the same selection as the birthdate finding, from the same source.

**Candidate** (`ParticipationModel(contract_state="observable")`, `participation_model.py` v1.6;
opt-in, default unchanged): contract state only for seasons from the export's earliest end year, with
before that season "not observable" for everyone, and the known-to-export signal dropped. Assumed:
the snapshot is complete for contracts ending from 2018.

**Results:**
- **Participation and season:** Brier 0.2056 -> 0.1940 and season WAR RMSE 2.073 -> 2.062 (both 100%
  of goaltender-resamples); bias +0.096 -> +0.043. The top fifth goes from +0.096 to +0.005 [-0.032,
  +0.052]. It beats no contract data (Brier 93%, WAR squared error 97%). [CORRECTED 2026-09-23b: the
  gain over no contract data belongs to the before/after-2018 period indicator the definition carries,
  not to contract information; see 2026-09-23b.]
- **Contract dollars, both runs repriced on one fixed line** (the current run's production line;
  realised target asserted identical): production's squared dollar error ties (51%, 58% on the
  sensitivity line) while its bias falls +0.566 -> +0.187. The rate forecast's squared error is
  slightly worse (24%, 30%) and its bias moves -0.159 -> -0.475.
- **Within-run calibration:** production's contract PIT mean 0.438 -> 0.472 (now inside); floor
  excess +13.9 -> +7.1 (production) and +10.2 -> +4.1 (rate).

**Plumbing:** `GP.PART_CONTRACT_STATE` switches arms and price runner together; the control-year
runner takes `--participation` and pickles draws for cross-run repricing. Check 41 added. Goalie
outputs are byte-identical at default. Suite 41/41 (see session log).

**Flagged:** the skater contract features read the same export, so the skater contract ablation and
the open skater contract-data decision were measured with contract state as known; the matched
skater test should use the observable definition. Nothing adopted; no production code changed; no
locked decision reopened.

**Change log, 2026-09-22i (goalie control-year review: scoring and calibration corrected):**
`run_goalie_control_years.py` v1.1; `predictive_interval.py` v1.3; check 40. **(1) One scoring
currency.** Version 1.0 priced each forecast's realised dollars on that forecast's own line, so the
target moved with the forecast ($0.51M a contract on average, $5.57M at most). SCORING_LINE, the
default forecast's line, is now declared. It prices both forecasts' valuations and the realised path,
and the realised target is asserted identical across forecasts; the rate line is the sensitivity.
Results on 133 ended terms: the rate forecast's simulated value has lower squared error in 44%
(production's line) and 46% (rate's line) of goaltender-resamples, and lower absolute error in 100%.
Point values: 27% and 32% on squared error, 96% and 98% on absolute. **Withdrawn: "production's
simulated value beats the rate's in 64%."** On squared dollar error the forecasts cannot be
separated. Production stays the provisional default without a dollar advantage. Own-line scoring is
kept as a labelled sensitivity. **(2) Calibration with lumps.** **Withdrawn: "the simulated band is
too wide" (93% in the 80% interval) and "the season band is too narrow on played seasons (66%)."**
The floor puts about half of each contract's draws on one value, and the season has a lump at zero.
Replaced by the randomized PIT (`randomized_pit`, `mixture_pit`) and coverage relative to the model's
own draws. Contract level, production: PIT variance 0.078 [0.066, 0.088], central 80% 0.789,
mean 0.438 [0.391, 0.486] (too high in location, not wrong in spread); excess over own-draw coverage
+3.7 [−0.7, +7.4] at 80% and +7.5 [+1.4, +13.2] at 50%. Rate: all PIT statistics within their
intervals. Both under-predict floor-level outcomes: +13.9 [+6.4, +21.5] and +10.2 [+2.7, +17.8]
points. Season level: the conditional band on played seasons is calibrated (central 80% 0.795,
variance 0.083), and the whole mixture is calibrated [CORRECTED 2026-09-23: too strong; the pooled
diagnostics did not detect miscalibration in the statistics tested, which can coexist with subgroup
errors]. Participation is over-confident in its top
fifth (0.95 predicted, 0.86 observed; +0.096 [+0.057, +0.141]). **The repair target is the
participation model's top end, not the band width**; established as a calibration failure, not yet
as a cause. Check 40 is a calibrated-by-construction lumpy forecast. Naive coverage is 89% and 84%;
the randomized PIT is uniform. The check fails if either PIT stops randomizing (mean and full
histogram held, since the central share alone passed an unrandomized PIT). Suite **40 passed, 0
skipped, 0 failed**. No production code changed; no locked decision reopened.

**Change log, 2026-09-22h (goalie control years and contract dollars):** Built
`run_goalie_control_years.py` v1.0 on two forecasts declared in advance: production's total (the
default) and the rate decomposition (the sensitivity). Squared dollar error is primary. It reuses
`price_span` (new optional `blocks` and `extra` arguments), `rule_guards` (factored out of the
skater runner), `forecast_blocks` (new `model_factory`), and the pooled level-only price line folded
into the intercept for goaltenders (fold asserted exact). Participation in the band is dated at the
signing; the simulated forecast's expected season is asserted equal to the priced forecast on every
contract (gap 4.4e-16). **Two defects fixed.** (1) Goalie models read their page from the fit, so a
replay on an earlier page would have scored production's projection against seasons it had read.
It was latent, because no goalie model had been replayed. `GoalieModel._at_page` now dates
predict-time state from the page asked about; goalie outputs byte-identical; check 38. (2)
`npv_simulation.Persistence` searched on unconstrained error and clipped after, returning curves it
never scored. The goalie 2018 page read 0.95 at one season against observed 0.25. The weights are
now constrained inside the search (`_fit_curve`, NNLS with the sum held to one); check 39. The clip
had bound on the skater 2015 page (0.396 -> 0.385), which prices no contract; skater simulation and
control-year outputs agree to 1.2e-8 dollars. **Results.** 263 development goaltender contracts;
137 simulated on both forecasts; 74 own control years, of which 21 reach the simulation (selection
toward goaltenders with an NHL record). Control value, deciding as you go: $1.072M on production's
forecast and $1.163M on the rate's (rank correlation 0.908); production's rule $0.129M; seeing the
path adds $0.036M. Term, simulated against point value: +$0.914M and +$0.862M. Against realised
dollars on 133 ended terms: production point RMSE 6.859 (lowest), production simulated 6.882, rate
simulated 6.953, rate point 7.002. Rate against production, simulated: lower squared error in 36%,
lower absolute error in 81%. [CORRECTED 22i: each forecast was scored on its own line and own target; in
one currency the rate forecast wins 44-46% on squared error and 100% on absolute.] Bias: rate simulated -0.069, production simulated +0.566. **The
simulated band over-covers** (80% band 92-93%, 50% band 74-79%, on every page). [WITHDRAWN 22i: the floor's lump inflates naive coverage;
by randomized PIT the spread is not shown to be wrong, production's location is too high, and
participation is over-confident at the top.] The season band
covers 81% overall, but 66% of played seasons and 100% of unplayed ones. The simulated goalie
premium is not to be cited until the band is recalibrated. Production stays the default goalie
forecast. Suite **39 passed, 0 skipped, 0 failed**. **Also corrected:** the rate x share wording
(22g, marked). No production code changed; no locked decision reopened; D7 not settled.

**Change log, 2026-09-22g (goalie rate review repair, and two decisions recorded):**
(1) **One conditional forecast.** The price runner built its share of the schedule separately from
the scored "rate, flat norm, share model" arm, and the two fell back differently where the share
model had no fit (435 cells, up to 1.6 WAR before participation). Now `run_goalie_rate.py` v1.1 holds
`ConditionalSeason`: the rate, the share, the fallback and the horizon clamp in one place. It is
called by the scored arm and by `run_goalie_price_line.py` v2.4. `GB.trailing_share` and
`GP.role_share` were extracted as the single share rules; the bake-off, participation and rate
outputs are byte-identical before and after. Effect: 8 contracts change, at most 0.0076 WAR per
season. Price figures: level-only 0.008503; level and slope 0.008626; no terms 0.010027; decomposed
against production under the level, 67% (was 68%); UFA ratio 0.81; the slope still fails (28%).
(2) **Check 37**: the consumer equals the scored arm on every development page and horizon 0-7
(4,759 cells, gap 0; 1,235 on the share fallback, 1,235 on a borrowed rate horizon, 1,076 clamped).
Mutation-tested with the old fallback and with a consumer-only wrong clamp. Suite **37 passed, 0
skipped, 0 failed**. (3) **Decided: production's season total is the default goalie season forecast;
the rate decomposition is carried as a sensitivity** into the control-year work and is not promoted on
calibration alone. (4) **Decided: squared error is the primary score** for point forecasts that
enter an expected-value sum, with mean absolute error and bias by horizon and role alongside, declared
before the next comparison. (5) Recorded qualifications: the games-weighted rate fit targets an
exposure-weighted rate. Rate times share equals the expected season only if the two are uncorrelated
given the anchor, so a joint rate-and-workload path must define its target. [CORRECTED 2026-09-22h:
too strong. The games-weighted rate is E[G R]/E[G], and times the mean share it equals E[R S] without
zero correlation; the covariance term applies to the unweighted mean rate. What stands: the identity
needs compatible conditioning and correct components, and a path through a floor or option needs the
joint distribution.] And the lowest WAR error
is not automatically the best dollar valuation, because the floor and control options are nonlinear,
so candidates are also validated on expected dollars and simulated distributions. No production code
changed; no locked decision reopened; D7 not settled.

**Change log, 2026-09-22f (the goalie rate forecast):** Built `run_goalie_rate.py` v1.0. It
forecasts WAR per 82 in a season he plays: his last three seasons pooled by games and recency,
shrunk toward a norm by the games behind them, with k (the games at which his record and the norm
weigh equally) fitted per horizon, and the norm flat or linear in trailing share. Fitted on outcome
seasons strictly before the page, games-weighted, no age. **Results, development pages:**
(1) As a per-game forecast it beats production's implied rate (season total over trailing share):
games-weighted error 3.903 against 4.157, 100% of goaltender-resamples. (2) The shrinkage is heavy
and grows fast: k is 120-160 games next season and 600 to "no weight at all" from three seasons
out. (3) The role norm adds nothing (season MAE 1.439 against 1.441; rate error identical); the flat
norm is carried. (4) **As a season forecast, production's shrunk total stays the most accurate on
both scores**: MAE 1.432 against 1.439-1.466 and RMSE 2.073 against 2.098-2.105 (the rate arms lose
on squared error in 98-99% of resamples). It ranks goaltenders better at every horizon (correlation
0.431 against 0.395 next season, 0.220 against 0.151 four out). (5) The rate decomposition is
better calibrated: pooled bias +0.096 -> +0.002 (trailing share) / +0.030 (share model). With the
share model the mean absolute bias across role thirds is 0.079 against production's 0.142.
(6) **The share model no longer hurts on squared error once the rate is real** (-0.020 to -0.027,
lower in 66-70%) but still worsens MAE (+0.025, lower in 0-1%). The 22b diagnosis (production's
total cannot take a modelled share) holds in part, not in full. (7) A season-loss fit (weight
games squared) made everything worse (MAE 1.503, RMSE 2.120, bias +0.166) and is not in the runner.
**Price line** (`run_goalie_price_line.py` v2.3, section 4): the decomposed forecast prices 165 of
205 goaltender contracts (the rest have no 10-game season in the window). On the 137 both forecasts
can price, level-only error is 0.008503 against 0.008635 (better in 68%, not decisive). With no
goaltender terms it is 0.010026 against 0.011131 (99%). The slope still does not earn its place
(28%). The whole-path UFA ratio is 0.81 against 0.73 on the same subset, so the slope remains
unstable. **Which goalie forecast the model carries is a decision, not a result**: accuracy and
ranking favour production's total, calibration favours the decomposition. Production's projector
stays the benchmark and nothing is adopted. Check 36 added; mutation-tested with three mutants
(window reaching the page, pooling by seasons, forecast overshooting its own rate). Suite **36
passed, 0 skipped, 0 failed**. No production code changed; no locked decision reopened; D7 not
settled.

**Change log, 2026-09-22d (closing the goalie participation review):** Four repairs, one recorded
result withdrawn, and the checks strengthened. **(1) Singular participation designs, the cause of the numerical
discrepancy.** When every player the contract export knows about is also under contract,
`under_contract` equals `1 - contract_unknown` and the logistic design loses a rank; the regularised
fit then either reported convergence with an arbitrary split (goalie 2018 page, one season out: +6.88
against -3.99) or raised a singular-Hessian error and fell back to fewer features (2019, two out).
Which branch runs depends on floating-point details, so two machines can differ on the same rows; that
is the inferred mechanism for the review's 0.2101/1.446 against 0.2075/1.437, located at the colliding
horizons but not observed on the reviewer's machine. `participation_model.py` v1.5 drops redundant
columns in a fixed order until the design has full rank. Corrected goalie figures: participation Brier
**0.2056** against the flat rate's 0.2470 (100%), predicted 0.575 against 0.553 observed; season WAR
error 1.488 -> **1.432** (100%), pooled bias +0.100 -> +0.096. **(2) The same defect hit fifteen skater
fits** in the contract-using variants (2015-2019 pages, one to five seasons out) and over-predicted
participation on the page (0.556 against 0.406 at 2019, five out). `run_contract_ablation.py` v1.0
re-measures the Phase 2 ablation on one harness: adding contract data changed WAR error by +0.45% to
+0.98% at one to five seasons out before the fix, and by +0.03% to +0.27% after it (intervals include
zero at one, three, four and five seasons out; +0.27% [+0.13, +0.42] at two), with participation Brier
0.1326 with contracts against 0.1340 without. **The Phase 2 finding that contract data hurts the
forecast is withdrawn in conclusion**; the leader's choice to fit without contract data is an open
question, not a locked result (WORK_QUEUE). **(3) Contract state in the goalie price runner dated at the
signing**, not 1 July (`run_goalie_price_line.py` v2.2): 95 of 205 contracts change here (the review
counted 92 with its training fit held fixed; the fits under this count changed with the rank fix, and
the two counts are not separately reconciled). Gillies, signed 16 July 2018: 44.4% -> 92.7% first
season, 41.2% -> 99.5% second. Calibration on the priced contracts' own seasons: first season
predicted 0.822 against 0.761 played, second 0.797 against 0.794 -- a six-point gap in the first
season, recorded, not corrected. The forecast moves +0.111 WAR on average, 0.223 in absolute terms, up
to 1.235. Refitted: no goaltender terms 0.010001, level only **0.007017**, level and slope 0.007153;
level beats none in 100%, slope beats level in 22%; last-fit whole-path UFA response $2.079M skater /
$1.642M goaltender (ratio **0.79**; RFA 0.78). The ratio has now read 1.07, 0.75 and 0.79 across three
versions of the forecast; **the goaltender slope is unstable, the specification provisional, D7 not
settled.** **(4) The bias inference corrected** (see 2026-09-22b): the participation model improves
accuracy but does not eliminate the pooled bias; its causes are unresolved. **(5) Checks.** Check 34
rewritten to exercise the fit with future rows present (full table, poisoned full table and truncated
table give identical coefficients), to require a fitted rather than constant predictor, and to test
the signing date synthetically and on Gillies; check 35 added for the rank rule. Mutation-tested: a
constant 0.999 predictor, an ignored signing date and the rank rule switched off each fail. Suite
**35 passed, 0 skipped, 0 failed**. Nothing adopted; no production code changed; no locked decision
reopened.

**Change log, 2026-09-22b (the goalie participation model):** Built
`run_goalie_participation.py` v1.1; `participation_model.py` v1.4 gains `exclude`; `_anchors` gains
`cols` (skater anchors byte-identical, asserted). Participation (does he play at all) and share of the
schedule given that he plays are modelled and scored separately, with ability held at production's
projector. **Recorded as a finding: for goaltenders, birthdate availability is selected on the
outcome.** Birthdates come mostly from the contract export, so goalie anchors with one play at
about 0.90 at every horizon and those without at 0.56, 0.26 and 0.12 at zero, three and five seasons
out. The skater model's rule of dropping ageless rows therefore fitted only survivors (about 0.87
predicted everywhere against 0.72 falling to 0.37), and a has-a-birthdate flag in the first share
model was a leak. Age is excluded from both goalie models; experience from the panel stands in.
Results: participation Brier 0.2075 against the flat rate's 0.2470 (100% of goaltender-resamples),
predicted 0.580 against 0.553 observed; share model better on played seasons (0.1686 against
0.1801); season WAR error 1.488 -> 1.437 with participation and trailing share. The share model
worsens season WAR (1.581) because production's season-total projector, shrunk toward a
starter-level average, cannot be decomposed into rate x share; a goalie rate forecast is required
before it can be used. The pooled WAR bias did not move (+0.100 -> +0.104). [CORRECTED after
review: this was read as showing the bias is not a participation artefact, which does not follow --
better average participation can leave errors for high- and low-production goaltenders offsetting
differently in WAR. Supported: the participation model improves accuracy but does not eliminate the
pooled bias, whose causes are unresolved.] The price line refitted on the updated forecast keeps the level-only result
and shows the goaltender slope unstable (whole-path UFA ratio 1.07 -> 0.75 on a -0.003 WAR move in
the mean forecast). Goaltender specification provisional; D7 not settled. Check 34 added and
verified by putting age back in. Suite 34 passed, 0 skipped, 0 failed. Nothing adopted; no
production code changed; no locked decision reopened.

**Change log, 2026-09-22 (answering the goalie price-line review):** Two conclusions of 09-18b
withdrawn, `run_goalie_price_line.py` v2.0. **(1) "Both the level and the slope differ; one market
with two terms; the open part of D7 settled for goaltenders" is withdrawn.** The comparison omitted
the simpler specification. On the same 174 goaltender contracts, a goaltender price LEVEL on the
shared win slope gives 0.007457 of cap share in mean absolute error (bias +0.000145) against 0.007489
with a goaltender slope added; the level beats no goaltender terms in 100% of goaltender-resamples
and the slope adds nothing (10%). Recorded as: goaltenders need an adjustment on the shared line and
the level carries it; the slope has not earned its place; that is not evidence of equal slopes; D7 is
**not** settled and the goaltender specification is provisional. **(2) "Dollars per win" is
re-labelled** as the partial slope on the season-average forecast with first-year production held
fixed, for an unrestricted player. The defined response -- one more expected win in every season,
every term the forecast enters moving with it -- is $2.022M for a skater against $2.167M for a
goaltender on the last fit (UFA; RFA $1.928M/$2.073M), a ratio of about 1.07 rather than 1.18, stated
as a change in the fitted annual price before the league-minimum floor and never as a contract value.
Also corrected: the development goaltender sample is 263 eligible -> 205 with a forecast -> 174 priced
(not 266); all lines use expanding samples at quarterly cutoffs (the goalie-only line does not use a
different window); and the bake-off's +0.167 WAR participation figure is an illustration of scale,
not a decomposition of the bias. Check 33 extended to the whole-path response and the level-only
specification and verified by substitution. Suite 33 passed, 0 skipped, 0 failed. Nothing adopted; no
production code changed; no locked decision reopened.

**Change log, 2026-09-18b (the goalie price line):** Built `run_goalie_price_line.py` v1.0, the
goalie branch's second step and the question that decides whether goaltenders can sit on the single
scale at all. One censored line over skaters and goaltenders together with a goaltender indicator
and an interaction, refitted at each signing quarter on contracts signed before it, so the
interaction IS the difference in dollars per forecast win. Fed by production's own projector, the
bake-off's winner; **its +0.101 mean error is not corrected and no price is moved to cancel it.**
**Result: a forecast win from a goaltender prices at $0.96M against $0.82M from a skater on the last
fit (ratio 1.18)**, with the window running 0.74 to 1.57 and the spread almost entirely in fits
under 600 contracts -- from 900 on the ratio sits between 0.87 and 1.22. Recorded as a conditional
association in an unrandomised market and never as the price of a win, and with the standing caveat
that the skater and goalie forecasts are built by different rules so part of any slope gap is that.
**Held-out error decides the structural question**: pricing goaltenders on the skaters' line
unchanged gives 0.0103 of cap share with a +0.0066 bias, adding the two goaltender terms gives
0.0075 and no bias, and a goalie-only line cannot be fitted at all on 266 development contracts
(200 are needed before each decision, so it prices five). [WITHDRAWN 2026-09-22: a goaltender level alone
delivers the improvement; D7 is not settled] For goaltenders the answer was given as one market
with two terms. `contract_price_model.contract_sample`
now takes a position group rather than assuming skaters, so both samples come off one census with
one denominator, floor and signing-date rule. Suite 33 passed, 0 skipped, 0 failed; the new check
recovers a synthetic goalie slope and refuses a contract signed after the decision, both verified by
breaking them. Nothing adopted; no production code changed; no locked decision reopened.

**Change log, 2026-09-18 (answering the goalie branch review):** Three findings, all real, all
fixed; `run_goalie_bakeoff.py` v2.0. (1) **The benchmark was not production.** The first pass
reimplemented the cascade from a reading of `contract_npv.py` that stopped halfway through the
method and missed three mechanisms -- no games filter on the lookup table, strict t-1/t-2/t-3 slots
with a stale anchor when t-1 is absent, and a **0.650** shrinkage target for that returning
population -- putting it up to 2.28 WAR from the real thing. The candidate now imports
`GoalieProjector` and calls it, the pattern the qualifying-offer check already used, and the
reimplementation stays in the bake-off honestly labelled "a simplified cascade". (2) **The paired
bootstrap joined across years**, on goaltender and horizon without the page: 3,683 intended pairs
became 19,853 rows. Now one-to-one and asserted. (3) **The ageing candidate never used age**: it
took the intercept of its own regression and applied one drift to every goaltender, so twenty extra
years of age moved nothing. **Corrected result: production's own projector is the best forecast
here (1.488 MAE) and nothing beats it**; the closest candidate is +0.003 and wins 34% of resamples,
so the 2026-09-17f claim of an improvement over production is **withdrawn**. **The bias is a diagnostic, not an
established defect** (qualified the same day after review): production's +0.101 mean error has a
career-bootstrap interval of -0.129 to +0.315 containing zero, and the shared participation
estimator predicts 64.1% of these seasons played against 55.3% observed -- a gap illustrated at
+0.167 WAR (an illustration of scale, not a decomposition of the bias; qualified 2026-09-22) and
carried by every candidate by design. Only the
DIFFERENCE between two candidates' biases is attributable here (+0.101 against +0.036), and no
dollar price downstream may be moved to cancel a pooled error; it is re-examined with the goalie
participation model. Weighting by workload is the clear negative (+0.097, 0% of resamples). **The ageing
claim is withdrawn and replaced**: the age slope is negative on every development page (-0.005 to
-0.088 WAR a season per year of age) while the common DRIFT is what flips sign (+0.117 on 2015 to
-0.106 on 2021), so nothing here says ageing is unidentified; the slope still loses to production
(+0.065, 0%). Suite 32 passed, 0 skipped, 0 failed, with four reintroduced defects caught. Nothing
adopted; no production code changed; no locked decision reopened.

**Change log, 2026-09-17f (the goalie branch opens):** Built `goalie_season_table.py` and
`run_goalie_bakeoff.py` v1.0, the next declared item. The goalie panel is produced in the skater
table's schema -- reusing its proration, rate, share, experience and birthdate rules rather than
restating them -- so the information set, harness and scoring work unchanged: 1,560
goaltender-seasons, 280 goaltenders, 82 a season. Six candidates on the same grid with one shared
participation estimator. **Production's locked goalie rule carries a +0.218 WAR bias at every
horizon**, because its league-average constant of 2.189 sits above the mean of the development
window; measuring that average at each page removes most of the bias and 0.071 WAR of error in 100%
of goaltender-resamples, and fitting the kept weight as the reliability it is meant to be gives
**0.43 rather than the locked 0.35**, worth another 0.020. Weighting by workload does nothing
(+0.003, 78%). An age term loses, and the finding is that it is **not identified on this panel**:
the fitted average change runs +0.117 WAR a season on the 2015 page to -0.106 on 2021, a sign flip
that is the Phase 3 survivorship problem on a twelfth of the sample. Production's flat carry is
therefore defensible because ageing cannot be measured on this evidence, not because it has been
ruled out. Also recorded: a goaltender's games share is a depth-chart role and not availability
(median 0.44), and no goaltender in the panel has played 82 games. Suite 30 passed, 0 skipped, 0
failed; the two new checks each verified by breaking the rule they guard. Nothing adopted, no price
line, no dollars; no production code changed; no locked decision reopened.

**Change log, 2026-09-17d (answering the control-year review):** Four findings, all real, all
fixed; `control_years.py` and `run_control_years.py` v2.0. (1) **Ownership is eligibility alone.**
The export's expiry status is an outcome -- "UFA no QO" is a club that declined to qualify the
player years after the signing -- and reading it removed the right from 101 contracts and a plain
"UFA" label from 45 more. `control_span` no longer takes the label and the suite asserts its
signature. Sample 252 -> **398**. Eligibility audited against the age-27 rule (89.3% exact, 130
earlier through accrued seasons, none later) and bounded by repricing the sample on the age rule
alone: +$0.026M a contract. (2) **The club conditioned on misses it never saw**, including seasons
the player spent out of the league; the review measured 188 of 252 first-year decisions moving and
26,519 path decisions flipping. It now conditions on played seasons and integrates the rest out,
which is exact because the joint law is Gaussian and participation is independent of it; the shape's
monotonicity, which makes observing production the same as observing the miss, is asserted. (3)
**The offer bands are dated** like the floor already was: the 2026 regime was ratified in the summer
of 2025, so earlier signings price 2026 control years on the rules they could see. (4) **The
headline compared three changes at once** and is withdrawn. Six rules now differ one change at a
time: **the value of information is $0.066M** a contract (deciding as you go against a baseline with
the same pricing and the same policy), the gap between the two specified stopping policies is $0.001M -- which bounds those two
policies and NOT the continuation option -- and **being able to walk away at all is worth $0.422M** -- six times the information. The $0.266M first reported is
the gap against production's rule, which differs in pricing, information and policy together. Also
recorded: production's `rfa_terminal_value.py` reads the same expiry label, and 130 of the 187
contracts where it carries no terminal value while this tree finds a right carry one of the two
labels it zeroes outright (97 "UFA no QO", 33 plain "UFA"). Suite 28
passed, 0 skipped, 0 failed, with each of the four defects reintroduced and caught. Nothing adopted;
no production code changed; no locked decision reopened.

**Change log, 2026-09-17c (the RFA walk-away and control years):** Built `control_years.py`
and `run_control_years.py` v1.0, the first item of the remaining valuation work. 252 of 1,217
development contracts expire with the player still restricted and so leave the club holding his
rights; 133 of them are one-year deals. Priced as a **stopping rule on drawn paths**, because
control is a right and walking away is final. Four rules on common draws, $M a contract over all
252: take every year 0.136, decide in advance off the point projection (production's D13 rule)
0.451, decide each year on what the path has shown 0.716, know the whole path 0.950. **Deciding as
you go is worth $0.266M a contract over deciding in advance.** A club forced to take every control
year LOSES money where it holds one or two. The informed rule's update is the simulation's own
fitted persistence, integrated through the empirical shape on a Gauss-Hermite grid rather than
substituted into it, with participation conditioned on the current state; it is asserted bit for
bit not to move when the future is redrawn, and to move when the past is. The ceiling is the best
prefix rather than stopping at the first loss -- an earlier draft used the myopic rule and it is not
a ceiling. Offer bands reimplemented here and cross-checked against production's implementation
($0.00 on 4,000 random cases). `rebuild_config.league_min_path` now dates the league minimum the way
`cap_path` dates the ceiling and carries the published 2026-29 schedule; `npv_simulation.draw_paths`
can return the latent normals and the played indicator; `exit_schedule` is factored out so the
control-year work does not carry a second copy of the marginal solve; `per_season` is now a thin
call on `forecast_blocks`, which answers for any seasons asked rather than the term only, so the
review scripts' four-element shape is unchanged. Suite 28 passed, 0 skipped, 0 failed; the three new
checks were each verified by deliberately breaking the rule they guard. Known approximation
recorded: the offer's base salary is the contract average rather than the final year's salary, which
understates the offer on front-loaded deals (155 of 593 measurable, 90th percentile ratio 1.10) and
so overstates the right. **Nothing adopted** -- the control value is written beside the contract's
surplus, never folded into it, because every comparison already run values a contract to its expiry.
No production code changed, no locked decision reopened, no reserved cohort unsealed.

**Change log, 2026-09-17b (answering the reconciliation repair verification):** The corrected
hazard effects reproduce contract by contract to within $4e-09 in an independent calculation and
all three integration mutations are now rejected. Two residual items, both fixed in
`run_production_reconciliation.py` v1.2. (1) The hazard arithmetic took season details from the
engine but total and terminal NPVs from the exported spine. They agree while the spine is current;
adding $1M to the saved totals alone produced **1,043 negative hazard effects**, which the runner
printed as a count without failing. Every figure now comes from the engine's own summary, the
saved spine is asserted to agree with it to within a dollar, and the nonnegative-hazard check is
an assertion made before any table is built. Both were tested by deliberately breaking them.
(2) **"912 comparable on every test" is withdrawn.** The 912 pass identity, season count, cost and
terminal value -- the same asset, whatever the date. **217 of them have a valuation year away from
the signing year**, leaving 695, and even those are not on the same information date. The date
flag falls hardest where the disagreement is largest (**17 of the 22 eight-year contracts**, 12 of
26 at seven), so the strictest screen leaves five eight-year deals, too few to report -- reported
as such rather than dropped. The `clean` flag is renamed `asset_ok`, with `date_ok` and
`asset_and_date_ok` beside it in the written artifact. Excluding on the date would hide the dating
difference, not fix it. No production code changed, no locked decision reopened.

**Change log, 2026-09-17 (correcting the reconciliation; answering the integration review):**
The 09-16j survival decomposition is **withdrawn**. `contract_npv.py` builds `surplus_no_survival`
as undiscounted contract surplus plus terminal value at its own reference date, so subtracting
production's NPV from it removed the discounting along with the hazard; its negative hazard
effects could not happen and were the tell. New `run_production_reconciliation.py` v1.1 imports
production's engine, prices every contract through it, and rebuilds a no-hazard NPV from the
per-season detail holding cost, discounting and terminal value: the hazard is worth **+$0.86M at
four years, +$1.69M at six, +$1.67M at seven and +$2.29M at eight**, against gaps of $5.03M,
$15.86M, $24.61M and $33.63M, with zero of 1,141 rows moving the wrong way. **The supported claim
is only that the exit hazard alone does not explain the long-contract gap**; the 09-16j claim that
the pessimism lives on the value side is withdrawn, since nothing here tests the aging path or the
price line and the two systems also differ in dating, terminal value and cost. Contract-ID
matching is now audited rather than assumed: production's sweep labels output with the ID it
requested and its engine can value another (10 rows), season coverage differs on 3, terminal
control value appears on 185, cost disagrees by more than 10% on 46 (the largest a cap hit an
order of magnitude from the contract's own AAV in the supplied spine), and the valuation year
differs from the signing year on 240; **912 of 1,141 are comparable on every test**, every row
keeps its place with flags and a written reason, and no production input was changed. Two framings
corrected: the two sides are not both discounted from the signing (production values from 1 July
of the first contract season), and term-group means account for **84.8%** of the squared variation
in the dollar gap rather than all of it. `run_valuation_integration.py` v1.2 renames the column
honestly to `production_surplus_nominal_no_survival`, decomposes nothing out of it, and adds the
guards that in-memory input mutations defeated (schema and duplicate-key checks, explicit merge
cardinalities, a final uniqueness assertion, a reserved-cohort refusal, a cross-artifact point-
surplus check to within $1, and named missing IDs). The `goalie_value_spine_v2.csv` float-
formatting guess is **withdrawn**: an independent rerun regenerated the file to the locked
`55c935dd...` exactly, so the container-local `7e481bf4...` is unexplained. No locked decision
reopened, no reserved cohort unsealed.

**Change log, 2026-09-16j (full-chain reconciliation against the production spine):** Thomas
supplied `goalie_value_spine.csv`; the goalie engine's Stage P parity gate passes at $0.000284 and
`contract_npv.py` prices 2,981 contracts (2,591 skater, 390 goalie) with median +0.29 and p10
-7.80 -- every locked figure exactly, alongside Stage 0a/0b, 6,892 priced skater rows and the k=0
identity at $0.00. `run_valuation_integration.py` now reconciles 1,141 contracts contract by
contract. **The gap is monotone in term**, -$0.39M at one year to **+$33.63M at eight**, while
rank correlation WITHIN each term stays 0.69-0.89 from three to eight years: the two systems agree
about ordering and disagree about whether long contracts are worth signing. **Removing
production's survival weighting explains -$0.58M of the $34.21M eight-year gap**, so the
long-contract pessimism is on the value side, not the exit hazard -- which contradicts the
standing note that the hazard was offsetting over-projection, now flagged. Recorded discrepancy:
`goalie_value_spine_v2.csv` hashes to `7e481bf4...` against the record's `55c935dd...` while every
content check passes; float formatting under a different pandas version is the likely cause and is
**not verified**. Neither side is scored against an outcome, part of the level difference is
definitional, and 22 eight-year contracts carry the largest gaps. No production code changed, no
locked decision reopened, no reserved cohort unsealed.

**Change log, 2026-09-16i (production chain runs; valuation integration built):** Thomas supplied
`contract_season_spine.csv`. Production's chain runs in this container for the first time and
reproduces its locked guards -- Stage 0a/0b PASS against the locked regression, 6,892 priced skater
rows, k=0 identity $0.00 on 397 shared rows -- through `skater_value_engine`,
`skater_forward_projection`, `rfa_terminal_value` and `exit_hazard`. Added
`run_valuation_integration.py`, which writes `contract_valuation.csv`: one row per contract, 1,217
contracts, 29 columns, join asserted, carrying cost, the adopted forecast's value and surplus, the
surplus under all five forecasts, the simulated distribution around the adopted one, and the
declared sensitivities. **Reconciliation against production's contract NPV remains blocked on
`goalie_value_spine_v2.csv`** -- `contract_npv.py` prices both positions and reads it at startup,
and `goalie_value_engine.py` cannot produce it here because its parity gate reads a previously
locked `goalie_value_spine.csv` that is also absent. Also folded in the closure review's three
qualifications. No production code changed, no locked decision reopened, no reserved cohort
unsealed.

**Change log, 2026-09-16h (answering the simulation repair verification):** Both corrections
accepted. (1) **Common draws were not common.** `run_npv_simulation` built shared participation
uniforms and passed only the performance normals, so `draw_paths` redrew participation in every
arm; the one-season contrast printed as 0% while all 605 one-season contracts differed (-0.106% on
the cohort). `draw_paths` now takes `u_part`, the runner passes it to all three arms, and the
one-season identity is **asserted path by path** rather than reported to a tolerance: 605 of 605
identical, contrast 0.00000000%. Returns against absorbing now reads $11.01M/$11.08M with the
noise removed. (2) **Check 25 did not exercise the runner.** It built its own correctly-dated
calibrator, testing calibration rather than the selection where the defect lived; the reviewer
stubbed out the runner's functions and the check still passed. Selection is now a named
`calibration_for` that the runner and the guard both call, and the check drives `per_season` and
`page_dependence` on a two-page sample, requires the early contract's paths identical with the
future scrambled, and **requires the two pages to give different answers** so a revert to
`max(spreads)` fails. Verified both ways by reverting. Also brought `npv_simulation.py`'s comments
into line with the corrected report (absorbing exits, a bending tobit, independent-error framing).
Recorded as prototype limitations: the return rate is applied to every absent state regardless of
age or time out; two contracts need a clipped exit probability, missing target by 0.045 and 0.381
percentage points. Suite: **25 passed, 0 skipped, 0 failed**. Phase 5 remains open -- RFA
walk-away and control years, goalies, the plan's joint path design, development dollar scoring and
contract-by-contract reconciliation. No production code changed, no locked decision reopened, no
reserved cohort unsealed.

**Change log, 2026-09-16g (answering the Phase 5 simulation review):** All three findings
accepted. (1) **Look-ahead:** the runner fitted one calibrator on the latest page in the whole
contract input (2025, replaying outcomes through 2024) and used its shape and persistence for all
1,217 earlier contracts. Each contract now uses its own page's shape, persistence and return rate;
**check 25** corrupts every season at or after the decision date and requires the shape, scale,
persistence and return rate identical to the last digit. The existing leakage battery tests the
forecast and the band and could not have caught a defect in the runner consuming them. (2)
**Copula:** fitted Spearman rank correlations were used directly as Gaussian correlations; a
Gaussian copula with latent r delivers (6/pi)*arcsin(r/2), so 0.427 asked delivered 0.410. Inverted
to r = 2*sin(pi*rho/6); the dependence test is now **analytic**, which catches the error at any
sample size, with the simulated check retained at a tolerance derived from a rank correlation's
sampling error. (3) **Returns:** the absorbing exit was justified by "no term has rising
marginals", a non-sequitur; returns are now a two-state chain with a rate estimated before each
decision date (~0.10), absorbing retained as the declared sensitivity, and its cost measured
($11.02M against $11.09M of eight-year within-contract sd). Reporting corrected: 228 of 1,217
contracts change sign (the "none" was read off tier means); the dependence contrast keeps
participation correlated in both arms and isolates the conditional performance error; a point
valuation does not assume independent errors; the league minimum is the convexity, not a bending
tobit prediction; the one-year contrast runs on common draws; the identity is checked against
`ProductionCurrency.value` rather than this file's helper on both sides ($1.49e-08); and every
figure comes from one run. **"Phase 5 built" is withdrawn** -- this is a prototype aggregate
simulator, and RFA walk-away/control years, goalies and dollar reconciliation remain. Eight claims
are withdrawn in the report's section 8. Suite: **25 passed, 0 skipped, 0 failed**. No production
code changed, no locked decision reopened, no reserved cohort unsealed.

**Change log, 2026-09-16f (Phase 5: the joint simulation):** Built `npv_simulation.py` and
`run_npv_simulation.py`. Career paths draw participation as an absorbing exit whose conditional
survival is the ratio of the model's consecutive marginals, so the marginals are reproduced
exactly while an exit sticks; and the forecast's miss through a Gaussian copula, which leaves each
season's fitted shape untouched and imposes only the cross-season dependence. **Persistence is
fitted for the first time** -- 0.253 permanent plus 0.263 fading at 0.66 a season, on the replay's
calibration pages. **The plan's replacement for the retired k=0 identity holds exactly**: with no
spread and certain participation, 300 real contracts return the point valuation to $0.000000.
Averaging path values rather than valuing the average path is worth +$0.18M on the average
contract, concentrated where the league minimum binds and vanishing for stars, with no sign change
anywhere; average production per season is identical either way, so the whole difference is
curvature and the floor. An eight-year deal carries an $11.3M standard deviation around a $5.3M
mean and a 38% chance of losing money; persistence widens a seven-year deal's spread 44% against
independent seasons, measured within the contract. **Standing flag resolved:** separate rate and
games bands are not needed, because the fitted spread is on the season total given he played and
already contains both. Added check 24 (copula marginals, imposed dependence, absorbing exit,
zero-spread identity) with a Monte Carlo tolerance that scales with the draw count rather than a
constant that passed at one sample size and failed at another. Suite: **24 passed, 0 skipped, 0
failed**. Absent and stated: the RFA walk-away on the path, returns after a missed season, goalies.
No production code changed, no locked decision reopened, no reserved cohort unsealed.

**Change log, 2026-09-16e (review stage closed; component variant repaired):** The reviewer closed
the coverage-and-valuation review at `e14e873` and listed the remaining build work. First item
done. `A2PerComponentWindow._training_pairs`, which overrides the base builder to construct
component anchors, had been written by copying it and dropping the three lines that record which
horizons the fit managed; the class read `fitted_horizons_` immediately afterwards and raised, so
a registered candidate could not be fitted at all. Those lines are now a single
`BaseModel._record_fitted_horizons` called by both builders -- a third copy would have repeated
the failure this codebase warns about in two other files -- and `BaseModel.fit` initialises
`fitted_horizons_ = None`, the unrestricted convention `_guard_horizons` already read through a
getattr default, so an unrecorded range fails where it can be seen. No behaviour change for the
two unrestricted models. Added check 23, which fits every model class in `ability_forecast.py`
carrying its own name and holds the answer to the harness's grid contract: **all 34 run**. Suite
is **23 passed, 0 skipped, 0 failed**. Preserved from the closure: the ranking of GROUP AVERAGES
is stable across forecasts; individual contract rankings are not necessarily identical and were
not tested. Next: joint simulation, valuation integration and dollar reconciliation, then the
back-test with grouping rule and protocol declared in advance and the reserved evaluation sealed
until they are fixed. No production code changed, no locked decision reopened, no reserved cohort
unsealed.

---

---

**Change log, 2026-09-24b (overview, discounting added):** Took Thomas's edited
overview .docx as the source and added the missing discounting step (3% per year,
tied to assumed cap growth, as in `contract_npv.py`) to the player path, the page-1
example, and the pick and prospect paths. PDF regenerated from the .docx; HTML source
archived. CLAUDE.md gains a rule against dropping pipeline steps from simplified
walkthroughs. No model, code, or decision change.

**Change log, 2026-09-24b (overview, Word version):** Added
`40_DOCS/Project_Overview_Plain_Language.docx`, an editable two-page Word copy of
the plain-language overview (native tables for text and flow chart, chart as an
image). Schema-validated and render-checked. Session log and PROJECT_STATE
document list updated. No model, code, or decision change.

**Change log, 2026-09-24b (plain-language overview):** Added
`40_DOCS/Project_Overview_Plain_Language.pdf` and its HTML source: a two-page,
non-specialist overview with the research question, asset classes, back-test
aims, a three-path valuation flow chart with build status, and the draft curve.
Mechanisms written from script docstrings; figures from the locked record. PROJECT_STATE
document list and new session log updated. No model, code, or decision change.

**Change log, 2026-09-23 (goalie participation comparison closure):** Verified
`b02a851`; close attribution finding. Full 41-check suite passes; five season
forecasts match prior audit; period-only dollars reproduce. Independent no-input
dollar extension: production bias -.006M, RMSE 6.931M, squared-error win 32%;
rate bias -.632M, RMSE 7.035M, win 10%. Recommend no inputs as a simpler
provisional baseline, not a dollar-accuracy winner; no adoption or default change.
Period-step and missing-specification scope qualifications recorded. Review/audit
in 50_REBUILD, state and new session updated. No candidate merge or production edit.

**Change log, 2026-09-22j (goalie participation snapshot review):** Reviewed
`c4ddcf0`. All 41 checks pass; ignored-option mutant rejected. Season scores,
calibration and fixed-line dollar comparisons reproduce. Added two intermediate
arms: time-indicator-only Brier .192665 beats proposed .194038 in 91.2% of career
resamples; under-contract-only .195583 adds little over no inputs .195769.
One P2: gain cannot be credited to contract information without separating the
new time effect. Adoption remains open for that comparison, prior closures stand.
Review/audit in 50_REBUILD; state and session updated. No candidate merge,
implementation change or adoption. Vendor completeness remains an assumption.

**Change log, 2026-09-22i (goalie control-year repair closure):** Verified
`6c9ab2c`; close both evaluation findings. Full 40-check suite passes; common
currency scores, contract calibration and top-fifth participation gap reproduce.
Mutants restoring own targets, inconsistent contract features and either
unrandomized PIT are rejected. Proceed to participation investigation with
production provisional/rate sensitivity. Qualify passing pooled summaries as
no detected departure, not proof of calibration or identification of the dollar
error's cause. Added review/audit under 50_REBUILD, updated state/session. No
implementation changes, candidate merge or adoption. Phase 5 remains open.

**Change log, 2026-09-22h (goalie control-year review):** Reviewed `088546f` in
isolation. All 39 checks pass; two restored defects rejected. Control/term run
reproduced. Two P2 findings: forecast-specific realised-dollar targets and nominal
coverage diagnosis ignoring point masses. Independent common-currency audit:
production wins 53.7-55.6% of resamples; model's own 80% interval coverage is
89.3-89.6%. Central production interval still warrants investigation. Review and
audit in 50_REBUILD; four state files/session updated. No candidate merge,
implementation change or adoption. Prior closures stand; this review stays open.

**Change log, 2026-09-22g (goalie rate repair closure):** Verified `f90e6fe`.
37/37, exact consumer equality, both negative tests caught, prior forecast values
preserved and corrected price results reproduced. Closed fallback finding; goalie
control years next under benchmark/sensitivity defaults. Clarified weighted-rate
covariance statement for joint-path work. Added closure/audit and state/session.
No model edits, candidate merge, adoption or canonical production writes.

**Change log, 2026-09-22f (goalie rate review):** Reviewed `0bec937`.
36/36 and primary results reproduce. Found consumer/scored share-fallback mismatch;
independent correction changes 8/165 contracts and barely changes price error.
Require common fallback and parity guard; retain production point benchmark/rate
sensitivity, squared error primary for means with dollar validation still required.
Added review/audit and state/session. Prior closures stand. No candidate merge,
model edit, source/output write or adoption.

**Change log, 2026-09-22e (goalie participation repairs closed):** Verified
`8d1efc6`: 35/35, corrected goalie and price results, three mutations, actual dates
and full-rank optimizer inputs. Independent skater ablation agrees after repair;
old singular results remain unreliable. Close prior findings, proceed to goalie
rate experiment; keep current skater leader pending matched configuration/dollar
comparison. Added closure/audit and state/session records. No model changes,
merge, adoption or canonical production writes.

**Change log, 2026-09-22c (goalie participation review):** Reviewed `6e9286e`.
34/34 passes; directional improvement survives, exact h2 results differ. Found
signing-date status error in price integration (92/205 change under date-only
correction), incomplete check-34 guard and unsupported bias attribution. Added
review and audit; updated state/session. Prior closures stand; new review open.
No candidate merge, adoption, model changes or canonical production writes.

**Change log, 2026-09-22b (goalie price repairs closed):** Verified `af61f6c`.
Reproduced 33/33, corrected level-only comparison, 263/205/174 counts and whole-path
price responses. All 68 executed fits converge; independent equation checks and
three deliberate defects pass/catch as intended. Closed prior findings; participation
next, pricing provisional and D7 unsettled. Added repair audit and closure report;
updated state/session. No model edits, candidate merge, adoption or production writes.

**Change log, 2026-09-22 (goalie price-line review):** Reviewed `16d1d5f`.
Reproduced 33/33, slope table and held-out errors. Independent level-only challenger
MAE .007456 versus both terms .007489 on 174 identical contracts, difference
inconclusive. Published dollar-per-win figures are partial UFA slopes holding first
year fixed; complete forecast changes give different levels/ratios. Added audit,
review, and state/session updates. Correct two conclusions before settling D7;
participation may proceed with price specification provisional. No model changes,
candidate merge, adoption, production writes, or confirmatory market scoring.

**Change log, 2026-09-17d (goalie review closure):** Verified `e42f57c`.
Reproduced 32/32, corrected table and bootstrap. Production parity within 1.78e-15,
future intervention zero on 629 subjects, four negative tests caught. Closed three
preceding findings; proceed to price-line prototype with production provisionally.
Bias +.10062 is an observed diagnostic: cluster interval spans zero, and the scored
forecast includes imperfect participation. No automatic dollar correction supported.
Added closure report/audit and updated state/session. No model edits, merge, adoption,
production writes, or confirmatory forecast-page inspection.

**Change log, 2026-09-17c (goalie branch review):** Reviewed `08731eb` and RFA
corrections `b36a738`. Verified RFA corrections and reproduced full 30-check suite
and goalie table. Actual production projector comparison changes the headline:
MAE 1.48784 versus fitted candidate 1.49123; paired difference inconclusive.
Documented wrong production baseline, missing-page bootstrap join, and common-drift
candidate presented as aging. Added independent audit/report, updated state/session.
Correct those before selecting a goalie forecast for pricing. No production/model
changes, candidate merge, adoption, or reserved forecast-page access.

**Change log, 2026-09-17b (RFA repair verification):** Reviewed `fc4190d`.
Reproduced 28/28, 398 contracts, and the $67,745 policy information difference.
Four regression mutations fail as expected. Added a feasible-policy counterexample
to distinguish expected future profits from the full continuation option. Re-ran
eligibility sensitivity with contract-specific common draws: $25,867; unchanged
windows exact. Targeted repairs verified; next prototype work can proceed with
explicit policy and eligibility limits. Added audit/report and updated state/session.
No candidate merge, production writes, adoption, or full Phase 5 closure.

**Change log, 2026-09-17a (RFA control-year review):** Reviewed `61c62bc`.
Reproduced 28/28 checks and 252-contract control run. Identified future no-QO population
selection, hidden missed-season shocks in the informed information set, undated future
QO bands, and myopic/unequal-valuation-functional interpretation of the policy premium.
Added independent audit and report, updated state/queue/flags/session. RFA/control-year
item remains open; preceding closures stand. No implementation fixes, candidate merge,
production writes or adoption. Existing vendor data remain read-only.


**Change log, 2026-09-16g (reconciliation review closure):** Verified `76730b6`.
Closed both remaining findings: same-call summary/detail arithmetic with working
stale-spine and nonnegative-hazard guards, and accurate separate asset/date screening.
Actual runner and independent mutations pass expectations; all 1,141 effects agree
exactly. Added closure report, extended audit and updated state/queue/flags/session.
Proceed with remaining valuation development; no adoption, same-date validation claim,
production edits or candidate merge. Existing limitations remain documented.


**Change log, 2026-09-16f (reconciliation repair verification):** Reviewed `1a6ba0d`.
Verified corrected hazard arithmetic and three integration guards. Retained two focused
corrections: same-run production summary/detail consistency and accurate labelling of
the 912-row screen, which ignores dates. Mutation of saved NPV accepted with 1,043
negative effects; 217 screened rows fail the date flag. Added repair-verification report,
extended independent audit, updated state/queue/flags/session. No production/model
edits, candidate merge or new scope waiver. Prior simulator repairs remain closed.

**Change log, 2026-09-16e (valuation integration review):** Reviewed `bc724e5`.
Production chain and raw integration reproduce; reconciliation remains open. Identified
confounded survival/discount contrast, ten incorrectly labelled production contract
valuations plus date/terminal/cost differences, and missing consumer invariants.
Added independent production/definition/mutation audit and review; updated state,
queue, flags and session. Corrected no-hazard effects are +$1.69M and +$2.29M at
six/eight years. No change to prior simulation closure, production code or source data.


**Change log, 2026-09-16d (simulation review closure):** Verified `db0c6b2`.
Reran full simulator and 25/25 checks. Independently confirmed all 605 one-year
contracts agree exactly and both deliberate regressions fail check 25. Closed both
preceding findings; proceed with integration, retaining remaining Phase 5 gates.
Recorded minor reproduced-number differences and finite-path simulation limits.
Added closure audit/report and updated state, queue, flags and session. No candidate
implementation edits or merge, and no production/source changes.

**Change log, 2026-09-16c (simulation repair verification):** Verified `8239d29`.
Full suite 25/25 and full simulation reproduced. Prior date-selection and correlation
implementation defects repaired; returns implemented with two small disclosed clips.
Found unshared participation draws behind the claimed common-draw comparisons and
an ineffective runner-level regression guard: c25 passes with consumers disabled.
Added repair-verification report and reproducible independent audit; updated state,
queue, flags and session. Continue integration, but close these two narrow items before
signing off this repair pass. No implementation merge, model patch or scope waiver.

**Change log, 2026-09-16b (Phase 5 simulation review):** Reviewed `95750f5`.
Reproduced 24/24 checks and simulation output approximately; independently verified
deterministic pricing on 300 contracts. Found future calibration in all historical
simulations and incorrect rank-to-Gaussian dependence mapping, exposed by a larger-sample
self-test. Returns are excluded and their absence is not established by declining
marginal probabilities. Recorded corrections and remaining plan scope in simulation
review; added reproducible audit and updated state/queue/flags/session. No implementation
fix, merge or scope waiver. Unrelated untracked files preserved.
**Change log, 2026-09-16 (valuation review closure):** Verified `e14e873` by rerunning
the revised comparison. Independently confirmed identical contract IDs, costs and fixed
groups; all group means match the prior audit and signs/order agree. Retention, held-currency
participation and framing results reproduce. Closed preceding comparison findings and
recorded readiness to proceed with remaining development. Known component failure and
model limitations remain open. Added closure report/session and updated state/queue/flags.
No implementation merge, production changes or reserved valuation evaluation.

**Change log, 2026-09-16d (answering the valuation sensitivity review):** All three findings
accepted; every corrected figure reproduces the reviewer's. (1) The tiers were cut from each
column's own forecast, so the top groups held 51, 68, 18, 19 and 18 contracts and the spread was
read as a sign reversal. `run_valuation_sensitivity.py` now declares one grouping -- cut on the
adopted candidate's forecast, joined by contract id -- and on it **every group keeps its sign in
all five columns and the ordering is identical in all five**. The own-tier table is retained,
second, labelled as descriptive, with per-column n. **The "top tier flips sign" headline and "a
second independent reversal" are withdrawn.** (2) The participation comparison also swapped the
imputed survivorship aging for the uncorrected curve; it is replaced by a variant that pins the
probability of playing to one and holds everything else, run with the currency refitted (-1.910)
and held (-1.592) against a baseline of -1.736. Signs and ordering survive, but "removing
participation barely matters" and "calibration errors are not what threatens the conclusion" are
withdrawn. (3) The sample loss was attributed to forecast horizon; the accounting is 1,896
eligible, 438 lost at attachment, 241 lost because the signing quarter had too few earlier
signings to fit a price line, 1,217 priced -- and 34 of 35 excluded six-year deals are lost at the
price fit. **"Extending the forecast's reach is the cheapest gain" is withdrawn.** Also corrected:
the production column is production's forecast priced through this tree's currency, not the
production contract-NPV output, and it inherits production's full-panel aging fit; the term-framing
ratio claim is withdrawn and the contrast restated on the fixed group ($8.76M-$9.70M); and the
instruction to cite three categories and drop the elite one is **withdrawn** as the selection
problem this project exists to avoid. Seven withdrawn claims are listed in the report's section 6.
No production code changed, no locked decision reopened, no reserved cohort unsealed.
**Change log, 2026-09-15z (valuation sensitivity review):** Reproduced `5e019ad`'s
valuation table and 22/22 checks, plus the component fit failure. Added independent
fixed-group, same-aging participation, held-currency and contract-ID attrition checks.
The elite sign reversal disappears on the candidate's fixed 18 contracts. Missing long
deals predominantly fail the price-fit sample threshold, not forecast reach. Added audit
script/report and updated state, queue, flags and session. No model fixes, candidate merge,
reserved valuation evaluation or substantive thesis claim adopted.

**Change log, 2026-09-16c (valuation sensitivity, and the live chain compared):** Built
`50_REBUILD/code/run_valuation_sensitivity.py`. Same 1,217 development-cohort contracts priced
under five forecasts -- today's live chain through `production_adapter.ProductionChain`, a
trailing blend, the calibrated total with and without participation, and the adopted candidate --
each with its own signing-dated rolling price line, plus both term framings. **Three of five
surplus categories keep their sign under every forecast including the live chain**
(below-replacement negative, 0-to-0.5 positive, 1-to-2 positive and largest), with contract-level
correlation 0.974-0.988 against the live chain and 88-97% sign agreement. **The 2+ tier flips
sign** (-1.80 to +1.05 $M) on 18 contracts -- a second independent reversal of the headline after
the currency-shape one. **Removing participation changes almost nothing**, so the calibration work
does not move the valuation ordering. **The term framing swings top-tier surplus $9-14M a
contract** against a $2.9M spread across forecasts. Term coverage is 64% of eligible contracts and
selective against long deals. Found in passing: `A2AgingParticipationImputed` raises
AttributeError on `fitted_horizons_` in its own fit, so a registered candidate cannot be run
through the contract path. Environment: the contract CSV was written to .xlsx (40 of 40 columns
identical on nulls and values) so `age_join.py` can build `WAR_with_age.csv` for the production
adapter; the suite now runs **22 passed, 0 skipped, 0 failed**. Report:
`40_DOCS/model_evidence/Valuation_Sensitivity.md`. Nothing adopted, no production code changed, no locked
decision reopened, no reserved cohort unsealed.

**Change log, 2026-09-16b (answering the coverage fact check, and closing the loop):** All three
findings accepted. (1) The three levers were called oracle ceilings and are not -- they are
arbitrary adjustments, and doubling the spread alone takes star coverage five seasons out from
60.8% to 88.3%, past every figure reported as a bound. The framing is corrected in code and
report, and the deduction that rested on it ("therefore three distinct defects", "the centre
closes at most a quarter") is withdrawn. (2) The point-bias table compared four quantities in four
units and was not a decomposition; it is replaced by an exact common-unit accounting that closes,
which reproduces the reviewer's figures to three decimals and **reverses the young-player
conclusion**: their bias three seasons out is mostly **games played** (-0.207) rather than
participation (-0.061) or rate (-0.072). The stars' rate finding survives (-0.680 of -0.866 five
out). New: games played is a substantial error source nothing had remarked on. (3) The diagnostic
used the last page's residual shape for every page, under a comment asserting the pages differed
by less than a hundredth -- a figure never measured, and wrong by 0.030. Each page now uses its
own shape; the star five-seasons-out baseline corrects from 60.2% to 60.8%. Also corrected: the
participation error is not uniformly one-directional, participation does not help every
under-covered group (this branch's own output printed two counterexamples), and a flat Brier score
does not show subgroup errors cancelling. **Nine withdrawn claims are listed in the report's
section 5 rather than edited away.** The diagnostic loop is closed at Thomas's direction and the
reviewer's recommendation; the measured limitation is recorded for the write-up and the next work
is whether the thesis's own trade-mispricing conclusions move under reasonable forecast
alternatives. No production code changed, no locked decision reopened, no reserved page unsealed.
**Change log, 2026-09-15y (coverage diagnostic fact check):** Reproduced `c4c41f4`.
Recorded valid subgroup participation errors and rejected unsupported oracle-ceiling and
causal-attribution claims. Added independent counterexamples and exact, order-dependent WAR
accounting; documented the final-year shape substitution in this new diagnostic. Prior fixes
remain closed. Added review/audit script and updated state, queue, flags and session. Suggested
documenting measured subgroup limitations and proceeding to remaining build/valuation checks;
no new model priority or causal explanation adopted, no model merged or holdout used.

**Change log, 2026-09-16a (decomposing the subgroup coverage gap):** Built
`50_REBUILD/code/run_coverage_decomposition.py` to answer the question both independent reviews
left open -- how much of the star and young-player under-coverage is a low forecast centre, a
narrow band, or a wrong probability of playing. Three oracle levers, one at a time and together,
plus two measurements with no hindsight in them. **No single lever closes the star gap** (36% at
best five seasons out; all three together overshoot), and **for 22-and-unders the centre lever is
negative at five of six horizons** while the spread closes 47-110%. Participation is compressed
toward the middle, one-directionally across both the level and the age tables, and the aggregate
Brier score cannot see it because the errors cancel. The point bias splits the same way: stars are
a rate defect (-0.921 five out), 22-and-unders at three seasons out are a participation defect
(-0.114 against a rate of -0.072). **Queue reordered: participation promoted to first**, the star
residual kept with its scope narrowed to the rate and to at most a quarter of the star coverage
gap, the band's tier/age term un-deferred, and the young-player item's stated fix marked as
addressing the wrong component. Report: `40_DOCS/model_evidence/Coverage_Decomposition.md`. Everything
here is an oracle ceiling on one development sample; nothing is fitted for use, nothing adopted,
no production code changed, no locked decision reopened, no reserved page unsealed.
**Change log, 2026-09-15x (uncertainty repair verification):** Tested `9c27042` in
isolation. All 22 checks pass without skips. Independently reproduced frozen sensitivity,
per-year residual diagnostics and revised coverage. Distribution mean matches the point
expectation across all 40,510 rows; disabling centring trips the new guard. Closed the three
prior uncertainty implementation findings. Star/young undercoverage remains unresolved model
work. Added verification report and updated state, queue, flags and session. No candidate merge,
production changes, reserved evaluation or locked-decision changes.

**Change log, 2026-09-15z (answering the uncertainty implementation review):** All three
findings accepted and fixed, plus one stale figure of this branch's own. (1)
`run_leakage_tests._predict_at()` refitted the model on perturbed data while the test said the fit
was held fixed; it now takes an already-fitted model and forces the unperturbed subject list, and
reports subject-horizons lost. **This reverses the reported result** -- pass-through falls with
distance (0.23 to 0.15), so the "backwards sensitivity" flag raised earlier the same day is
withdrawn. The refit response is retained under its own name. (2) Reports 5 and 6 of
`run_uncertainty.py` used the last page's calibrator for every page; every page's calibrator is
now kept and each miss scaled by its own, moving the star five-seasons-out figures from
+0.44/+3.41 to +0.51/+3.64 and adding the sharper statistic that 18.5% of played star seasons
exceed their own page's 95th percentile. Report 6 is re-described as a page-by-page descriptive
ratio (0.942 to 1.114), **not** an estimate of in-sample optimism, and no inflation is applied.
(3) `SpreadModel._fit_shape()` left the scaled misses uncentred, so the distribution's mean sat up
to 0.23 wins above the point forecast; the shape is now centred on the mean of the interpolated
quantile function and the amount removed (+0.0968) is reported as a measured forecast bias rather
than absorbed. **Centring rather than moving the point forecast is a deliberate choice**: treating
the residual mean as a bias correction changes the forecast and every score in the variant
register, and belongs in the forecast's own phase. New check 22 integrates the returned quantile
function and requires its mean to equal the harness's expectation; it is written to fail both ways.
(4) The placebo figure in the report was stale from the no-ages run and is corrected to 44-68%.
Claims that horizon pooling "holds" and that most of the under-coverage is the forecast are
softened to what the evidence supports. Suite: **20 passed, 2 skipped, 0 failed** here; the two
skips need the PuckPedia .xlsx. Note: two entries this day carry the letter w, the review's and
this branch's, distinguishable by their parentheticals. No production code changed, no locked
decision reopened, no reserved page unsealed.
**Change log, 2026-09-15w (uncertainty implementation review):** Reviewed `73b77ee` from
Claude's new branch. Reproduced export guard, aggregate and subgroup interval coverage, and
21/21 repair checks with the production workbook. Future-data tests return zero differences;
placebo worsens MAE. Independent frozen-model sensitivity reverses the reported increasing
pass-through: response to +0.5 rate is +0.116 at h0 and +0.073 at h5. The original test refits.
Found final-page calibrator used for all years in residual/optimism diagnostics; corrected
star h5 median/95th are +0.51/+3.64. Distribution mean exceeds reported expected WAR by 0.0374
on average (maximum 0.2265); explicit reconciliation is required before simulation. Added
review report and reproduction script, updated state/queue/flags/session. No model fix or merge,
production output changes, reserved evaluations or locked decision changes.

**Change log, 2026-09-15y (the uncertainty work, rerun on the full table):** Thomas supplied
both PuckPedia exports; the contract CSV reproduces the locked coefficients (alpha 0.01324290
against 0.01324782 locked, both beta terms in range) and age coverage comes back at 98.3% of
season rows, 98.4% on 2015+, matching the figure on record. Review suite: **19 passed, 2 skipped,
0 failed**; the two skips need the PuckPedia .xlsx rather than the CSV, because the production
loader uses `read_excel`. All four leakage tests still pass at exactly zero change with real
ages. **Aggregate interval calibration is good** — the 80% band holds 0.816-0.836 at every
horizon, the 90% band 0.909-0.921, both slightly wide. Pooling the shape of a miss across
horizons survives; **pooling it across tiers and ages fails**, at 0.596 for the 3+ tier five
seasons out and 0.663 for the 22-and-unders, against 0.977 for the 34-and-overs. Added report 5
to `run_uncertainty.py`, which separates a biased centre from a too-narrow band: **most of the
star under-coverage is the known star residual, not the interval**, so the band was deliberately
NOT widened. In-sample optimism measures 4.5% and is deliberately not applied, because the band
is already slightly wide in aggregate and correcting it would move coverage further from the
stated level. Input sensitivity: pass-through 0.45 at the valuation season rising to 0.65 five
seasons out, a rise that is recorded as an open question about the forecast. The star residual is
promoted in the queue: it now blocks the interval work as well as the forecast. No production
code changed, no locked decision reopened, no reserved page unsealed.

**Change log, 2026-09-15x (the 2026-27 ceiling, and what the birthdate file turned out to be):**
`rebuild_config.CAP_CEILING` gains 2026 = $104.0M, confirmed by Thomas, with the 2025-01-31
announcement date enforced; check 21 in `repair_checks.py` holds both halves of that (a
valuation the day before must still extrapolate, one after must use the published figure, and
2027-28 must still be grown from 2026-27). 2027-28 deliberately left out: the $113M in
circulation is an estimate. **Recorded discrepancy:** production carries 2027 = $113.5M in
`skater_forward_projection.py` and `goalie_value_engine.py` as a published MOU figure. It is
inert under D11 until a 2027-28 page exists; flagged, not changed. Separately, Thomas supplied
`ep_birthdates.csv`, which turns out to be the fallback half of the birthdate join rather than
the whole of it — 1,285 keys, median birth year 1984, 4.6% coverage of the 2015-and-later pages
every development result is scored on. `player_season_table.birthdate_source()` now names which
half a machine has, and both new runners print it and the scored-page coverage before anything
else, because ages that are present but concentrated on the wrong seasons read as a healthy
join. The PuckPedia contract export is still what the age coverage is waiting on. No production
code changed, no locked decision reopened, no reserved page unsealed.

**Change log, 2026-09-15w (predictive uncertainty and the leakage battery):** Built
`50_REBUILD/code/predictive_interval.py` -- a zero-inflated predictive distribution over a
season's win total, with the scale fitted per horizon on a rolling replay of the model's own
earlier pages and the shape taken empirically from the scaled misses. Added
`run_uncertainty.py` (coverage and width by horizon and by subgroup within horizon, the
in-sample optimism measurement, the zero-spread identity) and `run_leakage_tests.py` (the
model's own outcome-window rule, deleting the future, corrupting the future, a placebo on the
scoring join, and an input-sensitivity measurement). Added interval width to the harness's
scoring. Added checks 18-20 to `repair_checks.py`, including one that the fitted spread is
identical with and without the future present. Fixed the check suite crashing rather than
skipping on a checkout without the confidential contract export, which its own docstring said
it would skip. All four leakage tests pass at exactly zero change on all seven development
pages; the interval arithmetic matches a simulated answer known by construction; the band
collapses onto the point forecast when the spread is set to nothing. **This machine has no
birthdate file, so every hockey figure the run produced is about a model with no ages and a
constant participation probability and is not evidence; the run logs say so.** Report:
`40_DOCS/model_evidence/Predictive_Uncertainty_and_Leakage.md`. No production code changed, no locked
decision reopened, no reserved page unsealed.
**Change log, 2026-09-15v (fourth repair verification):** Reviewed `4b9723a` in isolation.
All 17 repair checks pass. The independent full named-player audit now finds identical price
coefficients in all 18 comparable quarters and zero repricing differences for 12 named cases.
All-rejected input returns zero rows and one rejection record; empty input also passes. Closed
the prior two findings. Added fourth verification report and updated state, queue, flags and
session. Remaining plan work and rejection-report limitations are explicitly retained.
No candidate implementation merged, no production code changed, no reserved evaluation unsealed.

**Change log, 2026-09-15u (third repair verification):** Reviewed `54b6253` at Thomas's
request. All 15 repair checks pass; prior endpoint and h8 attachment defects close. Executed
the named-player runner and captured pricing calls: 18 comparable quarters use different
coefficients across forecasts despite the common-currency claim. Repricing 12 named live
forecasts on the rebuilt equation moves values by $8.26M mean absolute/$19.19M maximum.
All-rejected attachment also raises KeyError before reporting reasons. Added third verification
report and reproducible currency audit; updated state, queue, flags and session. No candidate
implementation merged, no production edits, no reserved evaluation or locked decision changed.

**Change log, 2026-09-15t (second repair verification):** Reviewed `0e70d4b` in isolation.
All 14 checks pass. Independently verified adapter method parity on 5,196 rows, historical
cap-target invariance and actual early-signing discounted costs. Reran development pages
2015-2021 and reproduced the revised MAE table. Found remaining endpoint-dependent extrapolation
(maximum 0.5049 WAR), an upstream h8 attachment ceiling, and the still-obsolete named-player
dollar method. Added `40_DOCS/model_evidence/reviews/Latest_Repair_Verification_Codex.md` and
`50_REBUILD/code/reviews/review_latest_pass.py`; updated state, queue, flags and session. No model
implementation merged, no production edits, no reserved pages evaluated, no decision reopened.

**Change log, 2026-09-15s (repair verification):** At Thomas's request, fetched Claude's repair
report on `claude/loving-maxwell-rd3w5v`, commit `d651998`, and tested it in an isolated checkout.
All twelve repair checks executed successfully across two invocations after supplying the
production environment. Independent probes still reject production-adapter parity: 142 defined
2021 anchors differ (maximum 1.022 WAR); 120 subjects have no production anchor; 266 subjects
with production-negative anchors receive nonzero h1 WAR instead of replacement reversion.
Also verified query-dependent extrapolation (up to 0.5156 WAR for the same horizon), omitted
early-signing discount delay, and exposure of market targets to future start caps. Added
`40_DOCS/model_evidence/reviews/Repair_Verification_Codex.md` and `review_repair_followup.py`; updated state,
queue and flags. No candidate code merged, no production code changed, no new headline estimate.

**Change log, 2026-09-15r (Claude review response):** Read Thomas's supplied response and checked
the disputed comparator labeling and signing-date coverage. All 3,550 contracts passing the
standard-level, RFA/UFA, skater, 2015-2025-start filters have parseable signing dates before
date-validity filtering; no missing-date fallback is needed for this sample. Added the scoped
result to the rebuild review. The six-season forecast specification explains the implemented
range but does not validate callers' longer contracts. Weber's old and new illustrations both
use eight years; the term truncation is symmetric. No model implementation or decision changed.

**Change log, 2026-09-15q (documentation location correction):** At Thomas's request, moved both
rebuild plans, the ground-up review, the independent candidate review, and four supporting
diagnostics from `40_DOCS/` into `40_DOCS/model_evidence/`. Updated references throughout tracked text,
the manifest paths, the rebuild README, and AGENTS.md's standing filing rule. Historical session
references now point to the current locations. Project state and session logs retain their
canonical `00_STATE/` location. No model behavior changed.

**Change log, 2026-09-15p (independent Codex review):** Reviewed the experimental rebuild against
the Fable plan at `beb69a1`. The original six-part stress runner reproduces, but several reported
conclusions exceed its coverage. Added `40_DOCS/model_evidence/reviews/Player_Rebuild_Candidate_Review_Codex.md` and
`50_REBUILD/code/reviews/review_candidate_checks.py`. Executed probes confirm the shortened-season
rate-times-share identity is high by factors 82/70 and 82/56; horizons 6-8 use 0.6 participation
for all 866 subjects on the 2021 page; 723 horizon-zero rate-fit outcomes fall below the model's
participation bar; the harness accepts one prediction for 866 requested subjects; 120 third-year
return candidates are excluded. A raw eligible-contract audit finds 1,424 rows with future-signed
deals in their start-year training pools (before forecast attachment). Static review also finds
the production comparator omits aging/survival and dollar totals use future actual caps without
discounting. Updated PROJECT_STATE, WORK_QUEUE and STANDING_FLAGS to qualify earlier validation
claims and prioritize repairs. Session `2026-09-15.md` records execution limits. No candidate or
production implementation changed, no locked decision reopened, no confirmatory forecast page
scored. Review artifacts and state are committed together under the session-close protocol.

**Change log, 2026-09-15o (session close):** Named-player comparison of the live chain against the rebuilt one, 31 players at 2015-2021 valuation dates (confirmatory seasons untouched). **Specification error caught by the demonstration and corrected:** the first run put each contract's actual term into the price line and called it a production value, pricing Brent Seabrook's 0.20 forecast wins at $47.2M; term-in means the replacement counterfactual is a player signed for the remaining term, not a premium added per season, and a like-for-like comparison against a chain with no term term must hold term neutral on both sides. **Result:** the rebuilt chain values production lower across the board and most on long deals for good players -- Mark Stone $80.2M to $37.0M, and Loui Eriksson's six years at $6M fall from $49.2M (today's chain scores one of the decade's worst contracts as a bargain, carrying him at the 4.29 wins he had just posted) to $22.9M. **Reversal:** against actual cap cost the log currency makes every high-production contract negative -- McDavid −$51.5M, Kucherov −$36.7M, Marchand −$18.5M, MacKinnon −$20.3M -- which is the curvature test's 2+ tier sign flip with names on it. **The 15l adoption of the log currency is reversed for valuation**: straight line primary (McDavid roughly break-even), log line retained for price prediction where it won, and **this is recorded as domain evidence overriding a marginal statistical preference rather than as a statistical result**, since rejecting a specification for disagreeing with prior belief is the reasoning the confirmatory seal exists to prevent. Neither currency is validated at the elite end. **Session close: all four state files updated** -- PROJECT_STATE gains the `50_REBUILD/` section, WORK_QUEUE the rebuild's six next steps in priority order, STANDING_FLAGS six new identification entries, MANIFEST 29 rows. Production untouched throughout; no locked decision opened.

**Change log, 2026-09-15n:** Acted on stress-test failure 1 (the star bias, located in the rate rather than participation). The cause is that a straight pull-back toward the league is the best LINEAR predictor while the true relationship bends, since a high trailing number from a genuinely good player regresses less than the same number from a lucky one. Four relief variants tested, all fitted on the rolling window: a slope above one win, slopes above one and two, level interacted with the games behind it, and a hinge plus that interaction. **All four beat the leader at every horizon**, and the two best improve at 6 of 6 horizons with every career-clustered interval excluding zero (two hinges 0.22-0.36%, hinge-and-evidence 0.18-0.25%). **Real and small** -- a third of a percent on a 0.42-win error is about 0.0015 wins -- but the calibration gain is not small: **the top-decile miss falls from 0.279 wins to 0.226.** **Adopted: hinge and evidence.** Two hinges give the best aggregate error and top-decile calibration but leave the 3+ tier worse (-0.435 against -0.418); hinge-and-evidence is the only variant that materially improves the star tier, to **-0.365, a 13% reduction** in how far the model under-rates the players carrying the surplus. Same tension as every round, same answer: on a project about surplus value, a variant better everywhere except the expensive players is not better. **Not closed:** the model still under-rates its best players by about a third of a win over the first three seasons, and that residual is the clearest remaining target in the player chain. No production file or locked decision touched.

**Change log, 2026-09-15m:** Six stress tests on the leading player model (calibration, subgroups, per-page stability, full-chain look-ahead, edge cases, the export break). **Passed:** no subgroup failure anywhere -- the rebuild beats today's chain in every position, age band, experience band, level tier and horizon, from -4.8% (22 and under) to -75.8% (34 and over) -- and wins 7 of 7 seasons; **the full-chain look-ahead audit returns exactly 0.00e+00**, the first time that guard has run with aging, participation and the survivorship correction in the chain; the 2023-24 export break distorts nothing (0.504 against 0.499 either side); edge cases behave, with players 36+ the best-forecast group in the model. **Failure 1, diagnosed:** the model under-predicts at every decile, worst at the top (-0.279 wins), and the decomposition locates it in the rate rather than participation (p_play 0.984 against 0.988 actual; rate 2.360 against 2.698, 12.5% low) -- the reliability shrinkage pulls the genuinely elite too far toward the norm, which is the star bias reported all session now located. Candidate fix recorded as a test, not applied: weaken shrinkage at high exposure and high level. **Failure 2:** young players are the weak spot -- aged 20 and under, error 1.034 and bias -0.346, the worst population by a factor of two, with 22-and-under the only subgroup where the rebuild barely improves on today's chain; both participation and rate are too low, because a young player who reaches the NHL is a selected survivor and the model fitted on everyone does not know it. This is the prospect pillar's population. **Failure 3, a caveat for the confirmatory run:** the advantage shrinks monotonically from -38.1% (2015) to -22.3% (2021), a 16-point decline, **predicting a smaller edge on the sealed 2022-2025 pages, nearer 20% than 40%** -- recorded in advance so a smaller number then is a prediction confirmed rather than a disappointment explained. No production file or locked decision touched.

**Change log, 2026-09-15l:** Curvature retest run on signing-dated forecasts, the item flagged as gating the thesis's central claim; rule fixed before looking (a curved line beating the straight one out of sample means the currency adopts it and the gradient is an artifact to that extent). **The log specification wins**: 0.00814 against 0.00821, -0.81%, winning six seasons of eight, a margin of about $6,000 a contract. **The locked Stage 3 rejection of curvature was right for the wrong reason** -- curvature appears once anchors are dated when the pen moved and did not on start-dated anchors, which is exactly where the audit found the sample worst (58% of 3+ contracts signed before their trailing seasons finished). **The surplus gradient survives in the middle and reverses at the top:** mean surplus straight-line against log, below zero -0.39/-0.48, 0-0.5 +0.35/+0.29, 0.5-1 +0.93/+1.51, 1-2 +3.05/+3.15, **2+ +3.00 against -0.78**; the top-to-bottom spread narrows only from $2.90M to $2.43M, so the broad finding is robust while the elite tier flips from second-best value in the market to slightly overpaid on 37 contracts. **Claim narrowed accordingly. Can be claimed:** clubs get systematically more surplus from good-but-not-elite players (about half a win to two wins a season), holding under both specifications on 524 contracts. **Cannot be claimed:** that elite production is underpaid -- 37 contracts, sign-flipping under a specification the data marginally prefers; asserting it would present a modelling choice as a discovery. **Adopted:** the currency takes the log specification as primary with the straight line as a reported sensitivity, and the back-test must report both currencies for any category whose result depends on which is used. `40_DOCS/model_evidence/Phase4_Curvature.md`. No production file or locked decision touched.

**Change log, 2026-09-15k:** **Decision A locked by Thomas: term-in** (the security of a long deal is part of what the club bought; term-free retained as the required sensitivity). Decision B settled by its own test: one line. `production_currency.py` and `run_surplus.py` built; 2,309 contracts priced, each on a line fitted only to deals signed before its own start season -- **the first dollar values out of the rebuilt chain end to end.** **Surplus rises with forecast production:** -$0.39M (below zero), +$0.35M, +$0.93M, +$3.05M (1-2 wins), +$3.00M (2+), with the positive share running 40% to 65%. Good players are systematically cheaper relative to what the average club pays for a comparable forecast -- the shape the thesis went looking for. **Flag before that is presented as mispricing:** a rising residual against the variable the line is fitted on is also what a straight line through a curved price function produces, and the implied price per forecast win falls fourfold across the range (0.120 of cap share per win at 0-0.5 down to 0.030 at 3+). "Stars are underpaid" and "the price function is concave" are the same arithmetic from different ends. The locked record rejected a curved price line out of sample at Stage 3, **but on start-dated anchors; it must be rerun on signing-dated forecasts before this gradient carries the central claim.** The 3+ cell is six contracts. **The two term currencies disagree about sign, not magnitude:** mean surplus on eight-year deals is +$8.32M term-in against -$42.02M term-free, because term-free prices production at a one-year rate against a real multi-year commitment. Surplus is deviation from the average market, not profit -- the line is fitted to observed contracts so the mean is near zero by construction, and the circularity is bounded here rather than removed. No production file or locked decision touched.

**Change log, 2026-09-15j:** Phase 4 decisions tested on 2,580 skater standard contracts (2015-2025 starts), **each with a forecast frozen at its own signing date** rather than the contract start -- the fix the signing-date audit called for; 596 of 3,550 deals (16.8%) were signed before the prior season was readable. Censored fit at the league minimum. **DECISION B answered, and the locked answer holds:** rolling held-out by season, two lines beat one by 1.00% weighted ($7,203 on the average contract) while winning only four seasons of eight, with the weighted gap smaller than the year-to-year variation within either method. The data does not distinguish them, so **D7's single line survives a test built on signing-dated forecasts and the rebuild has no cause to reopen it**; restricted status stays as a feature (-0.0036 of cap share, -0.0043 more per forecast win) without needing its own line. **DECISION A is not a horse race and needs Thomas:** the two currencies price different things and would need different targets, so both were built and the disagreement quantified. A year of term carries +0.00986 of cap share per season (~$0.87M at the 2024 ceiling), but that is an association, not a price -- long deals go to better players and whatever quality the forecast misses, term carries, so stripping term out strips real quality with it, which is why fitting harder cannot settle it. The gap runs $0 (one-year) to $47.5M (eight-year), and $1.5M to $20.8M per contract across forecast-production tiers; **$15.8 billion in total, concentrated on good players on long deals -- the ones who get traded.** Recommendation recorded: term-in primary with term-free as the sensitivity, because the one-year counterfactual does not exist for the players who carry the money (94% of 3.5-win contracts signed own-club). Still open: the production currency proper, which waits on decision A; goalies; and 970 contracts without a usable forecast (entry-level players, the prospect pillar's population). No production file or locked decision touched.

**Change log, 2026-09-15i:** Survivorship sensitivity run, closing the open item from 15h. **On the curve the replacement-level assumption matters enormously for fringe players and barely for stars:** sweeping the assumed level of a departing player from -0.75 to +0.25 moves a 3-win 34-year-old's yearly change across 0.094 wins and a 0.5-win 38-year-old's across 0.510 -- the asymmetry running the right way, since the assumption is weakest where the money is not. **On the forecast it barely matters and the a-priori anchor is the optimum:** five seasons out, 0.4338 / 0.4221 / **0.4171** / 0.4200 at -0.50 / -0.25 / replacement / +0.25, the sweep spanning 4%. Replacement level was argued for before the run and is the shallow optimum. **Adopted:** returners (a player absent at t+1 who plays again at t+2 or t+3, usually injured rather than finished) now take their OBSERVED rate on return instead of the assumption, leaving it to carry only the 1,404 of 1,695 absences that never reappear; identical accuracy and a slightly better star bias (-0.412 against -0.418), so it costs nothing and assumes less. The correction remains a bound rather than a point estimate and is to be reported as one. No production file or locked decision touched.

**Change log, 2026-09-15h:** Survivorship correction built (Phase 3 step three), two approaches run as competitors. Scale at 33+: 64% of qualifying seasons are followed by another, those continuing averaged +0.862 WAR/82 the season before against +0.092 for those who stopped. **The pre-registered prediction was wrong.** I had written into the code that the correction should steepen decline after 33 and that otherwise the correction, not the expectation, was at fault; both were wrong. **Inverse-probability weighting is the wrong tool**: reweighting corrects selection on OBSERVABLES, but here a player retires because of the season we never see, so the outcome causes the missingness; it also has a perverse edge, since the largest weights go to players least likely to survive and those who did survive are positively selected, so it FLATTENS the curve (1.5-win 38-year-old -0.485 to -0.378). IPW stays registered with a number against it. **Imputation works**: a player who could not hold an NHL job the next season is assumed to have been at replacement (zero on this scale), putting 1,695 missing seasons back into 7,764 observed pairs -- an identifying assumption, deliberately a hard case, so the result is a bound on decline. **The correction turns out to be about level, not age**: it steepens decline for good players (3-win at 34, -0.382 to -0.445) and flattens it for marginal ones (0.5-win at 38, -0.381 to -0.212), because the players who vanish are overwhelmingly marginal (last season averaging +0.060 WAR/82, so imputing to replacement is a -0.060 change against the -0.30 survivors show) -- they were already at the floor with nowhere to fall. The survivorship bias was never a missing cliff for everyone; it was concentrated in the level dimension and made the model too gentle with the players who carry the money. Forecast effect -0.08%/-0.27%/-0.57%/-1.10%/-1.11% at one to five seasons out, intervals excluding zero, gain growing with horizon; IPW is worse than doing nothing everywhere. Star bias -0.393 to -0.418, consistent with the steeper star decline, and whether that is a cost is a dollars question. **New leader: calibrated total, three-season window, aging with survivorship imputation, participation without contract data**, 3.7% better than the pre-participation leader at the valuation season and 26.9% at five. Not yet run: a sensitivity on the replacement-level assumption. No production file or locked decision touched.

**Change log, 2026-09-15g (CORRECTION to 15f):** The 15f contract-ablation figures of -3.98%/-3.97% at four and five seasons out were themselves contaminated. A variance test is insufficient to decide whether a feature can carry a coefficient -- a binary column true for 2% of rows has a healthy standard deviation and cannot -- so with only that test the WITH-contract model kept failing at horizons four and five, exactly where the feature was being judged worst, making the comparison a working model against a crippled one in the opposite direction from the original error. A binary feature now requires 50 rows on its rarer side and a failed fit retries on the base features before giving up; **zero fits fail on any development page.** Final figures: contract data costs -0.26%/-0.68%/-0.91%/-0.90%/-0.87% at one through five seasons out, intervals still excluding zero. **The direction survived all three passes; the magnitude was inflated roughly fourfold.** The best participation model still never sees a contract, but by a hair rather than a mile. Where the feature earns a coefficient tracks the coverage table (2015 page: valuation and one season out only; 2017: out to three; 2019 onward: every horizon), which is the model declining to use a feature it cannot support. Leader and headline gains unchanged: 3.7%/7.2%/10.4%/14.5%/20.4%/26.1% against the pre-participation leader.

**Change log, 2026-09-15f (CORRECTION to 15e):** The 15e claim that contract state was worth 5.1%-12.9% in the participation model **was wrong; contract state makes participation worse.** With no contract data both contract columns are constants, `contract_unknown` is collinear with the intercept, the design is singular, and every fit failed on every horizon so the model fell back to a single base rate -- meaning the ablation compared participation against NO participation model and reported the difference as the contract feature's value. The fallback was silent; a flat 59% predicted for every tier (against actuals of 44% for below-replacement and 97% for 3+ players) is what exposed it. Fixes: contract columns dropped from the design when contract data is absent, so the ablation removes the feature not the model; failed fits now logged loudly; near-constant columns dropped per horizon, which also repaired the with-contract side, where horizon 4 on pages 2015 and 2018 had been failing unnoticed. **Re-measured, contract data costs -0.26%/-0.70%/-1.15%/-3.98%/-3.97% at one through five seasons out**, every interval past the valuation season excluding zero, so the best participation model in the register never sees a contract. It has little to add because trailing level, age, games and experience already carry nearly all the signal (predicted play probability by tier without contracts 48/66/89/95/97 against actual 44/63/91/97/97) -- being good and being available are close to the same question -- and it actively hurts because coverage runs 11% (2015) to 99% (2021), so on early pages the unknown flag is an era indicator and a feature whose availability tracks the calendar teaches the model about the calendar. **This does not bear on Phase 4**, where the contract is the object being priced rather than a predictor. Corrected headline: the leading model beats the pre-participation leader by 3.7%/7.2%/10.4%/14.5%/20.4%/26.1%; participation remains the largest single gain in the rebuild. No production file or locked decision touched.

**Change log, 2026-09-15e:** Participation built (Phase 2) and it is **the largest single gain in the rebuild -- bigger than the three-season window, the shrinkage and the aging curve combined**: 3.6% better than the previous leader at the valuation season, 9.8% at two seasons out, 17.1% at four, 23.0% at five, with the Brier score on whether a player plays falling from 0.278-rising-to-0.595 (placeholder) to 0.131-to-0.164 (roughly flat). Per-horizon logistic, rolling, on age in the target season, trailing level and games share, experience, position and contract state (deals signed on or before the decision date only); each future season gets its own probability rather than a survival chain, so returns are expressible. **The 09-15d prediction is confirmed:** with participation underneath both, the aging walk now BEATS the six per-horizon regressions it replaces (-0.73%/-1.32%/-1.38% at one to three seasons out, tie at four, -2.44% at five) where before it lost by 2.4%/7.3%/3.3%. The curve was always fine; it was being scored without the layer it was designed to sit on, and the walk that Phase 5's simulation needs now costs nothing to use. **Risk to carry:** contract state is worth 5.1%-12.9%, but coverage of the players being valued runs 11% (2015) to 99% (2021) and 97% on the sealed pages -- D8's thin-early-coverage finding in a new place. Most of the measured contract gain therefore comes from three late development pages, and a model leaning on it should do BETTER on the confirmatory pages than the development ones, so a good confirmatory result would be partly a coverage artifact and must be reported that way. The no-contract variant stays registered permanently as the floor. **Bug found and fixed:** the first fit dated contract state once for a training set spanning a decade, handing a 2010 row the contract knowledge of 2015; it got through because `information_set.py` covers season data and the contract side is not yet routed through it. All figures re-measured after the fix. New leader: calibrated total, three-season window, aging walk, participation; the component model with the same layers is within 0.4% and still best on stars (-0.333 against -0.385). No production file or locked decision touched.

**Change log, 2026-09-15d:** Aging step one measured, and its result is provisional by diagnosis. Against the six independent per-horizon regressions it replaces, the explicit aging walk is better one season out (-0.8%), level at two, behind at three to five (+2.4%, +7.3%, +3.3%). **That deficit is a participation deficit, not a curve problem:** for players 31 and over the walk compounds a decline step every year, and at five seasons out among the 34-and-overs it predicts below zero for 99% of them while 98% did not play at all. The walk answers the wrong question -- a 39-year-old is not half a win below replacement, he is retired -- and participation is still a placeholder in which everyone plays forever. The reduced form is not modelling retirement either; it wins by accident, because a separate regression per horizon shrinks toward a number near the mostly-zero observed mean. **Prediction committed in advance: participation closes most of this gap.** The naive (biased) aging curve costs 5.5%/11.3%/11.7%/7.8%/6.1% at one through five seasons out with a star bias of -0.859 against -0.344, so the identification fix is worth up to a ninth of the forecast. **Bug found and fixed:** the first aging walk returned no prediction for the 0.6% of rows with no birthdate, downstream means silently skipped them, and the aging variants were scored on 210 fewer rows than their rivals; the harness should have caught it and now refuses any model returning a missing forecast, since a model that declines to predict its hard cases is scored on an easier sample and wins by forfeit. All aging figures re-measured after the fix. On the star problem the aging walk is better (-0.344 against -0.370). `40_DOCS/model_evidence/Phase3_Aging.md` written from the run; the aging result must not be used to choose an anchor until participation exists. No production file or locked decision touched.

**Change log, 2026-09-15c:** Aging approved and begun in the recommended order (uncorrected additive curve, then participation, then the survivorship correction). `50_REBUILD/code/aging_additive.py` v1.0 fits the yearly change in WAR/82 smoothly in age on within-player consecutive-season changes, rolling, games-weighted, by position, with a level-by-age term, applied by walking a level forward one year at a time (the shape Phase 5's simulation needs). The production curve's LAMBDA=0.55 mean reversion is deliberately absent so no player is shrunk twice. **Identification finding: the level-by-age term is 89% measurement error if fitted the obvious way.** Regressing (rate at t+1 minus rate at t) on the rate at t puts the same noise on both sides, so the coefficient collects regression to the mean and reports it as aging; fitted that way the curve claimed a 3-win 27-year-old loses 0.8 wins a year. Measured on the panel, the yearly change correlates -0.447 with the same-season level and -0.052 with the level one season earlier. **Fix: the lagged level**, whose noise is independent of the change by construction. What survives is plausible -- gains through about 24, crossing over near 25, decline steepening after 30 to -0.38 for a 0.5-win player and -0.64 for a 3-win player at 38, so the "more to lose" effect is real and roughly doubles decline at the top. The naive version is registered as a candidate so its cost appears in forecast error, not just in a correlation. Structurally, the aging variants replace six independent per-horizon regressions (a reduced form) with one map to the valuation season plus an explicit walk (auditable, and the shape simulation needs); whether that structure costs accuracy is still running and is not claimed. Known and uncorrected: the curve understates decline because a yearly change is only measurable on players who did not stop playing. No production file or locked decision touched.

**Change log, 2026-09-15b:** Per-component window result. **The thesis is descriptively vindicated and practically negligible.** The fitted window ordering reproduces the independently measured repeatability ordering exactly (even-strength offence and power play lean hardest on last season at 57/29/14, penalty kill reaches furthest back at 39/33/28, the unallocated residual weights all three seasons equally), which is a claim a single blended total cannot make and which nothing told it to find. But against the same model with one shared window the gain is 0.30%/0.14%/0.21%/0.21% at four of six horizons -- real, and under two thousandths of a win per player-season, roughly $3,500 at the market's own price of a win. Against the standing leader (calibrated total, three-season window) the component model still loses by 1.1% to 8.2%, unchanged, and a fourth season with each component free to ignore it is no better. Reading: summing seven parts with well-chosen windows reproduces very nearly what one well-chosen window on the total already does, because the errors in the parts are largely offsetting. Nothing retired -- aging, participation and pricing all sit underneath and the star-bias tension is unresolved. Variant register corrected to one row per variant after a date rollover double-counted re-runs; fifteen distinct variants inspected. No production file or locked decision touched.

**Change log, 2026-09-15:** Per-component window implemented (each of the seven components fits its own decay rate instead of sharing one) and the aging design written for approval ahead of any aging run. **The fitted per-component windows split exactly as the component thesis predicts, unprompted:** sticky skills lean on last season (even-strength offence and power play decay 0.500 = 57/29/14 across three seasons, even-strength defence 0.600) while noisy ones reach back (penalty kill 0.850 = 39/33/28, shooting and penalties 0.750, unallocated residual 1.000 weighting all three equally). The ordering matches the independently measured persistence (even-strength offence r=0.66, shooting r=0.35, penalty kill r=0.20) and is a claim a single blended total cannot make; the accuracy result was still running at commit time. `40_DOCS/model_evidence/Aging_Design.md` written from `20_CODE/aging_curve.py` directly: the curve becomes an additive difference on the shrunk rate rather than a ratio on a raw total, retiring all four guards; **the production curve's LAMBDA=0.55 mean reversion comes out of the curve entirely**, because the rebuilt forecast already shrinks per component by a fitted amount and running both would shrink twice with the second pull hidden inside "aging"; smooth in age with a level-by-age term and experience as a candidate; survivorship handled by inverse-probability weighting against an imputation challenger; comparables retained as a challenger. Reopens D3, lambda and the comparables pool inside `50_REBUILD/` only. Sequencing decision pending with Thomas (recommended: uncorrected additive curve, then participation, then the correction). Both anchors carry into aging. No production file or locked decision touched.

**Change log, 2026-09-14e fifth follow-up:** Three-season anchor window implemented with a fitted decay rate -- the plan element ("weights over three or more seasons, fitted not fixed") that neither model had. Anchor builder generalised from a hardcoded two-season merge to an n-season geometric-decay window, with the locked 60/40 rule surviving as the two-season, decay-0.667 special case; regression guard confirms every prior figure unchanged to zero difference. **Result: a third season is the largest single gain so far.** The calibrated total improves at every horizon (-0.8% to -3.4%, five of six differences real) and becomes the standing leader. **The fitted decay lands on 0.667 on every page but the earliest, exactly the locked 60/40 ratio**, giving 47/32/21 weights across three seasons -- the recency weighting was never the problem, the window was one season too short. **Nulls recorded:** fitting the window shape per horizon changes nothing (0.0005 wins, wrong direction); a fourth season is identical to three. **The finding that governs the decision: the three-season window improves average accuracy and worsens the treatment of stars** (3+ tier bias -0.31 to -0.37 for the calibrated total, -0.30 to -0.43 for the component model). A longer window is more regression to the mean, which is right on average and wrong where the surplus value sits. The two-season models are the most accurate on 3+ players; the three-season models are the most accurate overall -- different models winning on different criteria, with the deciding criterion (dollar error on a contract) not yet built. Nothing retired. Thirteen variants registered. No production file or locked decision touched.

**Change log, 2026-09-14e fourth follow-up:** Systematic anchor bake-off begun, on instruction not to retire the component model before the full chain is assembled. `50_REBUILD/code/run_bakeoff.py` scores every live candidate on identical rows and logs each to `40_DOCS/model_evidence/variant_register.csv` (committed; model names and summary figures only), so the eventual confirmatory run can state how many variants preceded it. Eight registered. **Result: fitting the trust setting per horizon works.** The component model previously fitted it once against next season and reused it for all six contract years; fitted per horizon the constants rise monotonically for every component and never fall (even-strength offence 40 to 80 games, power play 40 to 160, penalty kill 320 to 2560), and the gap to the benchmark closes from +2.2% to +0.7% at three seasons out and +8.2% to +5.1% at four. The component model now ties the calibrated total from the valuation season through three seasons out. **Rejected:** carrying age only through the shrinkage target is worse at two, three and four seasons out; the age terms and the age-aware norm are not redundant, and a control arm on the calibrated total shows it is not a general effect. **Null, recorded:** the trust grid's 1280-game ceiling was binding on 9 of 42 cells at exactly the losing horizons; lifting it moved only the no-signal components and left accuracy unchanged to three decimals. Star problem now settled by both leaders (within 0.01 wins at the 3+ tier). Next test: a three-season anchor window, which the plan specifies and neither model yet uses. Nothing retired; no production file or locked decision touched. `40_DOCS/model_evidence/Phase1_Bakeoff.md` written from the run.

**Change log, 2026-09-14e third follow-up:** Readability correction, no numbers changed. The Phase 1 results were written in codenames (A0/A1/A2, h0-h5) that carry no meaning outside the plan document, against CLAUDE.md's working-style rule. Added a standing rule to CLAUDE.md: a codename is a filing label, never a name — lead with what the thing is in hockey English. Rewrote `40_DOCS/model_evidence/Phase0_Harness_Report.md` with a "what the names mean" section, the four models renamed to today's model / calibrated total / component model / component model unshrunk, horizons written as plain seasons-ahead, and MAE and bias each explained in a sentence. Same pass over `50_REBUILD/README.md`.

**Change log, 2026-09-14e second follow-up:** PuckPedia exports supplied as CSV and validated. `50_REBUILD/code/contract_source.py` runs the production guard (`skater_value_engine.stage0()`, `read_excel` redirected to the CSV; production unedited) and **both stages PASS** — Stage 0a UFA n=1618/a=0.020142/b=0.015340 vs locked 1616/0.020182/0.015337, Stage 0b raw n=2349 exactly with alpha=0.01844730 vs 0.01845160 and beta=0.02021737 vs 0.02021386, D20 Tobit within 5e-6. The +2/+4 n differences reproduce the "+2/+4 note" already in this record. Structure verified: contracts 6,851 x 40 on every row, trades 2,615 x 68; encodings differ per file (cp1252 / UTF-8) and are detected, not assumed. **Phase 0 item 4 closed:** birthdate table (PuckPedia primary, EP fallback) gives 98.3% age coverage of season rows, flat at 97-100% across 2007-2025, against the plan's assumed ~60%. Ages wired into A1 and A2, with A2 shrinking toward the age-and-position norm the plan specifies. **Phase 1 result, with ages: A2 fails the plan's gate and A1 is the better model.** A1 beats the production baseline 11.9%/17.4%/23.0% MAE at h0/h2/h5, so the rebuild's thesis holds and is large; A2 ties at h0-h2 and loses at h3/h4/h5 (+2.2%/+8.2%/+7.8%, career-clustered intervals excluding zero). Both cut A0's +35% star over-projection to -11%. A2-raw without shrinkage stays worse than A1 everywhere. Next tests before adopting A1: Phase 3 aging, per-horizon reliability constants, and dropping A2's age terms while keeping the norm. Also fixed a `rebuild_config` bug that trusted a placeholder `SOURCE_DIR` from .env and died on a local run. **No production file, output or locked decision changed;** the confidential CSVs are gitignored and uncommitted.

**Change log, 2026-09-14e follow-up:** Corrected the 09-14e entry's availability claim. Ages and contracts were reported unavailable after checking only the container filesystem; **the full source tree is in the Dropbox sync channel** (both PuckPedia exports, `ep_birthdates.csv`, `capspace_clauses`, `trades.db`, the game-level files). The blocker is transport, not absence: the direct download host is refused by the environment's egress policy, and the connector's `.xlsx` text extraction collapses interior empty cells, shifting columns per row (`standard_level` at index 30 in a full-width row, index 25 in a 35-cell row; only 1,398 of 6,851 rows full width). No realignment attempted and the extracted file was deleted rather than left in `10_SOURCE/`. `ep_birthdates.csv` recovered intact (real CSV, no empty cells to collapse) and wired into the rebuild's season table on name+position; coverage 0% to 29.1%. **It does not unblock the aging work:** EP was the second source, scraped for players PuckPedia could not match, so coverage runs 83.5% of 2007 seasons to 0.0% from 2018 onward and falls with quality (35.2% of below-replacement seasons against 10.3% of 3+). No model uses an age. Cheapest unblock for Phase 4 and for ages: a CSV export of the PuckPedia workbook in Dropbox `10_SOURCE/`.

**Change log, 2026-09-14e:** Began the player-model rebuild on the selected plan (`40_DOCS/model_evidence/Player_Model_Rebuild_Plan_Fable.md`) in a new, deliberately isolated `50_REBUILD/` tree. Phase 0 built and **passing its acceptance gate**: shared season table (reproduction guard matches the production loader on all 14,193 keys at zero difference), frozen-information builder (truncation self-tests pass on four pages), and the evaluation harness (rolling fits, zeros for non-participation, Brier and coverage, career-clustered paired bootstrap, decision D's holdout seal enforced in code). The production chain's own forecast re-expressed as a harness model reproduces the star tilt (+1.00 wins, +35% at 3+ on 2015-2021 pages, horizons 0-2). Phase 1 first comparison run: A1 and A2 both beat the production baseline by 12-20% MAE, but **A2 does not beat A1 at every horizon, so the plan's Phase 1 acceptance test is NOT met** and the A1/A2 question stays open until the Phase 3 aging curve exists. **New finding, previously unrecorded:** the WAR export's six components sum to the total exactly through 2022-23 and stop from 2023-24 (97.9% of rows, growing with WAR, about 2% at the median; largest 0.332 wins); the rebuild carries the residual as a seventh unallocated component, which the fit then shrinks entirely to the norm as carrying no signal. Production exposure noted, not acted on: `component_persistence_test.py`'s covariance shares carry the residual inside them, effect unquantified. **No production file, output, locked decision or state figure was changed** — the rebuild writes only inside `50_REBUILD/`, enforced by a path guard rather than by convention. Session log `sessions/2026-09-14e.md`.

**Change log, 2026-09-14c:** Created `40_DOCS/model_evidence/Player_Model_Rebuild_Plan.md` at Thomas's request for a selectable plan that Claude would build. Added PROJECT_STATE pointer and session log. No implementation or locked-decision adoption; Claude's new scratch diagnostics remain attributed and unreproduced. Queue unchanged.

**Change log, 2026-09-14b follow-up:** Compared Fable 5.1's user-supplied assessment with the ground-up review. Appended verified evidence, unverified scratch-result qualifications and revised UFA-reference recommendation to the review and session log. No production or locked-decision change.

**Change log, 2026-09-14b:** Ground-up review requested with all locked assumptions open for discussion. Saved `40_DOCS/model_evidence/Ground_Up_Player_Model_Review.md`, added signing-date/uncertainty/remaining-term review flags and `sessions/2026-09-14b.md`. No statistical rerun, production change or decision adoption. Existing experiment results remain candidate evidence, not a fully historical whole-chain validation.

<!-- Extracted from PROJECT_STATE.md on 2026-09-09 (v3.2 restructure). Pure move, no content change. -->
<!-- The locked decision record (D1-D27 and the review-stage items) plus the running
     change log for the state files. Precedence: this file and PROJECT_STATE.md are the
     source of truth. `git log` is the second, mechanical copy of this history.
     Session-by-session detail lives in 00_STATE/sessions/. -->

---

## Resolved decisions (locked — do not reopen without a deliberate revisit)


**Sample windows**
- Back-test window: **intended 2017-18 onward** (Thomas's stated intent; to verify and update). The trades export currently begins effectively 2018-19 (earliest trade 2018-06-23, only one in 2017-18); re-pulling the missing 2017-18 window is a low-priority to-do. The 2005-vs-2013 debate is closed.
- Draft yield curve: **2005-onward** cohorts (separate calibration window; need not match the back-test).

**Data stack**
- Contracts/trades: **PuckPedia** exports are primary; `player_id` is the canonical entity spine (~97% clean join between the two exports).
- Player value: **Patrick Bacon (TopDownHockey / hockeystats.com)** is the single provider for all player-side metrics — skater WAR, goaltender WAR, era-varying NHLe, draft-slot baselines.
- **Single-provider discipline:** do not mix Evolving-Hockey, MoneyPuck, or others into player value. One scoped exception: the self-built NHL API game-level model, used only for mid-season allocation and as the non-Bacon circularity check.
- **Game Value (GV) does NOT replace Bacon for skater valuation (locked 2026-07-04).** A pre-registered four-test battery asked whether the self-built game-level metric could stand in for Bacon skater WAR. Verdict: no — the gap is structural, not a tuning problem. GV-adj (a WAR-like version with RAPM teammate/competition separation, shrunken finishing talent, deployment controls) recovered for forwards (R²=0.504 vs Bacon 0.612) but defencemen stayed essentially flat (R²=0.012 vs Bacon 0.281-0.295), because defensive value is disproportionately about preventing events not visible in shot-and-shift data. **Hybrid roles locked:** Bacon supplies skater value levels; GV-raw proportions Bacon's season value around mid-season trade dates (ratio-based, so teammate confounds partly cancel); GV-adj + GV-raw are the paired Phase 4b circularity validators (GV-adj primary, GV-raw robustness). This tightens single-provider discipline rather than loosening it.
- NTC/NMC clauses: cap-space.com scrape (~1,672 players, 15,261 contract-season rows, 97.7% hit). Validated internally; cross-checked vs CapWages (93.4% agreement). Join key `puckpedia_ep_id`; dedupe on `player_id + signing_date + cap_hit` before join. The 5-7% source disagreement is treated as measurement error, not a disqualifier.
- `trades.db` (CapFriendly, 2004-2022): contingency only, off critical path; needs 2018-2022 spot-validation before any use.
- **Dead plan:** the old MoneyPuck / Natural Stat Trick / Hockey-Reference / Selenium-PuckPedia approach is retired. Do not reference as current.

**NHLe methodology**
- Bacon era-varying coefficients (`nhle_temporal.csv`) are chosen — justified by survivor-bias correction and era-varying breaks (to be documented in the model overview). Supersedes all static NHLe tables; never mix.

**Modeling conventions**
- Outputs are **surplus ratios**, not raw dollar differentials.
- Player value attaches from **trailing seasons (t-1, t-2)**, never the trade-season row.
- Mid-season trades charged prorated cap cost; mid-season value allocation pending (Work Queue P4).
- Dollars-per-win rate is **market-derived** (GM opportunity cost) -> market-relative value. **UPDATED 2026-07-28:** no longer position-blind — position enters as a slope interaction (see Regression Results, Stage 3 rate). Replacement cost = the regression intercept, not the league minimum (intercept is now shared across positions; only the per-win slope differs). **Two regressions only — RFA and UFA;** ELC value runs through the RFA regression (projected production priced at the RFA rate, minus slotted ELC cost), not a separate ELC fit.
- RFA terminal value uses the **WAR-only coefficient**, not full controls.
- Elite Prospects `rights`/`status` are as-of-scrape-date; never use them to classify historical roster status.
- Bacon's model embeds author-confirmed look-ahead (post-hoc career outcomes): documented in limitations, not fatal.
- Same-name collisions needing manual disambiguation: **Sebastian Aho, Elias Pettersson, Connor Murphy, Josh Anderson**.

**Phase 1b decisions (locked 2026-07-05 — D1-D10)**
- **D1 — market label:** each contract-*season* is labeled RFA/UFA by the player's control status that season (`season_start < ufa_year` -> RFA), not by the market the contract was originally signed in. Handles contracts that straddle RFA-into-UFA years. Metadata only under D7 (does not change the price).
- **D2/D6 — the WAR_AAV_Regression_Report_v2 rate was goalie-contaminated.** Reproducing the locked report byte-for-byte (guard in `skater_value_engine.py`, Stage 0a) revealed its sample pooled goalies in with skaters — never documented in the report's methods section. Goalies are 12.5% of the old UFA sample and 7.4% of RFA, on a different WAR scale, and this diluted the skater dollars-per-WAR rate by ~26% while goalies separately got their own engine on 2026-06-30 — a mis-specification (pooling populations whose x-variable means different things) that, once found, could not be kept. **Skater-only re-derivation adopted (identical spec otherwise).**
- **D7 — ONE skater market, not two.** The RFA/UFA "distinctness" in the old pooled report (F=3.63, p=0.0266) does not survive goalie removal: skater-only F=0.12, p=0.887 — statistically indistinguishable. The asymmetric goalie share across the two old samples was manufacturing the apparent gap. A single rate now prices both markets; ELC-via-RFA and RFA terminal value are unaffected (there is simply one rate to apply instead of two).
- **D8 — regression estimation window moved to 2018-2025 starts** (from 2015-2025). The PuckPedia export's coverage of 2015-2017 is thin and selected (63/223/452 contracts for 2015/16/17 vs a stable ~680-790/yr from 2018 on) — surviving early contracts are a non-representative slice (fitted intercepts ~4.8% cap vs a stable ~1.8-2.0% every year from 2018). This also aligns the rate's estimation window with the back-test window. **Supersedes the flat-cap Chow-break finding below** (see Regression Results).
- **D9 — no era/regime split in the skater rate.** Within the 2018+ window, the "flat-cap regime" Chow break is no longer clearly present (2018-19 vs flat-cap p=0.75); the only surviving structure is a marginal post-2023 cheapening (p=0.044), treated as noise for now. One flat rate is used; era-specific rates remain available as a robustness re-run. This makes D2b (which regime-keying convention to use for Layer 2 trade-date projections) moot until that robustness pass is run.
- **D10 — Value_t floors at the league-minimum base salary** for that season (2015-16: $575K ... 2025-26: $775K, per-season table in `skater_value_engine.py`). Rationale: a replacement-level player can always be signed at the league minimum, so no player's modeled production value should price below it. The floor is an exogenous, CBA-set constant — it uses no outcome data, so it introduces no circularity, look-ahead, or selection-bias exposure. Binds on 5.3% of priced rows (368/6,892), adding $182M in aggregate Value_t across the sample — a small, sane correction concentrated on deep-negative-trailing-WAR seasons.

**Phase 1b Layer 2 + Phase 1c/1d/1a decisions (locked 2026-07-05 — D11-D19)**
- **D3 (locked earlier, applied here) — aging curve as a decay PATH, not a level substitute.** Layer 2 projects future contract seasons by anchoring on the trailing 60/40 raw WAR (the exact Layer 1 number) and multiplying by the *ratio* path the locked aging curve implies (each future per-82 level ÷ its own starting level). Raw units in, raw units out — no unit mismatch with the locked $/WAR rate. Positive-anchor backcast (2018-2022, ~2,200 players/horizon) beats hold-flat by +8.7/+6.7/+8.3% at k=1/2/3 (MAE ≈ 0.47/0.70/0.78 WAR, ~$0.95-1.57M).
- **D11 — ex-ante cap path.** Future cap ceilings in any projection = the valuation season's known ceiling grown at 3%/yr, NEVER the realized future ceiling (a 2019 valuation must not "know" COVID froze the cap). Extends the trade-date-information-set principle. Both sides of a trade share the path, so path error largely cancels in surplus ratios. League minimums use the CBA's published forward schedule (genuinely ex-ante over most horizons; 2026+ steps come from the 2025 MOU — third-order vintage caveat, documented).
- **D12 v3 — negative-anchor handling (replacement reversion).** Full trail preserved for the paper appendix: v1 froze any low anchor flat (rejected — threw away curve info); v2 was Thomas's reflection rule, reflecting the multiplier around 1 for negative anchors (theoretically clean, beat hold-flat at k=1 +1.8% but INVERTED at longer horizons −4.1%/−8.3%); v3 (locked) keeps the real anchor at k=0 and projects every future season at 0 WAR (replacement). Diagnosis that killed v2: below-replacement players who keep playing overwhelmingly bounce back (93% improved at k=1, 81% ended positive, mean −0.22→+0.32) — a negative trailing WAR is mostly noise, and the aging curve is the wrong instrument for it; mean-reversion-to-replacement is right. v3 beat every alternative at every horizon (MAE 0.364/0.569/0.562 vs hold-flat 0.551/0.733/0.662; +34.0/+22.3/+15.1%). Applies to ALL negative anchors, curve-eligible or not.
- **D13 — RFA terminal-value truncation.** Control-year rights are a right, not an obligation: the terminal value truncates at the first control year whose projected surplus goes negative (the team walks away, and the rights vanish for all later years — you cannot skip a year and re-qualify). Raw untruncated sum also reported. Binds on only ~0.1% of contracts under the current value frame (see D14).
- **D14(c) — fringe terminal-value calibration.** The locked "replacement cost = intercept" convention makes a 0-WAR control year worth ~1.85% of cap while its QO costs less, so nearly every control year reads as worth qualifying — the model predicted only 18% of the 614 real walk-aways in-window. A net-of-replacement frame over-corrected (wrongly zeroed 44% of players teams kept). Resolution (locked): weight each control year by the OBSERVED qualify rate for players of that projected quality, calibrated from real qualify-or-walk decisions in the spine, gates compounding per year. Re-estimated from the spine every run, no hardcoded rates. **Rates as of the 2026-07-28 local run (post-Stage-4 fix): star 100.0% (n=22), regular 93.2% (n=190), fringe 79.3% (n=595), below-replacement 67.3% (n=1,463), total n=2,270.** The pre-fix table (star 100.0%/22, regular 93.2%/190, fringe 79.3%/595, negative 70.3%/424, total n=1,231) is reported alongside on every run so the correction stays visible. Effect on terminal values at the 2026-07-28 rate: fringe median $1.70M→$1.12M, below-replacement $0.67M→$0.46M.
- **QO era rule (locked as built).** Qualifying offers computed on base salary, one year, iterated year-over-year: old CBA bands (≤$660K→110%; <$1M→105% cap $1M; ≥$1M→100%, +120%-of-cap-hit rule for 2020+-signed as a proxy on start year) through summer 2026; new 2026 CBA bands (≤$1.25M→110%; <$1.75M→105% cap $1.75M; ≥$1.75M→min(100%, 120% cap hit)) from offseason 2026 on. Every QO floored at that season's league minimum. The 2026 bands were unknowable pre-Sept-2025 — third-order ex-ante caveat, documented not modeled. Mechanics assert-self-test on import.
- **D15 — GM impatience excluded from r.** The discount rate is normative/fundamentals-only. If r were calibrated to how GMs actually behave, the back-test could not detect the future-asset mispricing it exists to find (it would assume its own conclusion). GM over-discounting is a FINDING the back-test measures, never an input. (Standard sports-econ identification, cf. the NFL draft-pick over-discounting literature.)
- **D16(i) — discount structure.** Survival probability multiplies the VALUE side (a player who exits stops producing) while cap growth sits in the denominator — chosen over a flat r = g + h because exits kill production but not necessarily the cap hit (injured/buried players still count). Retirement voiding a cap hit is a documented simplification; keeping cost unconditional errs conservative on NPV.
- **D17 — g = 3%, reused from D11.** One cap-growth assumption, two uses (growing ex-ante ceilings AND discounting). They mesh: value holds constant in cap-share terms while a fixed cap hit gets relatively cheaper each year ("good contracts age well in a rising cap"), and cross-year dollars become comparable in today's cap-share units.
- **D18 — exit hazard (h) estimated from the panel.** For every GP≥10 skater-season (the priced population), the fraction with NO NHL season at t+1, by quality×age bucket, transition years 2018-2024 (matches the back-test window AND the range where the age join is complete — older years would undercount exits, since the age join misses precisely the pre-2018 retirees). Findings: established players barely exit (star 1.1%, regular 0.9%/yr) — exits are a fringe/negative phenomenon (10.3%/19.4%) that compounds hard with age (35+ fringe 33%, 35+ negative 52%). Robustness: year-by-year stable, COVID transition was LOWER not higher, 18.4% of "exiters" return within two years (so raw hazard mildly overstates permanent loss — conservative direction). Care-point built in: h captures ONLY total-exit events — the aging curve (within-player deltas, survivors only) and D12 v3 (collapse-while-playing) handle decline, so no double-count. Control years carry the D14(c) qualify gates INSTEAD of h (those gates already internalize departure at the tender decision — applying both would double-count).
- **D19 — goalie forward projection (flat) + λ CONVENTION CORRECTION.** No goalie aging curve exists (locked earlier); goalie projection = trailing 50/30/20 cascade → shrink toward the league-average goalie → held flat over the horizon (the shrinkage IS the mean-reversion device). **Correction discovered building 1d:** the documented goalie shrinkage "λ=0.65, surprisingly close to the skater 0.55" has the label flipped. λ=0.65 is the weight on the LEAGUE AVERAGE; goalies KEEP 35% of trailing (vs skaters keeping 55%) — much harder shrinkage, as a-priori expected from goalies' weaker year-to-year signal. Confirmed three ways: (a) `goalie_value_spine.csv`'s stored `shrunk_projection` backs out kept=0.35 exactly; (b) head-to-head on 645 goalie-seasons, kept-0.35 predicts next-season WAR better (MAE 2.084 vs 2.131); (c) reliability logic (optimal kept ≈ persistence r ≈ 0.26-0.35). The shipped spine was RIGHT; the narrative wording is wrong — corrected in Regression Results / Player Model Progress Log. Goalie rookies (no NHL history) now return unpriced → prospect pillar, mirroring the skater no-anchor rule (the old league-average fallback wrongly priced unknown ELC goalies as average NHL starters — it had put them atop the entire NPV list). Goalie exit hazard estimated separately from `Goalies_WAR.csv` (overall 11.55%/yr, same age gradient).

**D20-D21 (locked 2026-07-05 — COVID proration + curve-routing look-ahead fix)**

- **D20 — schedule proration.** WAR is a season TOTAL, so the two schedule-shortened seasons mechanically deflated every anchor drawn from them (2019-20 ~70 team games, 2020-21 56). All anchor construction (skater 60/40, goalie 50/30/20 cascade, exit-hazard quality buckets) now scales those two seasons to an 82-game basis first: ×82/70 and ×82/56 (single 82/70 factor for 2019-20 is a documented simplification, ±2% of per-team exact). Player-GP proration was considered and REJECTED — it credits games not played and rewards fragility; availability stays signal. Affected: ~40% of NPV rows (valuation seasons 2020-2022 skaters, 2020-2023 goalies via t-3). **Rates refit on prorated inputs** (design of D6-D9 unchanged, numbers superseded): skater α=0.01831864, β=0.01924854, n=2349, R²=0.4649 (up from 0.4638; $/WAR at 25-26 cap $1.84M, was $1.93M — slope flattens ~5% mechanically); goalie α_G=0.01391356, β_G=0.01059314, R²=0.5280 (up from 0.5261). Goalie shrinkage λ re-estimated via the original 5-fold player-split CV on prorated data: **stays 0.65** (procedure validated by reproducing the locked 0.65 exactly on raw data first). The old raw-anchor rates are retained inside the engines as continuity guards, so the D20 delta is provably the only change. Headline effect: Makar 2021 NPV −21.4→−15.2M; J. Hughes 2022 −8.8→−5.0M; median |change| across all 2,909 contracts $0.07M (surgical). Q. Hughes 2021 barely moves (−30.4→−30.2) — his early seasons are genuinely rated poorly by Bacon, a single-provider observation for the Phase 4b validators, not a COVID artifact.
- **D21 — aging-curve routing re-based to age−1.** v1.0 asked the curve for a qualifying (GP≥20) season at the player's age AT t0 — but that season IS the t0 season, so curve eligibility (and the comparable profile) leaked valuation-season information, violating trailing-only. Worst symptom: Logan O'Connor 2025 (29yo, 6-yr deal) fell to flat_no_curve because his in-progress 25-26 season had 13 GP, so his career-best anchor projected six years with ZERO aging decay — #2 in the entire NPV file. Fix: curve bases at age−1 (fallback age−2, then flat), ratios renormalized so k=0 keeps ratio 1.0 (the k=0 == Layer 1 identity is preserved and re-verified, max diff $0.00). O'Connor 2025: +14.6→+7.5M and out of the top-8. Path mix: curve 901→969, flat_no_curve 759→724 of 2,909. Backcast re-run post-D20/D21: curve still beats hold-flat at every horizon (+1.5/+5.8/+8.1% positive anchors).
- **`goalie_value_engine.py` — NEW (rebuilt).** The goalie spine builder only ever existed inside the 2026-07-02 session; this closes the reproducibility hole. Parity gate: reproduces the locked `goalie_value_spine.csv` to the cent (1,730 priced rows, max diff $0.0003) before proration switches on. Documented residual: the rate-sample reconstruction lands n=353 vs the reported n=350 (name-variant edge cases, coefficients within 3e-5 — same class as the skater Stage-0a +2/+4 note). Output: `goalie_value_spine_v2.csv`; `contract_npv.py` self-calibrates from v2.
- **Housekeeping with D20/D21:** `undiscounted_surplus` column renamed `surplus_no_survival` (the old name implied same-flows-undiscounted; it also excludes survival weighting, which caused a real misdiagnosis); NPV run-log top-8 header reframed as "asset bundles incl. RFA control years"; latent NameError in `exit_hazard.py`'s standalone GP≥1 sensitivity fixed.
- **Open check — RESOLVED 2026-07-28, and the recorded cause was wrong twice over.** The suspected `WAR_with_age` join miss does not exist: Samoskevich's rows are clean, exact-matched, carry the correct `nhl_id` 8482713, and the aging curve projects him without error from age 22. **The real mechanism is the MIN_GP=20 panel filter.** His 2023-24 rookie season was 7 games, so it is excluded from the curve's panel, leaving him with no age-21 observation. Any valuation whose age−1 base lands on 21 therefore finds nothing at lag 1, nothing at lag 2, and falls through to flat. **This generalises to any young player whose first exposure was a short cameo**, which is why it is now a Standing Flag rather than a one-player note. Direction stays conservative (flat understates a player the curve would project upward), but it hits precisely the population the young-extension negative-NPV finding lives in, so it needs a materiality count before the paper.

**v2.1 — local run confirmed (2026-07-05).** Thomas ran the full chain locally; all guards passed. Skater k=0 vs Layer 1 max diff $0.00. Full sweep prices 2,909 contracts (2,591 skater, 318 goalie); NPV distribution p10 −8.15 / median +0.76 / p90 +2.97 ($M); discounting bite median $0.10M. Panel: 6,829 rows over 8 league-years, firewall tag on every row. Goalie k=0 parity: divergent rows are all benign name-variant recoveries (Matthew→Matt Murray, Christopher→Chris Gibson, Zachary→Zach Sawchenko) where the NPV engine's normalizer finds an NHL history the frozen spine missed and prices the goalie MORE accurately (lower, history-based, vs the spine's league-average fallback). All are depth goalies with negligible surplus; the sweep uses the engine's better number. Minor reporting note **[FIXED 2026-07-28]**: the battery's [1b] counter sampled 150 rows and printed 1 divergent row when there were actually 6. Changed to iterate the full set. Verified on Thomas's machine: it now reads 666 priced goalie rows and reports the 6, and the assert threshold scales with the row count (`max(2, 3% of checked)` = 19), so widening the loop does not trip it. **`contract_npv_panel.py` added** as a validation-only artifact (convergence diagnostic; never a back-test input).

**Deferred flag (Phase 3, logged not decided):** the pick discount premium ("picks discount at a higher rate than players") has a double-count risk — the draft yield curve already prices bust probability per slot, so any pick-specific premium must cover ONLY what the curve doesn't (arrival delay, future-pick team-identity uncertainty). Enters the batch notes now so it isn't rediscovered at Phase 3. **STATUS UPDATE 2026-07-19: comes due at Phase 3a step 3 (see Work queue).**

**Phase 3a decisions (locked 2026-07-14/2026-07-19 — D22-D27): the draft-pick yield curve**
- **D22 — harvest window:** a pick's value is the surplus over a fixed **D+1..D+9** calendar window (nine seasons starting the season after the draft). Chosen over status-based control reconstruction (pre-2015 contracts unobservable); widened from 7 to 9 so NCAA/Europe late arrivers aren't undercounted. No-NHL seasons contribute zero value AND zero cost.
- **D23 — modeled costs, uniform (Rule A canonical, Thomas 2026-07-19):** ELC seasons at the slotted CBA class maximum with **ELC length per the CBA signing-age schedule (3/2/1 years at ≤21 / 22-23 / 24+**, age proxied at first GP≥10 season — added after a flat 3-year rule inflated late-arriver slots, caught when Kaprizov outranked McDavid). Sub-10-GP cameos prorate cost+floor by GP/82 and don't burn ELC years. **Post-ELC seasons: cost = market-predicted share of realized production ⇒ surplus zero BY CONSTRUCTION** — rests on the locked D7 one-market finding; the curve is honestly an ELC-surplus curve. Rule B (trailing 60/40-anchor cost) ships as a robustness column: **re-measured 2026-07-28 against the Stage 3 rate — 7.5% higher at pick 1, less elsewhere, unchanged from the original 2026-07-14 read.** Fork remains empirically minor. **Zero-surplus rule stress-tested at review item 4.3/3.6 (2026-07-28) and held:** the concern (averaging outcomes through a curved price equation differs from pricing each outcome) requires a curved equation; the Stage 3 rate is a straight line, so the effect that motivated the worry is gone except at the league-minimum floor (a genuine kink), which binds over a wider range under the new, lower intercept (~-0.24 projected WAR vs ~-0.53 before) but affects only a small tail given replacement-reversion.
- **D24 — units/discounting:** cap-share throughout; under D11+D17 the 3% growth and 3% discount cancel exactly, so the curve primitive is the plain sum of cap-share surpluses and pricing = one multiplication by any season's ceiling. Documented rate-stability assumption: the 2018-2025 rate prices 2007-era outcomes.
- **D25 — fitting cohorts 2007-2017** (complete D+9 windows only; 2005-06 left-truncated — closes that open question; 2018+ right-censored). Corrects the batch note's 2007-2019 (seven-window arithmetic).
- **D26 — one fixed structural curve** — deliberate, bounded, documented exception to the trailing-only rule (institutional regularity; GM pick-value-table practice; NFL draft-curve literature). Defense pre-written for Karl.
- **D27 — goalies via the goalie rate** (D20 constants), no goalie floor (mirrors the locked engine), Goalies_WAR summed within name-season. Short-season proration extended to 2012-13 at **×82/48** (D20 principle, value side only).
- **Headline curve at the 25-26 cap — ORIGINAL BUILD (2026-07-19, D20 rate, no position split):** pick 1 $13.7M · 2 $8.9M · 3-5 $7.3M · 6-10 $6.7M · 11-20 $5.3M · 21-32 $4.2M · 33-50 $3.2M · 51-100 $2.0M · 101-150 $1.4M · 151-224 $0.8M. Monotone with no imposed smoothing; medians zero from pick 101 (lottery skew); per-slot shape r=0.893 vs Bacon's independent NHLer probabilities. Local runs confirmed (both scripts). **SUPERSEDED 2026-07-28 — see the rebuilt curve immediately below; kept here as an audit trail.**
- **Headline curve at the 25-26 cap — REBUILT 2026-07-28 (review item 4.3, on the Stage 3 censored/position-interaction rate):** pick 1 $13.65M · 2 $8.33M · 3-5 $6.83M · 6-10 $5.75M · 11-20 $4.30M · 21-32 $3.20M · 33-50 $2.44M · 51-100 $1.54M · 101-150 $1.09M · 151-224 $0.61M. Mechanical update only (line 137 of `draft_yield_curve.py` re-pointed at the new rate, applying each pick's linked player's position); Rule A / zero-surplus convention unchanged (see D23 above). **The curve steepened substantially — the pick-1-to-tail ratio moved from about 16.9 to 22.4** — because the new intercept is lower and the top of the draft is disproportionately forwards priced on the higher per-win slope built into the position interaction. Goalies still route through the separate goalie rate (D20 constants), unaffected by the Stage 3 skater rate change.
- **Item 5.5 — bootstrap intervals on the rebuilt curve (10,000 resamples per bucket):** pick 1 $13.65M (95% CI $9.24M–$18.61M, asymmetric — wider above the mean than below); pick 2 $8.33M ($5.63M–$10.96M); picks 3-5 $6.83M ($4.75M–$9.19M); picks 6-10 $5.75M ($4.54M–$7.03M); picks 11-20 $4.30M ($3.46M–$5.15M); picks 21-32 $3.20M ($2.65M–$3.80M); picks 33-50 $2.44M ($1.95M–$2.98M); picks 51-100 $1.54M ($1.31M–$1.78M); picks 101-150 $1.09M ($0.88M–$1.31M); picks 151-224 $0.61M ($0.50M–$0.73M). Pick 1 vs pick 2: gap $5.29M, 95% CI $0.18M to $10.82M, a 2.0% chance the ordering reverses on resampling (matches the review's own 1.9% estimate at the old rate almost exactly). The late-bucket intervals agree closely with the normal-approximation standard errors in width, but are visibly asymmetric at the top — symmetric error bars would misrepresent pick 1.
- **Item 5.6 — name-match exposure on the linkage:** of 1,167 linked picks, 868 (83.7% of curve value) matched by a shared identifier, 283 (15.0% of value) by name agreement, 16 (1.3%) by a hand-verified alias; 1,157 picks have no professional record and contribute nothing. **16.3% of the curve's total value rests on a name match rather than a shared ID** — close to the review's own estimate (17.2% of value, 25.6% of linked picks).
- **Three data discoveries (see Standing flags):** WAR_with_age nhl_id pollution (**counts corrected 2026-07-27 to 23 IDs / 217 rows / 47 players** — see Standing Flags), Erik Gustafsson = third WAR.csv merged name (2012 #93 pick excluded), Goalies_WAR per-team split rows (sum within name-season).

**Player Model Review — Stages 2-5 (CLOSED 2026-07-28): every numbered item across all five review stages is now resolved.** Stage 1 closed 2026-07-27 (see the v2.5 change-log entry and Standing Flags). This block covers Stages 2-5, which use the review's own item numbering (2.x-5.x) rather than new D-numbers, since none of these are single load-bearing design choices in the D1-D27 sense — they are verify-then-fix items against an existing spec.

- **Stage 2 — pre-registered contract-length test, decisive null.** Built a specification with production AND a contract-length term (`alpha=0.00272035, b_war=0.01040552 [$0.99M/win], c_len=0.00859642 [$0.82M/extra year], n=2349, r2=0.727349`, mean length 2.3057 seasons), then tested — with the reading rule fixed and signed BEFORE running — whether that length term reflects real value using Game Value (the project's independent, zero-Bacon-input outcome metric) across 1,781 skater contracts on a fixed 3-season horizon (2 and 4-season legs as robustness). **Result: a decisive null (s=0) — the length term carries no genuine outcome signal.** This closes the central worry from the 2026-07-26 review (that omitting length inflated the price-per-win estimate and mechanically manufactured the long-contract-negative-NPV finding): **the finding is real, not a model artifact**, and length is dropped from the adopted equation as a certainty discount already absorbed elsewhere, not a priced quantity.
- **Stage 3 — the price equation rebuilt: left-censored, straight-line, position-interaction.** Old (D20) rate: `alpha=0.01831864, beta=0.01924854, n=2349, r2=0.464947` — OLS, ignored that 529/2,349 contracts (22.5%) sit exactly at the league minimum (not negotiated prices) and are position-blind. **New locked rate (`NEW_LOCKED`, same n=2,349 sample):** `alpha=0.0132478230` ($1.265M, value of a zero-win player, one intercept for both positions) `+ beta=0.0212322891` ($2.028M/win, forwards) `+ beta_d_add=0.0028702824` ($0.274M/win extra for defencemen, so D pay $2.302M/win) — fit by left-censored (Tobit) maximum likelihood, straight in production, no length term (per Stage 2). A bent (nonlinear) price curve was tested and rejected on out-of-sample prediction despite fitting better in-sample. **Benchmark correction mid-stage:** the criteria for judging candidate specifications were initially set against the league minimum; Thomas caught that the right benchmark is what marginal roster players actually earn, which required rewriting the signed criteria document and re-ranking the specifications before this rate was accepted. One-year contracts see the biggest swing under the new rate (+$0.95M → +$0.56M, a 41% drop), because the lower intercept cuts hardest for players near replacement, and short deals disproportionately involve those players.
- **Stage 4 — retention calibration was fitted on a selection-biased sample; corrected.** The RFA-tender calibration (does a club qualify a player or let him walk) had silently excluded players with no recent NHL games, because sorting into a talent bucket needs a production figure and those players have none — but players with no recent NHL games are exactly the ones clubs walk away from. Used-in-calibration: 1,231 decisions, 21.3% walked away. Dropped-for-no-games: 1,039 decisions, 33.9% walked away. All-eligible: 2,270, true rate 27.0%. **Fix: a missing production figure is now treated as informative (below-replacement), not skipped.** The star/regular/fringe bucket rates do not move (confirms the fix landed correctly); only the below-replacement composition shifts. **Smaller than the review estimated:** terminal value was overstated 12.3% for a 3-control-year player (review estimated 20-25%; five control years are needed to reach 20%, since most of the gap is composition, which does not compound like a rate does). **Checked for over-correction** (three separate changes — the lower intercept, the retention gate, and the more aggressive gate — all push fringe value down at once): tested against the corrected price equation, the model still implies materially MORE generous retention than clubs actually show (91.6% modeled vs 79.3% observed for fringe; 79.6% vs 67.3% for below-replacement) — the gate is still doing real work, no further change needed. Caveat for the write-up: this verdict rests on roughly a $300K margin between a zero-win player's modeled value and a typical qualifying offer; at the low end of the intercept's defensible range the answer reverses.
- **Floor-timing objection considered and withdrawn.** The review argued the league-minimum floor should apply AFTER the survival adjustment (a roster spot is worth the minimum whether or not this player holds it). **Rejected, no code change:** the model prices a specific player, not a roster spot; his employment (and the survival probability of it continuing) is the condition the floor is conditional on. Crediting the floor unconditionally would book replacement value without booking replacement cost — the club still has to go sign and pay someone if this player leaves. Only the written justification changes; the calculation was already correct.
- **The draft curve was not independent of the price equation and had gone stale the moment the rate changed** — rebuilt at review item 4.3 on the new rate with the position split (see the D22-D27 block above for the rebuilt headline curve, bootstrap intervals, and name-match exposure).
- **Stage 5 — documentation and identification, all seven items closed.** 5.1 (retrospective-estimation exposures) and 5.7 (AAV-vs-cap-hit mismatch) written up as documented limitations, no code change. 5.2: the aging curve's claim of "no look-ahead" corrected — true for the player being projected, not for his comparables, whose profiles are drawn from the full panel including future seasons; wording now matches the implementation. 5.3 and 5.4 resolved by Claude on delegated call (Thomas: "your call as you see fit") — see the cap-share/opportunity-cost note in Model Spec above (5.3) and the replacement-reversion/risk-tier interaction below (5.4). 5.5 and 5.6 (bootstrap intervals, name-match exposure) — see the D22-D27 block above.
  - **5.4 — replacement-reversion vs. risk tiers, recorded with a named directional bias, no code change.** Below-replacement players bounce back 93% of the time (the project's own D12 v3 evidence), so keying their risk tier on the reverted (recovered) projection rather than the raw observed production is defensible — the reverted figure is the honest expectation conditional on playing again. **But** that 93% is itself conditional on appearing again, and exit is precisely the event that removes a player from that sample — so exit risk is likely UNDERSTATED, and value correspondingly overstated, for below-replacement players specifically. Effect is bounded by how little value that population carries.
- **Two `[TBD]`s carried forward, not fixed:** the stability check for the aging curve and the risk table (5.1); the cost-certainty question from the length/term-premium specification (dissolved in substance by Stage 2's null result, but not formally closed as a spec question).
- **Net effect across all four corrections (Stage 2 null + Stage 3 rate + Stage 4 retention fix + the floor-timing non-change):** two raise valuations, two lower them; on an eight-year contract they net to roughly a 1.5% change — a stronger robustness statement than making no changes at all.
- **Deliverables produced this session:** `Project_Status_Report_July_2026.docx` updated with tracked (red-text) changes reflecting the new rate and retention findings (uploaded to Dropbox, `xNPV Model/40_DOCS/`, 2026-07-28 03:30); `Model_Review_Resolution_July_2026.md`, a plain-language record of how every review-stage item was resolved, generated as a chat deliverable — **RESOLVED 2026-07-30: uploaded to Dropbox `40_DOCS/` during the file-system migration.**
- **VERIFICATION GAP — LARGELY CLOSED 2026-07-28 (evening).** Two full local runs on Thomas's machine confirmed the following, each reproducing its documented figures:
  - **The Stage 3 position-split rate is in force.** `alpha=0.01324782`, `beta_F=0.02123229`, `beta_D=0.02410257`, resolved through the projection module's own `skater_slope()` helper. The rate change genuinely landed in `skater_forward_projection.py` on 2026-07-27 (line 195 of that file records the supersession).
  - **The Stage 4 retention fix reproduces exactly.** Walk-away rate 21.3% (n=1,231) pre-fix to 27.0% (n=2,270) fixed, with the star, regular, and fringe rates unmoved at 100.0 / 93.2 / 79.3 — which is precisely the check the review said would confirm the fix landed where intended.
  - **Item 1.10** reports 1,084 real salaries against 355 substitutes (documented: 1,083 / 356; the one-contract difference is the highest-salary rule working).
  - **The full NPV sweep** prices 2,909 contracts with the skater k=0 identity exact at $0.00. *(2026-09-09: the sweep now prices 2,981 — the goalie count rose 318 → 390 with the 2026-07-29 flat-carry fix; skater count 2,591 and k=0 $0.00 both unchanged and reproduced post-migration.)*
  - **CAVEAT ON WHAT THIS PROVES.** `rfa_terminal_value.py` was rebuilt this session from the verified 2026-07-06 cloud copy, because the local file was damaged mid-session by a non-runnable code sketch. The Stage 4 fix inside it is therefore a **reimplementation**. It matches the documented behaviour on all four buckets and both sample sizes, which is strong evidence of functional identity, but it is not guaranteed byte-identical to whatever was originally written.
  - **STILL UNVERIFIED (as of 2026-07-28):** two Stage 2-5 items live in scripts that were not run in this pass. (1) The **Stage 2 length-term null test**, which sits in the price-equation work. (2) The **rebuilt draft curve** (review item 4.3), which has never been reproduced locally. The second is the one that bites: until it closes, `draft_yield_curve.csv` on disk is the pre-rebuild version, so any pick pricing that reads it uses the shallower curve.
  - **UPDATE 2026-09-09:** item (2) CLOSED — `draft_pick_linkage.py` and `draft_yield_curve.py` re-run on the desktop machine, the rebuilt curve reproduces to the cent (pick 1 $13.65M … pick 151-224 $0.61M), monotone, `draft_pick_outcomes.csv` 2,324 picks. `draft_yield_curve.csv` on disk is now the rebuilt version.
  - **UPDATE 2026-09-09 (later):** item (1) CLOSED — `term_premium_test.py` v1.0 run locally against the game-log DB. Every hard-coded spec constant reproduces exactly (locked-sample n=2,349, price-equation R²=0.727279, intercept 0.00272035, per-win 0.01040552 = $0.9937M, per-year 0.00859642 = $0.8210M, mean length 2.3057). **Headline decisive null confirmed:** main spec (GV-adj, K=3, n=1,781) term coefficient f = −0.0135 wins/season/year of term, 95% CI [−0.0360, +0.0089] **contains zero**; share s = −0.016; **share carried on the value side = 0.000**. Same null at K=2 (f=−0.0107, s=−0.013) and K=4 (f=−0.0148, s=−0.018). Position/status splits are secondary and mixed (forwards-only f=+0.0273 CI excludes zero → s=0.033; UFA-only f=−0.0305 negative) but the pooled result governs, and every leg carries 0.000 on the value side. **GV-raw robustness legs not produced this run** (the script needs re-pointing at the raw GV table for the rebased + zero-sum legs); the GV-adj headline is unambiguous, so Stage 2 verification is closed, with the GV-raw legs logged as an optional extension. **All Stage 2-5 verification items are now closed.** *(Note: PROJECT_STATE / earlier records quoted the length-spec R² as 0.727349; the script's own asserted spec constant and output are 0.727279 — the earlier figure was a transcription slip.)*

**2026-07-28 (evening) — three results that are now closed, and two decisions that are not.**

- **Aging-curve split-sample stability check — RUN AND PASSED.** Karl's defence for fitting the curve on the whole panel is that how a player ages is a fact about human beings rather than about any particular era, so applying it at every decision date is not look-ahead. That was asserted. It is now tested. Method: **within-player age deltas** (the change in per-82 WAR from age a to a+1 for the same man) rather than age-group means, because comparing the average 24-year-old to the average 32-year-old confuses aging with survivorship. Early era 2007-2015 against late 2016-2025, differences tested by a **player-clustered bootstrap** (resampling players, not player-seasons, since one player contributes many correlated rows). Result on 7,530 usable deltas across 1,479 players: **forwards differ at 0 of 16 ages; defence at 1 of 16** (age 30, where the early cell has n=30). Across 32 tests at 95% chance alone predicts about 1.6 false positives, so one flag is what no real difference looks like. Thomas's local run reproduced every figure digit for digit. Script: `aging_split_sample.py`. **This closes one of the two `[TBD]`s carried out of Stage 5.**
- **Control-year departure is charged inconsistently across positions — TESTED, both fixes PARKED.** The model asks whether a club will TENDER a restricted free agent. It never asks whether he then actually played. The test that separates those two events took every qualify-or-walk decision and asked whether the player appeared in the league the following season, **conditioned on his being an NHL regular at the decision** — without that conditioning roughly half of every apparent disappearance is an AHL player who was never in the league to leave it, and the exit rates come out absurd. Result: of players a club walked away from, **41.9% of skaters and 42.9% of goaltenders also left the league**, so the tender gate measures club retention rather than league exit and the two only partly overlap. Skaters and goaltenders are statistically indistinguishable on this, which removes any basis for treating the positions differently. Two consequences follow, neither actioned:
  - **Skaters (a D14(c) reopen).** Conditional on being tendered, a skater still exits at **13.1%/yr**, none of it counted. The correct control-year weight is P(tendered) x P(plays | tendered) and only the first term is in. Not double-charging: the 42% overlap sits in the *walked* branch, which the gate already zeroes, while this sits in the disjoint *kept* branch. Corrected weights at a one-game bar: below-replacement 0.694→0.619, fringe 0.795→0.753, regular 0.888→0.877, star unchanged. Compounded over three control years for a below-replacement player: 0.334 against 0.237, a factor of 1.41.
  - **Goaltenders (a new decision, and the larger of the two).** Goalie control years are weighted by **nothing at all** — the goalie branch of `contract_npv.py` writes `survival: 1.0` on every terminal row and its own comment records the missing gate as a known gap. A goaltender with three control years is valued as though he is certain to still be there. Pooled at a one-game bar: P(tendered) 0.909, corrected 0.788, n=99. Compounded that is 0.788 / 0.621 / 0.489 across three years against 1.0 / 1.0 / 1.0 today.
  - **Two sub-decisions already made by Thomas:** a single **pooled** goalie rate rather than four talent buckets (the goalie cells cannot support buckets — fringe n=5, regular n=8 — while pooled n=99 supports one number); and a **one-game bar** for materialisation rather than the 20-game bar the exit hazard uses, because the gate asks whether the control year happened at all and a surviving player who plays five games is overvalued through the projection instead. The bar matters enormously: at 20 games the bottom-bucket correction reads 29.5% instead of 12.2%, so **more than half of the naive correction is a threshold artifact**.
- **Future-pick discount premium — INVESTIGATED AND SHELVED with the draft model.** The pure pick-for-pick sample cannot identify it, and the reason is itself a finding. Sample: 119 pure pick trades, 56 cross-year, of which 39 are one-for-one and 35 of those are same-round swaps carrying almost no information, leaving 17 bundle trades. A single discount factor fitted to the bundles gives 0.486 (round-mean slot convention) or 0.510 (team-own-slot), but the **per-trade implied values run 0.015 to 0.689** and are ordered almost perfectly by how large the future sweetener is relative to the slot gap it buys. **The driver is a minimum-denomination floor:** clubs cannot trade cash, so the smallest unit of consideration is a late-round pick, which the curve prices near $0.81M. Any trade closing a gap smaller than that is a **corner solution rather than an equilibrium price**, and equality-based estimation applied to a corner is misspecified. Sweetener size does scale with the gap (Spearman 0.735), so clubs are pricing directionally and are floored, not confused. **Carried forward:** estimate the premium as **bounds** rather than a point, since each corner trade yields an inequality restriction; and a **repeat-sales design** over the 163 picks traded at two or more different horizons is the stronger identification, but it needs the other side of each trade priced and so belongs in Phase 4 (only 4 of the 163 have all legs inside pure-pick trades; 84 have at least one). Also found: **PuckPedia's `overall_position` is back-filled for future picks** — a 2020 third traded in June 2019 carries its realized slot 70, a number nobody knew on the day. It must never be read for an ex-ante price.

**D28 (locked 2026-09-13, Thomas) — a signed extension is part of the asset from its signing date.**

- **Rule.** A valuation of season t0 as of date d covers the contract being played in t0 plus the contract that starts the season after it ends, if that contract was signed on or before d, repeated down the chain. Extension seasons are priced as contract seasons (survival × projected value − real cap hit, discounted). The RFA terminal value attaches to the end of the chain, so a player extended into his UFA years carries none. Signing dates come from the PuckPedia contract export by `contract_id`; a contract with no signing date is never added. d defaults to July 1 of t0, the date the page comes into force, and may be any date through June 30 of t0+1; the engine refuses a date outside that window. Implemented once, in `skater_forward_projection.contract_chain()` / `check_as_of()`, and used by the skater projection, the terminal value and the goalie branch.
- **What it replaces.** An undocumented code-level exclusion: `project_contract()` kept only the active contract, a look-ahead guard from before signing dates were joined. That priced a counterfactual for any player already extended. Lane Hutson after 2025-10-13 carried $17.65M of RFA control value at qualifying-offer cost for years he had signed at $8.85M; under D28 the same page as of that date is −$14.19M.
- **Measured.** Back-test spine (each contract from its first 2018-2025 season): 0 of 2,981 contracts move. Panel pages valued as of July 1: 18 of 6,939 move (16 down, 2 up, net −$297.9M), every one carrying a newly included extension and none without. Few extensions are signed by July 1 of the season they follow, because the CBA only allows extending in a contract's final year, so most enter the dashboard as in-season variants dated to the signing.
- **Identification.** Gated strictly on the information date; no realized outcome enters. **Not gated:** the active contract's own signing date, so a deal signed in August for season t0 is on the t0 page from July 1 (flagged in STANDING_FLAGS).
- **For Phase 4.** Score each traded player at `npv(pid, t0, as_of=trade_date)`.

**D29-D32 (decided 2026-09-28, Thomas) — draft and prospect design, taken ahead of resuming so
the build starts without a decision round.** Not yet built unless stated.

- **D29 — the curve's bands are set by a structural-break test.** The bands were a code constant
  (`BUCKETS`, `draft_yield_curve.py` line 192), not part of D22-D27, so this is a build step, not
  a reopen. Design notes in `01_Draft_Model_Sequence.md` step 2: draft classes are the unit of
  evidence; the fitted levels must decrease; and any step curve still prices a trade-down inside
  one band at zero, so compare against a smooth decreasing fit on the same held-out classes
  before choosing.
- **D30 — a pick with no known number is priced at its original team's own slot in the last
  draft held before the trade.** Example: a team that picked 20th in 2025 and trades its 2026
  first gives up an assumed 20th. The team's first-round position is applied to every round
  (second round if it had no first; mid-round if neither). The original team is the first code
  in the NHL record's `teamPickHistory`. A number counts as known from three days before its
  draft, and only then is the export's `overall_position` read. Built: `slot_curve.py` v2.0.
  Open detail: in-season standings on the trade date as the alternative reading of "where the
  team is that day".
- **D31 — conditional picks are assumed to meet their conditions**, conveying as described in
  their conditional form. The export's condition flags are as of the export date and are not
  read. 161 pick rows carry condition text to hand-code.
- **D32 — the Elite Prospects pull is widened for the fitting sample:** 34 leagues (was 12), every
  one with era-varying NHLe factors and a regular route to the draft or the NHL at 16-22, from
  2006-07 (was 2010-11). Built: `ep_extract.py` v3.0; the draft pass has run (4,765 picks).
- **Not decided:** the future-pick premium (options in `01_Draft_Model_Sequence.md` step 3);
  the EP-to-NHL id bridge is a tested proposal (`ep_nhl_bridge.py`), not adopted.
- **Deferred:** the player-model choice (rebuilt skater model or the current chain) waits for
  the next supervisor meeting, alongside further tweaks and whether to pursue the
  player-comparables model or the regression approach.

---

## Change log (state files)

- **2026-09-23f (skater signing-date fix):** attach_forecasts reads contract state at the signing; check 42; leader under-predicts priced contracts' first seasons by 12 points; contract status only now wins dollars in 100% ($16k RMSE, $48k bias); recommendation reversed to adopt it, pending Thomas. Suite 42/42.

- **2026-09-23e (skater contract-data test):** matched test of the leader against four contract-input versions; visible contract status alone helps consistently but trivially (0.05% WAR RMSE, 91% in dollars); the period indicator does nothing for skaters; recommendation to keep the leader without contract inputs, pending Thomas.

- **2026-09-23d (goalie baseline adopted, branch frozen):** no contract inputs adopted for goalie participation; goalie chain rerun on it; branch frozen as a sensitivity (`Goalie_Branch_Baseline.md`). Suite 41/41.

- **2026-09-23c (goalie participation review closed):** step wording qualified; the review's no-contract-inputs dollar arm recorded (RMSE 6.931, bias -0.006, 32%); no contract inputs recommended as the provisional baseline, pending Thomas's confirmation.

- **2026-09-23b (period indicator separated):** five participation specifications scored; the observable definition's gain is its before/after-2018 period indicator (period only best on Brier), not contract information; no replacement improves contract-dollar squared error; attribution and 'noise dominates' withdrawn; CLAUDE.md rules added. Suite 41/41. State files and `sessions/2026-09-23.md`.

- **2026-09-23 (goalie participation over-confidence diagnosed):** the contract export is a snapshot (contracts ending 2018+), so early 'known'/'under contract' rows encode survival; candidate `contract_state="observable"` fixes the confident fifth (+0.096 -> +0.005), improves Brier and season WAR squared error (100%), cuts production's dollar bias by two thirds but leaves squared dollar error tied on one fixed line. Skater contract features flagged. Calibration wording corrected. Check 41. State files and `sessions/2026-09-23.md`.

- **2026-09-22i (goalie control-year review corrections):** One declared scoring currency (production's line; rate's as sensitivity), realised target asserted identical across forecasts: the forecasts are not separable on squared dollar error (rate 44-46%). Randomized-PIT calibration replaces naive coverage: "band too wide" withdrawn; production's contract distribution sits too high; floor outcomes under-predicted; conditional season band calibrated [CORRECTED 2026-09-23: "not detected as miscalibrated by the pooled tests"]; participation over-confident in its top fifth. Check 40; suite 40/40. State files and `sessions/2026-09-22.md` updated.

- **2026-09-22h (goalie control years):** `run_goalie_control_years.py` v1.0 on production (default) and rate (sensitivity); control value deciding as you go $1.07M / $1.16M on 21 contracts; term valuations scored against realised dollars on 133 ended terms (production point RMSE 6.859 lowest; rate simulated best on bias); goalie band over-covers. Fixed goalie replay dating (check 38) and the persistence fit's clip-after-search (check 39; skaters unchanged to 1.2e-8). Rate x share wording corrected. Suite 39/39. State files and `sessions/2026-09-22.md` updated.

- **2026-09-22g (goalie rate review repair):** `ConditionalSeason` shared by the scored arm and the price runner (8 contracts move, max 0.0076 WAR/season; conclusions unchanged); check 37 consumer parity on every page and horizon, mutation-tested; suite 37/37. Recorded: production's total is the default goalie season forecast with the rate decomposition as a sensitivity; squared error primary for expected-value forecasts with MAE and bias by horizon and role alongside; WAR accuracy is not dollar accuracy. State files and `sessions/2026-09-22.md` updated.

- **2026-09-22f (goalie rate forecast):** `run_goalie_rate.py` v1.0 (per-82 rate pooled by games, shrunk toward a norm; better rate forecast, 100%); production's season total stays the more accurate season forecast (MAE 1.432, RMSE 2.073) while the rate x share x participation decomposition is better calibrated (bias +0.030, role-third bias 0.079 vs 0.142); share model helps squared error with a real rate, still hurts MAE; `run_goalie_price_line.py` v2.3 adds the decomposed forecast as a sensitivity (level-only 0.008503 vs 0.008635, 68%; UFA ratio 0.81); check 36; suite 36/36. Forecast choice left open. Skater contract-data entry updated with the review's matched-configuration test. State files and `sessions/2026-09-22.md` updated.

- **2026-09-22d (goalie participation review repaired):** Singular participation designs fixed (`participation_model.py` v1.5, deterministic rank rule), explaining the cross-machine discrepancy (corrected goalie Brier 0.2056, WAR error 1.432); goalie price runner dates contract state at the signing (v2.2; 95/205 contracts move, first-season calibration gap recorded; ratio 0.79); Phase 2 "contract data hurts" withdrawn after re-measurement (`run_contract_ablation.py` v1.0); bias inference corrected; checks 34 rewritten and 35 added, mutation-tested; suite 35/35. All four state files and `sessions/2026-09-22.md` updated. No locked decision changed.

- **2026-09-14d (rebuild plan, Fable version, and two diagnostics):** Added `40_DOCS/model_evidence/Player_Model_Rebuild_Plan_Fable.md` (six phases, acceptance tests, six decisions required, what stays; proposal only) and two test scripts: `signing_date_audit.py` v1.0 (30% of the locked rate sample signed before its trailing seasons were complete, 58% at 3+ WAR; closes the 09-14b "quantify" item) and `component_persistence_test.py` v1.0 (shooting 49% of WAR/82 covariance at r 0.35; component-wise rolling anchor −7.0/−8.1/−8.9% MAE at horizons 0/1/2). STANDING_FLAGS, WORK_QUEUE, PROJECT_STATE inventory, MANIFEST updated. No production change, no locked decision opened. `sessions/2026-09-14d.md`.

- **2026-09-14b (second pass, term allowed):** `market_line_search.py` v1.0, `pipeline_experiment.py` v1.1 + `pipeline_experiment2.py`, `games_line_experiment.py` v1.1 (all test only). Held-out cap-hit error: best term-free line −19%, best with term −39%. Age in the starting-point pull-back (LB3A) keeps the tilt at zero and is near NPV-neutral with the hazard fix. Term in the value line adds $3.3-4.1B of NPV and leaves stars near production values with the tilt gone. The first-pass claim that term cannot enter a value line is withdrawn: it is a framing decision for the back-test. No locked decision changed. `40_DOCS/model_evidence/Pipeline_Experiment.md`, second-pass section; `sessions/2026-09-14.md`.

- **2026-09-14 (whole-chain sweep):** Added and ran `pipeline_experiment.py`, `market_line_experiment.py`, `games_line_experiment.py` (all v1.0, test only, production hashes unchanged). Rolling starting-point pull-back removes the level tilt on 2020-25 pages (bias +3.5% → −2.9%, 3+ +24% → −4%); exit hazard found to be estimated on all seasons rather than contracted ones (10.6% vs 5.3%/yr) and over-predicting exits; L+H recommended as the package, moving net NPV −$645M. Market line not tilted by level; games share carries its own price; games-aware value line logged as a D6-D9 design question; contract length as a Phase 4 mispricing candidate. No locked decision changed. Report `40_DOCS/model_evidence/Pipeline_Experiment.md`; see `sessions/2026-09-14.md`.

- **2026-09-13b (starting-point and market-line fix test):** Added and ran `anchor_shrink_test.py` v1.1 (test only, production unchanged). Pulling the starting point back (2009-2017 calibration) cut WAR error 4.6% and dollar error 1.4%-1.8%, removed the tilt, but overshot 3+ players (+$0.98M to -$0.84M per season); era and contract-start selection explain it. Refitting the market line on pulled-back WAR gave identical prices and no out-of-sample gain; with the pull-back it returns production NPVs. Star over-valuation holds only when realized wins are priced at today's line. STANDING_FLAGS and WORK_QUEUE updated with the currency decision. No locked decision changed. Report `40_DOCS/model_evidence/Anchor_Shrink_Test.md`.

- **2026-09-14c (`90_ARCHIVE` untracked; `size_bytes` given a platform-independent definition):** Cleared the two items the 2026-09-14b entry left open. (1) `90_ARCHIVE/2026-09-12/00_Immediate_Work.md` untracked with `git rm --cached`; the file stays on disk and `git check-ignore` confirms `.gitignore:22` now covers it, so the repository matches the stated intent that `90_ARCHIVE/` is not committed. (2) **The size column was worse than 14b recorded, and predates this session by weeks.** Measured across the git rows: 52 carried CRLF sizes, 34 carried LF, and 3 matched neither. The LF population was not the rows written on 2026-09-14; sessions 2026-09-09b through 2026-09-13b and five `20_CODE` scripts (`aging_bandwidth_test.py`, `aging_comp_limit_test.py`, `anchor_shrink_test.py`, `npv_realized_by_tier.py`, `player_dashboard.py`) were already LF, so earlier cloud sessions had been writing LF sizes since at least 2026-09-09 and the column has been self-inconsistent that whole time. Two of the three odd rows were introduced in 14b: refreshing hashes without sizes left `AGENTS.md` and `sessions/2026-09-09.md` with a current hash beside a stale size (6,953 recorded against 22,662 actual). Hash-only was right for rows whose hash matched and wrong for rows whose hash had drifted. **Fixed the definition rather than the rows: `size_bytes` on `channel = git` rows is now the git blob size**, reproducible anywhere with `git cat-file -s <blob>` and equal to the LF byte count, verified against `stat` on three files before applying. It ties the column to the same object the hash column identifies and removes the writing machine's platform from the picture. 57 rows changed (52 down from CRLF, 5 up from stale), 47 already correct, and the 32 `dropbox` and `local` rows left alone because those files do not travel through git. The convention is now written into PROJECT_STATE's MANIFEST.csv section with the worked example, so a future session does not reintroduce a `stat`-based size; size stays a staleness signal rather than an integrity check. No code, model, or decision change.

- **2026-09-14b (MANIFEST.csv reconciled; a lost `.docx` extension restored):** Thomas asked for the two manifest problems flagged in the 2026-09-14 entry to be fixed. Audited the file against `git ls-files` instead of fixing the two by hand, which found more. Scope comes from PROJECT_STATE's MANIFEST.csv section: every git-tracked file under `20_CODE`, `00_STATE`, `10_SOURCE`, and `40_DOCS`, plus the `30_OUTPUT` working set and the game-log DB, so repo-root files and `90_ARCHIVE` are out of scope and account for 11 of 26 apparent gaps. **In scope: 9 stale rows, 15 missing rows, 5 drifted hashes.** Stale were the retired `00_Immediate_Work.md`, four top-level `Doc_N` explainers, `Docs_3_4_5_Review_Notes.md`, and the four `Supervisor_Drafts/Doc_N` copies superseded by the human-titled documents. Missing were 9 session files (2026-09-09b through 2026-09-12), `Design Questions.txt`, the four human-titled `Supervisor_Drafts` documents, and `Doc_3_Player_Pillar_II_2.docx`. Result 131 rows to 137, re-audited clean on stale rows, in-scope gaps, hash mismatches, duplicate paths, and field counts. **One real defect rather than bookkeeping: `40_DOCS/Doc_3_Player_Pillar_II_2` had lost its `.docx` extension.** `sessions/2026-09-11c.md` records it as `Doc_3_Player_Pillar_II_2.docx`, `file` reports Microsoft Word 2007+, and it opens as a valid zip; it entered the repository unextensioned in the 2026-09-13 19:54 sync commit. Restored with `git mv` as a repair, the no-rename rule covering `20_CODE` and `30_OUTPUT` where names are load-bearing in code. **A near-miss worth recording, because it is the project's own size-is-not-an-integrity-check rule firing in practice:** the first pass refreshed 56 rows, since `size_bytes` disagrees with disk on most text files while the hashes match. The recorded sizes were taken on a CRLF machine and this container is LF, so `contract_npv.py` reads 42,810 bytes in the manifest against 42,026 here on an identical blob, and writing the LF sizes would have made each row mismatch on Thomas's machine. Redone on hash only with recorded sizes untouched. **Also corrected an earlier edit from the same day:** the six rows created in the 2026-09-14 entry were set `verified_locally=no`, but the protocol defines that field for `channel = git` rows as yes whenever the working tree is clean, since git is the audit for those rows; set to yes. The MANIFEST.csv self-row's note now states that the hash column cannot be self-referential and is not audited. **Left for Thomas, both judgment calls:** `90_ARCHIVE/` is gitignored yet `90_ARCHIVE/2026-09-12/00_Immediate_Work.md` is tracked, because an ignore rule does not untrack a committed file, and `git rm --cached` would drop it from a fresh clone; and `size_bytes` is now mixed-platform, harmless under a protocol that does not audit on size but no longer comparable row to row. No code, model, or decision change.

- **2026-09-14 (cap inflation in the NPV; a new g/rho confound; discount-heterogeneity sequence):** Question-and-answer session, no code run and no model change (cloud container, no `.env`, empty `30_OUTPUT/`; every figure read from `20_CODE/` or computed analytically inline). Confirmed from the code that the model does hold value in cap-share terms against a flat nominal cap hit: `cap_path()` grows the ceiling at `CAP_GROWTH` (`skater_forward_projection.py` 381-386), value prices off it at line 727, cost is the per-season cap hit (line 523, not assumed flat), and `contract_npv.py` discounts at the same constant (197, 426). **Corrected two premises.** (1) The discount rate does not erode the benefit of term: g cancels on the value side (D24) and the surviving `cost / (1+g)^k` IS the declining cap share, so there is no pure time discount in cap-share space and term is rewarded monotonically (+$0.23M / +$1.37M / +$6.16M at two, four, and eight years, g=3%, survival and aging aside). The only brakes are the exit hazard and the aging curve. (2) Long term does not lower AAV in this sample: `term_premium_test.py` carries `c_len = 0.00859642`, or +$0.82M of annual cap hit per extra year, so long deals show negative NPV because clubs pay a term premium Stage 2 found buys no production, not because discounting penalises length. **NEW STANDING FLAG, and the substantive output of the session: g and a recovered discount rate are not separately identified.** Because the cost-erosion channel runs at exactly g, the same eight-year deal carries +$6.16M at g=3%, +$9.71M at 5%, and +$13.77M at 7.6%, against realized ceiling growth of 7.6%/yr from 2023-24 to 2026-27. Two consequences: the 3% path compresses the reward for length, which is the channel the long-contract negative-NPV finding runs through, making part of that finding a candidate g artifact that Stage 2 did not test; and under-crediting far-dated cap relief is indistinguishable from clubs over-discounting the future, so any recovery of club or era rates must sweep g. The existing published-ceiling flag records the same constant from the level side; this is the term-gradient side. **New sequence document `04_Discount_Heterogeneity_Sequence.md`**, in response to Thomas's question about recovering rate differences by era or build timeline. Key conclusions: the sequencing inverts, since identifying variation is in the 654 of 946 pick trades (69.1%) and not the 205 clean player-only ones, so this is gated on Phase 3 in full; the shelved pure-pick finding killed a level, not a difference, because a corner solution still yields an inequality and common censoring differences out (bounds, not points, as that item already recorded, with Spearman 0.735 the evidence the bounds will bind); club-specific rates are out of scope at roughly 59 trade-sides per club against a modelled dependent variable, though era effects and a club-state covariate are estimable; the covariate must be points percentage and games remaining at the trade date, reconstructible from the `games` table (11,870 games 2017-18 to 2025-26) and never final standing; the bargaining restriction must be chosen in writing first, since one price carries two rates; and the long-horizon projection needs a Game Value check at k=4..8 before any figure is quoted, because `_proj_sd_war` holds the k=3 spread flat beyond k=3 and the 2026-09-13b star over-projection is a horizon-correlated bias in exactly that population. D11, D15, and D17 untouched and still locked. Updated: STANDING_FLAGS (new entry at the top), WORK_QUEUE (Phase 2 second arm on the power-analysis re-run, new Phase 4 item 4e), MANIFEST row, `sessions/2026-09-14.md`. Open: the g sweep at {3%, 5%, 7.6%} on the spine, which needs a machine with the paths.


- **2026-09-13b (realized-vs-projected NPV by tier):** Added and ran `npv_realized_by_tier.py` v1.0 (diagnostic, production unchanged). Priced contract value (survival x projected value) against realized value on every played contract season, 2,591 skater contracts. No overall bias; monotone tilt by valuation-date level, from -$0.32M per season below 0 WAR to +$0.98M (13.9%) at 3+ and +$1.49M (20.9%) for sustained stars; robust to dropping Gaudreau 2022. In-sample, contract part only. STANDING_FLAGS 09-13b entry rewritten (value side, not the salary regression). No locked decision changed. See `sessions/2026-09-13b.md`.

- **2026-09-13b (aging comparables-limit test):** Added and ran `aging_comp_limit_test.py` v1.0 (test only, production hashes unchanged, production rule reproduced to 1e-10). Audit on real ages: effective comparables ~92% of the pool, pooled weight ~5% for every tier. Held-out, 14 rules: top 50 comparables with the pooled weight kept beat production in all four all-player comparisons (-0.32% to -0.83%) and in 3+ WAR/82 season totals (-1.3% to -2.1%); pooled weight off alone, no effect; limited blends without it, worse; evidence-weighted lambda and no shrinkage, worse. 3+ players are over-projected in season totals by +0.46 to +0.62 WAR per season, mostly from the unshrunk valuation anchor. Gustafsson collision traced to the standalone name-cleaner fallback, not production. No locked decision changed. Report `40_DOCS/model_evidence/Aging_Comparable_Limit_Test.md`; see `sessions/2026-09-13b.md`.

- **2026-09-13 (D28 extensions, 2026-27 page, aging-curve audit):** Three design questions answered from the code. New locked decision D28: signed extensions count from their signing date (contract chain gated on PuckPedia signing dates; RFA terminal value at the chain's end). 2026-27 page activated ($104.0M ceiling, reads 2025-26). One-season-left `flat_no_curve` label fixed (1,765 of 1,976 such pages; value-neutral). Verified end to end: back-test spine 0 of 2,981 moved; panel 18 of 6,939 pages moved, all extension pages; dashboard 700 in-season variants, all guards pass. Aging-curve coverage audit written to `40_DOCS/model_evidence/Aging_Curve_Coverage_Audit.md`. New STANDING_FLAGS: audit findings, D11 vs the published cap schedule (with the post-escrow growth figures), active contract not gated, 2026-27 page on the May export, in-season production at trade dates. Scripts: `skater_forward_projection.py` v1.3, `rfa_terminal_value.py` v1.3, `contract_npv.py` v1.4, `contract_npv_panel.py` v1.1, `player_dashboard.py` v1.1. See `sessions/2026-09-13.md`.

- **2026-09-14 (elite players and the aging curve's comparable weighting):** Two questions from Thomas — whether the position-and-age average lets too little player-specific performance into the curve, and whether the fixed pooled weight of ten structurally deflates elite players because they have fewer comparables. Answered from `aging_curve.py` and a new read-only audit, not from the explainers. **The pooled weight is a level-blind red herring:** it is worth 4-5% of the estimate at every level band and elite players' similarity-weight sums are not deflated. **The real lever is the bandwidth:** `h` is the median pairwise distance of the whole cloud, so the kernel barely selects — measured retention slope 0.193 (F) / 0.167 (D), 0.180 / 0.151 after pooling, meaning the anchor keeps 0.631 of a forward's deviation and removing `SHRINK_K` entirely could buy 0.637. For a median elite target at 3.73 WAR/82 the comparable estimate lands at 1.58, 7% of the weight comes from genuinely similar players, and the Kish effective comparable count is 369 against a pool of 460. **Third finding, the one that reaches dollars:** the shrinkage does not cancel out of `ratio_path()` — it shrinks the ratio's denominator while the numerator's absolute age deltas stay level-blind, steepening the projected percentage decline for the players shrunk most, over long terms. Net direction is not established, which is what the new test measures. Two scripts added (`aging_comp_weight_audit.py`, `aging_elite_shrinkage_test.py`), **neither yet run on real data** — this session had no PuckPedia birthdate export, so the age cells were synthetic; only the bandwidth and the kernel-geometry results transfer. Two defects found by running rather than reading: `SHRINK_K = 0` returns NaN (it is also a divide-by-zero guard on cells where no comparable has an observed value), and a hash-keying assumption that `OUTPUT_DIR` sits inside the repo, which `aging_bandwidth_test.py` still carries. **No production constant changed; `LAMBDA`, `SHRINK_K` and the bandwidth rule stay locked and D1-D27 are not reopened.** Two new STANDING_FLAGS, including a correction owed to `40_DOCS/Supervisor_Drafts/Data, Production, and Aging.docx`, whose worked examples put the pooled share at a third to two-thirds against a measured 4-5% and pointed the question at the wrong lever. See `sessions/2026-09-14.md`.


- **2026-09-12 (retire `00_Immediate_Work.md`):** A separate Claude session, asked "what's next," answered from `00_STATE/00_Immediate_Work.md` — a file dated 2026-07-29 that predates the 2026-09-09 v3.2 restructure and was never folded into the four canonical files. Its answer was wrong (cited "nineteen explainer documents" still to write; the explainer set was shipped and consolidated to four on 2026-09-09) and re-surfaced items already closed (the goalie cascade-gap rows, the Stage 2-5 verification gap). Checked every section against `WORK_QUEUE.md`, `STANDING_FLAGS.md`, and `01_Draft_Model_Sequence.md`: all but one item were already duplicated or superseded there. The one gap — no data path yet for the NTC/NMC clause friction-cost discount — added to `STANDING_FLAGS.md`'s Important open questions. File archived to `90_ARCHIVE/2026-09-12/00_Immediate_Work.md` under its original name, per the file-management protocol. Also fixed one stale trailing sentence in `PROJECT_STATE.md`'s current-skater-rate entry that still said "not yet locally re-run/confirmed" after the 2026-09-09 verification closed it. No model, code, or locked-decision change. See `sessions/2026-09-12.md`.

- **2026-09-10 (target-specific aging yardstick experiment):** Added and ran `aging_bandwidth_test.py` v1.0, comparing the shared scale with the median target-to-eligible-comparable distance under five whole-career folds and historical training windows. Target-specific mean absolute errors rose about 0.10%-0.18% across WAR/82 and matched-sample season-total outcomes. Small differences; retain production unchanged, with no claim of global optimality. Report and protocol explain survivor conditioning, reconstructed-data exposure, fixed existing settings, and bootstrap limits. Discovered Erik Gustafsson / Erik Gustafsson 88 collision; test-only equal exclusion, production identity follow-up logged. Source/production hashes and paired-forecast guards pass. See `sessions/2026-09-10c.md` and `40_DOCS/Aging_Yardstick_Comparison.md`.

- **2026-09-10 (second Doc 2 annotations):** Left the similarity-weight paragraph for the user's own rewrite and provided its explanation in chat. Edited comments 2-6: removed salary-equation detour, identified chosen projection safeguards, added negative-baseline math, and explained raw versus jointly fitted age/quality exit rates with the 0/40 -> 1.2% example. Text/core schema checked, visual renderer unavailable. No model changes. See `sessions/2026-09-10b.md`.

- **2026-09-10 (aging-section comment pass):** Rewrote Section 3 of the supervisor Doc 2 against four user annotations, using the user's edited Downloads copy as the source. Explained similarity and pooled weights, individual year-to-year changes, prior-season routing, and the conversion of the aging path into season-total production with one consistent worked example. Preserved all user-edited content outside the section. Code mechanics and arithmetic checked; XML/schema checks pass; bundled Word renderer still unavailable. Added the editorial rule to AGENTS and updated inventory/status. No model changes. See `sessions/2026-09-10.md`.

- **2026-09-09 (supervisor-detail correction):** User rejected the previous degree of compression in Docs 2-5. Added a standing AGENTS rule to preserve full explanations and supporting evidence during voice edits. Created fuller review copies in `40_DOCS/Supervisor_Drafts/` (2,527 / 2,727 / 2,661 / 2,298 words), retaining earlier factual corrections and restoring methods, evidence, examples, and open tests. Rechecked restored figures against outputs and historical records; distinguished historical diagnostics from current estimates. Flagged a qualifying-offer timing mismatch against the official 2025 MOU (September 16, 2026 effective date versus the code's summer-2026 switch). No model changes. XML/schema and text checks pass; Word rendering unavailable. See `sessions/2026-09-09g.md`.

- **2026-09-09 (Docs 2-5 editorial/code audit):** Rewrote all four remaining explainers at the user's request after updating to PR #9. Cut combined text from 11,308 to 5,160 words; preserved the implementing mechanics, current pricing constants, and material limitations. Corrected aging self-exclusion, survivor/exit interpretation, qualifying-offer cost claims, draft build status and omitted-surplus bias, and ratio cancellation/null claims. Recorded the draft cameo cost/value asymmetry and unequal uncertainty-floor treatment across components as review items, not model changes. Archived prior files under original names; all four new DOCX pass ZIP/XML, paragraph comparison, and core WordprocessingML schema checks. Visual rendering unavailable (missing bundled soffice). Updated document status, flags, manifest, and `sessions/2026-09-09f.md`. No code, model outputs, or locked decisions changed.

- **2026-09-09 Doc 1 voice pass:** Restored the MoneyPuck reference with explicit comparison limits and the win-units explanation, simplified remaining formal prose, and replaced en dashes with hyphens. Draft now 1370 words; text/package integrity checked, visual QA unavailable. No other explainer or model code changed. See `sessions/2026-09-09e.md`.


- **2026-09-09 new Doc 1 draft:** Incorporated the user-provided editorial feedback into the circularity explainer (1,295 words). Restored the expected-goals versus scoreboard explanation, retained the verified mechanics and defensive caveat, and removed rejected jargon and citation instructions. Previous local draft archived. Formatting/package parts preserved; text/XML checks passed, schema/page-render tooling unavailable. Updated manifest, document status, and AGENTS editorial rules. No model change; see `sessions/2026-09-09d.md`.


- **2026-09-09 repository review:** Added `40_DOCS/Repository_Review_and_Doc_1_Edits.md` and `sessions/2026-09-09c.md`. Recorded two source-code findings (Rule B position mismatch; target inclusion through aging globals), a proposed review of the surplus-ratio statistic/null, and narrower Game Value validation language in STANDING_FLAGS and WORK_QUEUE. Added report to inventory/manifest. No locked decision, production code, or open user document changed. Findings distinguish confirmed mechanisms from unmeasured aggregate effects.


- **2026-09-09 editorial session:** Edited the supplied Circularity and Game Value explainer into `40_DOCS/Doc_1_Circularity_and_Game_Value.docx` (1,762 to 1,231 words). Added draft availability to the project inventory and work queue and registered the artifact in MANIFEST. Clarified validation limits and corrected the unrun-extension attribution to the separate contract-length test. No model decisions or results changed. DOCX structure verified; visual QA unavailable because the renderer is missing. Details: `sessions/2026-09-09b.md`.


<!-- Was 'Change log (this file)' in PROJECT_STATE.md; now covers all four state files
     (PROJECT_STATE.md, WORK_QUEUE.md, DECISIONS.md, STANDING_FLAGS.md) and the sessions/ log. -->

- **v3.6 (2026-09-09): correction — the explainer documents named Karl and referenced the meeting directly.** Docs 1, 2, and 5 (drafted this session, see the v3.5 entry below) each contained a passage naming Karl or "the August 28 meeting" as the reason the document existed — wrong for documents that are themselves being sent to him. Fixed by rewriting the three passages (Doc 1's opening paragraph, one Doc 2 open-item note, Doc 5's opening line) to state the same substance without addressing the reader or citing the meeting, then sweeping all five documents for the same pattern (`karl`, `meeting`, `thomas`, `supervisor`, `raised`, `feedback`) and finding nothing further. Docs 1, 2, 3, and 5 regenerated and re-validated (Doc 3 needed no text change; Doc 4 was already clean and untouched). New standing rule added to `CLAUDE.md`: reader-facing documents must not address their own reader or frame themselves as a response to specific feedback — session logs and meeting notes are source material for facts, not for framing.

- **v3.12 (2026-09-09): full claim audit of Docs 2-5 against code and the locked record; ten corrections.** Prompted by two catches in a competing draft of Doc 1 (an xG in-sample exposure and the GV-adj 5v5-only structure), Thomas asked for everything in Docs 2-5 to be checked. **A new failure mode surfaced: for three items the script docstring is the stale source and the state file carries the corrected measurement, the reverse of the v3.11 lesson.** (1) `WAR_with_age.csv` ID pollution is **23 identifiers / 217 rows / 47 players**, measured directly on the file; `draft_pick_linkage.py`'s docstring still says 33, and STANDING_FLAGS explicitly records 33/322/69 as the review's uncorrected figure. Doc 2 fixed. (2) Doc 3 said the k-1 hazard correction moved "925 of 2,981 contracts" — the measurement was taken against the 2,909 then priced, and 31.8% only reconciles with 2,909; I had silently re-based a historical measurement onto the current sweep count. Fixed. (3) The ratio-floor diagnosis count is recorded two ways, 75 rows / 48 contracts / worst −3.07 in `skater_forward_projection.py` against 67 / 39 / −2.86 in PROJECT_STATE's item 1.3 row, with both agreeing on the effect (41 contracts, all upward, +$8.4M). Doc 2 now carries the agreed effect and drops the disputed count. **Unresolved: which diagnosis count is correct.** **Five figures were asserted in Doc 3 with no traceable source in either the code or the locked record** — McFadden pseudo-R² 0.129, uncensored squared correlation 0.433, defence slope z=2.41 / p=0.016, $496,000 of residual positional error, and $582.58M of league-minimum floor value. All five entered through the Explainer_Document_Plan outline and none appears in `20_CODE/` or `00_STATE/`. Removed and replaced with sourced equivalents: the Tobit's residual scale sigma=0.02276380 (PROJECT_STATE), the position split resting on a 0.287% defence premium against a 2.123% base slope, and the floor measurement from `uncertainty_correction_v2.py` (bite moving from about −0.53 to −0.24 projected wins, floor-bound Layer 1 rows 379/5.5% to 1,055/15.3%). Also added, all sourced: the four calibrated qualify rates (100.0% star on n=22, 93.2% regular on 190, 79.3% fringe on 595, 67.3% below-replacement on 1,463), the over-correction check made tier-specific (91.6% vs 79.3% fringe; 79.6% vs 67.3% below-replacement), and the 614-walk-away denominator. **Doc 5 gained two exposures the record says to state and the documents did not:** the Game Value shot model is tested on two held-out seasons then refitted on all regular-season data, so the team-season agreement is within-sample rather than a test on unseen games; and the trailing-only rule makes the model structurally late on breakout players (Hutson at $4.82M off a 1.67-win rookie season), which DECISIONS v2.8 flags as a property to state in limitations. Star scarcity added with names (94% of ≥3.5-win contracts signed own-club, Panarin 2019 and Gaudreau 2022 the only open-market pair). **Clean:** no document describes mid-season allocation as applied; Doc 4 correctly states 153 trades still need it. Doc 1 left untouched per instruction.

- **v3.11 (2026-09-09): Docs 2-5 rewritten against the source code, after the Doc 1 correction showed the whole set was written from summaries.** Thomas, on learning Doc 1's Game Value section had the mechanism wrong: "You didn't check the code before writing anything?" Correct. The first pass of all five documents was written from `00_STATE/`, the Status Report, and the plan's own outline bullets, none of which are the implementation. Read `skater_value_engine.py`, `aging_curve.py`, `skater_forward_projection.py`, `exit_hazard.py`, `rfa_terminal_value.py`, `contract_npv.py`, `goalie_value_engine.py`, `draft_yield_curve.py`, `draft_pick_linkage.py`, and `aging_split_sample.py`, and rewrote Docs 2-5 from them. **Four factual errors found, two of them serious.** (1) Doc 2 described the missing lower guard rail on the projection multiplier as "known and unfixed" — `RATIO_FLOOR = 0.0` was added in `skater_forward_projection.py` v1.2; the item is closed, and the document was presenting a fixed defect as a live one. (2) Doc 2 attributed the aging curve's 15%/18% error reduction to a flat-projection baseline; the code's own validation table shows those figures are against the previous global-by-position curve (1.048/1.264 → 0.898/1.034), while persistence is 1.055/1.364. (3) Doc 4 reported 10,000 bootstrap resamples per pick bucket; `boot_se` runs B=2000. (4) Doc 2 described the exit hazard as observed cell means; v1.2 replaced the twenty cell means with an eight-parameter additive logistic fit after two cells read exactly 0.0%. **Substantive mechanics the documents had simply omitted:** survival multiplies value but never cost (D16(i)), with the cap hit surviving the player's exit; control years carry the D14(c) qualify-gate chain *instead of* the exit hazard, since applying both would double-count; the D13 truncation rule (rights vanish at the first negative-surplus control year); the projection anchor is the trailing 60/40 *raw* figure with the aging curve contributing only its ratio path, not a mean-reverted level walked forward; the qualifying-offer bands and the 120%-of-cap-hit anti-front-loading rule; the goaltender rate constants (1.398% + 1.097%/win, league-average target 2.19) and the flat-carry and stale-anchor fixes behind them; the draft curve's discounting mesh (3% growth against 3% discount cancels exactly, so the curve's primitive is a plain cap-share sum); the ELC signing-age schedule and the Kaprizov-over-McDavid spot check that produced it; the slotted-maximum cost convention and its conservative direction; and the five-status, five-guard pick linkage. Doc 5's bias register was corrected accordingly: the guard-rail entry removed as fixed, entries added for the ELC cost conventions and for survival-on-value-only. New standing rule in `CLAUDE.md`: documents explaining a mechanism are written from the script that implements it, and run outputs are cited from the locked decision record as such.

- **v3.10 (2026-09-09): Doc 1's "What Game Value is" section rewritten from the actual game-level scripts, not from memory.** Thomas's follow-up: "It just says 'we take data and make number.'" Correct diagnosis — the prior draft described Game Value as splitting credit for actual goals scored, when the real pipeline (read directly from `xg_model.py`, `score_state.py`, and `metric_assembly.py` in `20_CODE/` rather than relying on prior summaries) builds it from expected goals: a logistic regression scores every unblocked shot's probability of becoming a goal from its distance, angle, type, and manpower situation; that value is adjusted for score state (trailing teams generate cheaper volume, leading teams pricier volume); the adjusted value is split equally among the on-ice skaters, positive for the shooting team and negative for the defending team; penalties are layered on at the league's own estimated net goal value of a power play. This is a real correction, not a rewording: it also fixes the earlier explanation of why the season-level 58.3% check isn't circular. The real reason is that the metric prices shot quality (expected goals), not actual goals, so checking a team's summed Game Value against its actual realized goal differential is a genuine external test — not, as the previous draft said, that the score-state weights "might be estimated wrong." Also corrected the mid-season allocation section's description of what Game Value is built from (shot quality and penalties, not "goals for and against") to match. Regenerated and validated (passed). Word count 1,484 → 1,769. Scoped to Doc 1 only, per Thomas's standing instruction this round.

- **v3.9 (2026-09-09): Doc 1 revised again after a second line-edit and comment pass — substantive gaps this time, not style.** Thomas's eight comments on this round were mostly comprehension complaints rather than voice complaints: "Except it barely talks about this at all" on the intro's claim to explain the conversion rate (the rate is built in the pricing document, not here — fixed by scoping the intro's claim correctly and adding an explicit pointer); "How do you get the projected win total?" / "What is 'projection' in this sentence?" / "Using what? WAR? Trailing? This is so non-specific" / "You mean his contract? From the regression?" / "You still do not explain this!" — five separate comments all circling the same real gap, that "trailing production" and "projected production" were used throughout without ever being defined. Fixed with one new paragraph in "The problem" section defining both terms once. A substantive comment on Game Value's own explanation ("if Game Value is using data from goals what is it measuring and how do you measure how well it tracks season long goal differential?") exposed that the document had dropped "goals for and against" down to just "goals scored" in an earlier edit pass, and never explained why the 58.3% team-season goal-differential check isn't circular given Game Value's own accounting identity holds exactly by construction. Fixed by restoring "for and against" and adding a paragraph distinguishing the accounting-identity check (a bookkeeping check, trivial by construction) from the season-aggregate regression against real goal differential (a genuine outside test of the estimated strength/score-state weights, not guaranteed to hold). A fourth comment ("why don't we just split WAR allocation by point totals?") asked a real design question the document never answered — added an explanation of why points would misallocate mid-season value that Game Value's broader on-ice construction does not. **Second, separate finding: the "Open and untested" section was deleted again, with no comment, for the second edit pass in a row.** Treated this time as confirmed intent rather than re-asked: removed the section, folded its remaining live content (the forward/defence range, the unrun robustness leg) into the flowing prose of "The circularity check," where it now reads as part of the explanation rather than a quarantined caveat list. This has not been applied to the plan's Coverage Rule or to Docs 2-5 yet — Thomas asked to focus on Doc 1 only this round. Regenerated and validated against the OOXML schema (passed). Word count 1,219 → 1,484 (net growth, not reduction, since this pass added real explanatory content rather than trimming AI tells).

- **v3.8 (2026-09-09): the Doc 1 edit patterns applied to Docs 2-5.** Same treatment across all four: cut preview/roadmap sentences (doc intros trimmed from listy previews to one plain line), cut redundant closing-summary sentences, cut meta-instructions about how a finding "should be cited" or "stated explicitly" elsewhere, cut the one instance of self-congratulatory rhetoric about the document's own honesty ("stating it that way is a stronger defence than..."), moved "Deliberately excluded" to a plain "does not allow for" construction (cutting the intensifier), and — the single largest mechanical change — replaced every `(Doc N, §X.Y)` bracket citation across all four documents (roughly 25 instances, concentrated in Doc 5) with a plain in-prose reference ("described in the pricing document," "covered in the identification document"). Doc 5's "Bacon's own" bias-register closing sentence and Doc 4/Doc 3's citation-instruction sentences ("should be attributed as practitioner estimate") were rewritten as plain statements of fact rather than instructions to a future writer. Word counts: Doc 2 2,340 → 2,234, Doc 3 1,828 → 1,723, Doc 4 2,803 → 2,741, Doc 5 1,857 → 1,691. Both open questions from the v3.7 entry resolved the same way as Doc 1: the "Open and untested" section kept in every document (written plainly), the cut pre-registration-style content stayed cut to match the demonstrated pattern rather than restored. All four documents regenerated via docx-js and re-validated against the OOXML schema (all passed).

- **v3.7 (2026-09-09): Doc 1 rewritten after Thomas's line edit and comment pass on `Doc_1_Circularity_and_Game_Value.docx`.** Thomas deleted a set of sentences and left eleven comments identifying AI-generated writing patterns beyond the earlier addressed-to-Karl issue: preview/roadmap sentences that announce what's coming rather than just saying it; closing-summary sentences that restate a paragraph's own numbers without adding information; internal project-tracking language (severity ratings, resolution dates) leaking into reader-facing prose; meta-instructions about how to cite a finding elsewhere; abstract, personifying sentences making a rhetorical "the honest claim is X, not Y" move rather than stating the fact plainly; and dense jargon-stuffed parentheticals (RAPM, strength/score state, convergent validity) left unexplained. Rewrote Doc 1 in full applying these patterns: cut all of the above, unpacked every flagged jargon term into its own plain sentence, retitled two section headings from process-description to reader-facing framing ("The replacement test, and why it failed" → "Why use Bacon's WAR over Game Value?"), merged the "Game Value's three jobs" preview-list section into "Mid-season allocation" since two of the three "jobs" were fully covered in a later section anyway. Two open questions flagged to Thomas rather than resolved unilaterally: whether the "Open and untested" section (required by the plan's own Coverage Rule) should be kept across all five documents given he deleted it from this draft with no comment, and whether a full paragraph on pre-registration (no pass/fail threshold set in advance) should stay cut given it is direct identification-rigor content. Not yet applied to Docs 2-5 pending his answer on scope.

- **v3.5 (2026-09-09): all five explainer documents drafted and placed in `40_DOCS/`.** `Doc_1_Circularity_and_Game_Value.docx`, `Doc_2_Player_Pillar_I.docx`, `Doc_3_Player_Pillar_II.docx`, `Doc_4_Drafting_Prospects_Unbuilt.docx`, `Doc_5_Cross_Cutting.docx`, per the five-document structure locked in the v3.4 entry below. Drafted with the `thomas-voice-humanizer` skill applied during writing rather than as a cleanup pass: Thomas's verified sentence-level patterns (each over every, no em dashes, intensifiers and filler cut, "X, which is Y" for definitions) plus the general AI-tell checklist, checked line by line against both before finalizing each document. Content sourced from `Explainer_Document_Plan.docx`'s own "Must cover" / "Open / untested" bullets, cross-checked against `PROJECT_STATE.md`, `DECISIONS.md`, and `STANDING_FLAGS.md` for current figures, and drawing directly on `Project_Status_Report_July_2026_UPDATED.docx` where it already covered the same ground in Thomas's own edited prose. Two stale-figure corrections made during drafting rather than carried forward from the Status Report: contract counts (2,909 → 2,981, goalie count 318 → 390, per the v3.1 verification entry) and the RFA selection-bias figures (the Status Report's pre-fix "614 walks of 1,231 decisions" is kept as historical context for why calibration was needed; the Stage 4-corrected "1,039 of 2,270 decisions dropped, true rate 27.0%" is presented as the current figure). Each document validated against the OOXML schema (all passed) — soffice cannot render a PDF preview in this environment (see the v3.4 entry), so a visual read-through by Thomas is the outstanding step before these go to Karl. `WORK_QUEUE.md`'s explainer-doc line and the 2026-09-09 session log updated to match.

- **v3.4 (2026-09-09): `Explainer_Document_Plan.docx` condensed from nineteen documents to five.** Coverage unchanged — every component still states all four required elements (how it works, why built that way, what it deliberately doesn't do, what's untested) — only the delivery shape changed, from one file per script to one file per narrative arc. New structure: **Doc 1** Circularity and Game Value (unchanged, standalone, the one explicit ask from the Aug 28 meeting). **Doc 2** Player Pillar I — Data, Baseline, and Projection (data foundations, trailing baseline, aging curve, exit hazard). **Doc 3** Player Pillar II — Pricing, Discounting, and Assembly (RFA terminal value, market rate, NPV assembly, goaltenders). **Doc 4** Drafting, Prospects, and Unbuilt Components — the draft yield curve and traded-pick pricing (§4.1–4.2, built and locked) folded in with prospects, retention pricing, trade clauses, and the back-test design (§4.3–4.6, designed but not built); each section carries an explicit built/designed-not-built label so status reads by section rather than being assumed for the whole document — this was Thomas's specific call, made after flagging that an unlabelled merge into "unbuilt" would misrepresent locked work (D22-D27) as undone. **Doc 5** Cross-Cutting — Identification, Findings, Verification, and Bias (synthesis, written last). Internal cross-references (e.g. "Doc 5" for exit hazard) repointed to the new §X.Y numbering. Rebuilt via docx-js; verified by XSD schema validation (passed) and a text-extraction pass confirming all nineteen original components and every Must-cover/Open-untested bullet survived the merge — soffice could not render a PDF preview in this environment (fails on even a trivial docx or a plain `.txt` conversion; an environment limitation, not a file defect). `WORK_QUEUE.md`'s explainer-doc line and the 2026-09-09 session log updated to match; the 2026-08-28 session record and the v3.0 (2026-09-08) change-log entry are left as-is since they accurately describe the plan as it stood on those dates.


- **v3.3 (2026-09-09): open threads from the v3.2 restructure closed.** (1) **Stage 2 length-term null test — CLOSED.** `term_premium_test.py` v1.0 run locally against the game-log DB; every hard-coded spec constant reproduces exactly and the decisive null is confirmed (main spec GV-adj K=3 n=1,781: term coefficient f = −0.0135, 95% CI [−0.0360, +0.0089] contains zero; value-side share 0.000; same null at K=2 and K=4). This was the last open verification-gap item — **all Stage 1-5 review changes are now locally verified.** GV-raw robustness legs of the test are an optional, un-run extension. Minor: the earlier-quoted length-spec R² 0.727349 is a transcription slip for the asserted 0.727279. (2) **MANIFEST.csv reconciled** into a complete inventory — 77 rows (65 git-tracked with git blob SHAs, 12 Dropbox-channel), up from the ~13-row 2026-07-30 handoff set. New `channel` column: `git` rows are audited by `git status`/`git log`, `dropbox` rows (the `30_OUTPUT` working set + the 2.3 GB game-log DB) keep the hash audit. File-management protocol section updated to match. (3) **Craft historical depth** — assessed as already captured: this decision record was originally created from the Craft xNPV workspace (see the 2026-06-30 v1 entry) and mirrors its Decision Log; D1-D27, the review-stage items, and ~30 change-log entries are all here. No Craft read attempted (retired, historically flaky). If Thomas knows of specific Craft content not reflected here, it should be pulled into DECISIONS.md or `40_DOCS/` before he stops maintaining Craft.

- **v3.2 (2026-09-09): PROJECT_STATE.md split into four state files + a per-session log; Craft retired.** `PROJECT_STATE.md` (691 lines) → the anchor (objective, model spec, build state, data/scripts inventory, regression results, per-pillar status, file-management protocol) + `WORK_QUEUE.md` + `DECISIONS.md` (locked decisions + this change log) + `STANDING_FLAGS.md` (Karl's axes + open questions + resolution record). New `00_STATE/sessions/YYYY-MM-DD[letter].md` per-session log — one entry per substantive beat, tagged, with a mandatory "open threads / no follow-up" section; the two pre-split write-ups (2026-08-28, 2026-09-08) migrated verbatim, 2026-09-09 written to spec. Craft retired as a canonical surface: not read, not reconciled against, not synced; precedence is now the four `00_STATE/` files + `sessions/` > scoping doc > Research Brief; the refresh protocol reads the session log + `git log` instead of project chats + Craft hubs. Pure move of section bodies, no content change (word count 24,978 → 25,473 across all `00_STATE` markdown, the delta is new headers/stubs/frontmatter). `CLAUDE.md` updated with the file map, precedence, and a session-close ritual. Commits `5977e84` (v3.1) and `728d36b` (v3.2).

- **v3.1 (2026-09-09): MIGRATION VERIFIED — the top-of-queue player-chain re-run is done and the pipeline reproduces.** Targeted update, not a full weekly refresh (no chat scan, no Craft reconciliation; Generated/Refresh-due dates unchanged). Ran the full player chain plus `goalie_value_engine.py` on the desktop machine post-migration. **Skater side reproduces digit-for-digit:** Stage 0a/0b rate guards PASS, 6,892 priced skater-seasons, 2,591 skater contracts, `[1a]` k=0 max diff $0.00, Stage 4 retention 21.3%→27.0% with buckets unmoved, pooled median NPV +0.29M / p10 −7.80, panel 6,939 rows. **Goalie side reproduces against the v2.9 figures**, not the stale top-of-queue target: `goalie_value_spine_v2.csv` rebuilt byte-identical (MD5 `55c935dd47627517c0b32c30f4771e11`, parity gate $0.000284, λ=0.65), `[1b]` 776 rows / 13 divergences (< 19 assert). **The one stale number:** the top-of-queue block and the verification-gap entry both said the sweep prices "2,909 contracts" — a 2026-07-05 figure. It prices **2,981** (2,591 skater + 390 goalie). The 2026-07-29 goalie stale-anchor / flat-carry fix (documented in v2.9, which updated median/p10/panel but not the contract total) made ~72 more goalie contracts priceable; that is the entire difference. Both spots corrected. **Also verified this session:** the rebuilt draft curve (`draft_pick_linkage.py` + `draft_yield_curve.py`) reproduces to the cent (pick 1 $13.65M … 151-224 $0.61M, monotone, 2,324-pick outcomes panel), closing the second of the two outstanding verification-gap items — only the Stage 2 length-term null test is still unrun. `contract_npv_spine.csv` and `contract_npv_panel.csv` regenerated and current. All inputs byte-identical, `git status` clean throughout. Migration is clean; work can proceed to Phase 3b/4. Craft NOT synced this session.

- **v3.0 (2026-09-08): SIX-WEEK GAP CLOSED. Two unrecorded sessions written up, and the verification gap compounded rather than closed.** The v2.9 snapshot ran from 2026-07-29 to today without a refresh, the longest drift in the project's history and the fourth time the workspace has gone stale between sessions. Two sessions were missing from every surface. **2026-08-28, supervisor meeting:** feedback consistent that too much happens under the hood without written explanation, circularity raised explicitly and repeatedly as the only specific unresolved ask, meeting ran out of time partway through Step 2. Produced `Explainer_Document_Plan.docx`, nineteen documents across five tiers, outlines only. New open question logged on universal lambda. Granola auto-summary correction recorded (Capspace, not CapFriendly). `WAR_AAV_Regression_Report_v2.pdf` confirmed superseded and still live in the Claude project. **2026-09-08, repository migration:** public repo created, all hardcoded paths routed through `.env` via `python-dotenv`, `XNPV_DATA` retired for a `SOURCE_DIR`/`OUTPUT_DIR`/`CODE_DIR` split, second machine set up. Four defects found en route, the two substantive ones being that every game-chain `DB_PATH` pointed at a location existing on neither machine, and that six scripts resolved paths against the current working directory, which is the mechanism behind the stale duplicates this project keeps tripping over. **The verification gap is now larger, not smaller:** nothing has run end to end since the migration, so every figure in this file is carried on the reasoning that only paths changed. That reasoning is exactly what reproduce-before-extending exists to reject, and the player-chain re-run is now the top of the work queue. Craft updated in the same pass: Decision Log, Open Questions, Standing Flags x3, Work Queue x3.

- **v3.0 (2026-07-30): FILE SYSTEM MIGRATED FROM GOOGLE DRIVE TO DROPBOX; SIX STALE FILES REMOVED FROM THE CLAUDE PROJECT.** New tree (`00_STATE` / `10_SOURCE` / `20_CODE` / `30_OUTPUT` / `40_DOCS` / `90_ARCHIVE`), a manifest, and an `audit files` protocol, all recorded in the new File management protocol section above. **The audit found worse than staleness.** The cloud held two competing script sets: a current one and a July 2-20 set containing Dropbox conflict copies, whose `aging_curve.py` was 13,617 bytes against the live 23,313 and predated the entire Stage 1 review. Eleven conflict copies were archived. **Six Claude-project files were stale and four were wrong rather than merely old:** `goalie_value_spine_v2.csv` carried the literal string `no_observed_war_history` in `trailing_war` on 748 rows with zero `stale_anchor_carry` rows, making it output from the patch v2.9 records as rejected; `draft_yield_curve.csv` and `draft_pick_outcomes.csv` were the 2026-07-20 pre-rebuild versions; `contract_season_spine.csv` and `contract_level_spine.csv` carried pre-fix `True`/`False` booleans against the post-fix `1`/`0`, differing in eight and four columns respectively with identical row and column counts. **29 files deleted** (17 lossy Google conversions, `__pycache__`, eight dated backups, `files.zip`, a duplicate `check.py`, and `patch_goalie_stale_anchor_v2.py`, the last deleted on purpose so that nobody runs it). `data work/` was archived whole, but only after rescuing eleven files for which it held the only cloud copy, including `draft_pick_linkage.py`, `ep_extract.py`, `join_clauses_to_spine.py`, and `capspace_scraper.py`; archiving it wholesale as first proposed would have buried the prospect and clause codebases. **Three corrections to the audit's own first pass, recorded because the pattern matters:** two files reported missing were present in an un-enumerated folder, and two PDFs reported as version conflicts were identical documents, mis-flagged because the Claude project stores PDFs as page-image renditions rather than as files. **`NHL_Trade_Model_Build_Roadmap.docx` deleted, and `NHL_Trade_Market_Efficiency_Paper_v6.docx` deleted and removed from the project**, the latter is not a manuscript and never was, but an outdated status document whose filename had already caused at least one confident misreading. **UNRESOLVED, flagged for Thomas:** two copies of `nhl_gamelogs.sqlite` now exist, 2,338,762,752 bytes dated 2026-07-03 in `10_SOURCE/` and 2,319,740,928 bytes dated 2026-07-14 in `xNPV Data/`. Newer is smaller, which is consistent with a VACUUM and not evidence of loss, but the canonical copy has not been established and neither was touched.

- **v2.9 (2026-07-29, evening; supersedes v2.8 taken earlier the same day):** **THE GOALIE STALE-ANCHOR FIX IS SHIPPED AND VERIFIED.** v2.8 recorded it as written-and-unrun with the 93 cascade-gap rows undecided. Both are now closed. **The decision:** reuse `carry_anchor()` rather than add a branch to `cascade()`. `carry_anchor` already walks back to the most recent season at which the cascade can reach a real anchor, and it reaches **154 of 154** stale-anchor rows — it simply never saw them, because it sat behind a `t0 >= 2026` gate. The fix relaxes that gate for in-window seasons and bounds the new caller at 3 seasons. One carry concept in the file, not two. **This corrects the attribution of the 93 as well:** there are 154 goalie contract-season rows from 2015 with no t−1 but a usable t−2 or t−3, splitting into 61 at `t0 >= 2026` **already fixed by review item 1.1** and 93 below it. The 93 was never the population; it was the part item 1.1 did not reach. The earlier session could not see that because the file it read was the 409-line project mirror, which contains no item 1.1 at all. **Live count after the fix is 107.** **REJECTED and recorded so it is not re-attempted:** the original patch took the most recent single stale season with no blending, reasoning that t−2 and t−3 are not adjacent. They are adjacent to each other, and the two rules differ materially — mean anchor 0.192 against 0.364, with 86 of 154 rows landing on a full 50/30/20 blend under `carry_anchor`. **THREE ITEMS DROPPED from the original patch.** A3 (the materialisation gate) is `contract_npv`-only, because the engine produces a per-season market value with no survival machinery to seed. A4 (repricing the genuinely-no-history rows) is the old 83-rows question proper, is entangled with the unbuilt prospect pillar, and **as written would have broken the build twice**: it wrote text into `trailing_war`, which is the exact regression review item 1.9 exists to prevent, and blanked `shrunk_projection` on rows guard (5) asserts sit on `LEAGUE_AVG`. Hard-coding `GOALIE_LEAGUE_AVG` proved **unnecessary** — its premise was that repricing would empty the population the import-time mode reads from, but with A4 dropped the recovery keeps working, and leaving it in place preserves two live asserts that now double as a check on whether the fix disturbed the spine. **VERIFICATION, all passed:** Stage P parity gate with **zero** `weight_scheme` mismatches on 1,730 priced rows and a max value difference of $0.000284, so nothing leaked into the locked regime; item 1.1 unchanged at 98 carried rows; raw rate guard passed; lambda still 0.65; `contract_npv.py` imported cleanly, so the recovery still finds alpha 0.01391356, beta 0.01059314 and the 2.189172466 target. **Median contract NPV moved +0.32M → +0.29M, p10 −7.97 → −7.80** (correct direction for adding gated low-value rows), and the panel rebuilt at **6,939 rows** against 6,829. Spine composition: 641 `no_observed_war_history`, 573 at 50/30/20, 137 at t−1 only, **107 `stale_anchor_carry`**, 99 at 60/40, 98 `flat_carry_out_year`, 83 `no_history_future_season`, 22 excluded. **A diagnostic found 92 projection disagreements between the two files and every one is explained:** 78 differ by **exactly 1.00046 WAR**, which is 0.65 × (2.189172466 − 0.650) — the gap between the two shrinkage targets — and all 78 are `flat_carry_out_year` rows at 2026-2029, seasons the sweep never queries because `_npv_goalie` calls `shrunk_projection` once at the contract's first season and holds it flat. The remaining 14 are the name-join recoveries the `[1b]` guard's own comment describes, Zachary Sawchenko included, where `contract_npv`'s stronger normalizer finds a weak real history and prices at 0.29-0.89 instead of defaulting to 2.189 (lower and more correct). That is why `[1b]` divergences rose 6 → 13 while the compared population grew 666 → 776. Nothing to repair; the latent target inconsistency is logged as a **watch item** in Open Questions. **CORRECTION TO v2.7 AND v2.8:** both stated that the Phase 4b circularity outputs are keyed on contract-level NPV and needed regeneration. **They are not and they do not.** `gv_4b_inventory.py`, `gv_4b_circularity_check.py` and `gv_4b_robustness_check.py` correlate **skater** trailing projections against the GV yardstick at player-season level (n=6,027) and never read contract-level NPV; the goalie fix touched only goalie rows. **SKATER CASCADE CHECKED AND CLEAN** — `trailing_weighted_war()` carries an explicit `t2_only` branch in both copies, confirmed independently by 480 rows bearing that tag in the output rather than by trusting the script. The goalie ladder broke because it has three rungs and tests t−1 at each; the skater ladder has two and the alternative was written. **CARRY THIS FORWARD:** adopting 50/30/20 gives the skater cascade a third rung, and that rewrite is precisely where this bug gets introduced — the replacement ladder needs a branch for **every non-empty subset** of the three seasons, not a sequence that short-circuits on t−1. **A REAL SKATER ISSUE WAS FOUND, MEASURED, AND DELIBERATELY HELD** for the document 03 batch: 457 `t2_only` rows materialise at **61.7%** against 96.1% for rows with both seasons, so 38.3% are valued for a season that never happens — roughly **$220M of phantom value** across the panel at a $1.265M intercept. The instrument is a **gate at 0.617**, NOT a staleness discount, because the anchor in use (0.069) already sits *below* what these players produce when they play (0.140), so the trailing figure is if anything pessimistic and a discount would correct in the wrong direction — the mirror image of the goalie case. It must be applied **per season rather than seeded**, because 26.0% of non-materialising skaters return at k=1 against 9.3% of goaltenders, so the state is not absorbing. **Downstream-only**: 287 of the 2,591 rate-fitting rows carry a `t2_only` anchor, so touching the *anchor* would refit the market rate, but a gate leaves `trailing_war` and `cap_pct` both alone. Held because it is the third of three changes governing how survival weight compounds, and shipping them in different styles is how competing conventions get into one file. **PROCESS FINDING, third incident in a single day:** the original patch refused to write when three anchors missed, and that refusal was correct twice over — the anchors were cut against a 409-line mirror of a 641-line local file, and even repaired, two of its edits would have tripped guards added after it was written. Assert-guarded patching earned its keep. Craft updated in full: Work Queue (three closures, two new tasks), Decision Log, Player Model Progress Log, Open Questions (watch item). **Drive sync still deliberately deferred**, and now further behind: `goalie_value_engine.py` and `contract_npv.py` both changed today.
- **v2.8 (2026-07-29):** **TWO NEW FINDINGS, A SEQUENCING FRAMEWORK, AND A DOCUMENTATION RECONCILIATION.** Triggered by Thomas reading a Dom Luszczyszyn article valuing Lane Hutson above the league maximum. **Verified** the Stage 3 censored position-split rate is in force, and caught the project mirror serving the superseded OLS constants (`skater_value_engine.py` still carries alpha 0.01831864 / beta 0.01924854) — it produced a wrong read before the discrepancy was found, which is the stale-mirror flag firing in practice rather than in theory. Recomputed correctly, **exactly one row in 6,892 crosses 20% of the cap**: McDavid 2023-24, 9.31 trailing WAR, 21.1%, $17.62M against a $16.70M maximum; thresholds are 8.80 WAR (F) and 7.75 (D). **Established the maximum-contract rule has never bound** — the highest skater deal since 2018 is 15.7% of the cap, none exceed 17% — so a right-censored Tobit at the CBA maximum is unidentified and must not be attempted; the binding constraint is the roster budget (a knapsack), not a per-contract ceiling. On Hutson: the model prices him at $4.82M for 2025-26 off 1.67 trailing WAR (his 2024-25 rookie year, the only permissible input), against an article pricing current-season play — the look-ahead defence working as designed, and a property to state in limitations, namely that **the model is structurally late on breakout players.** **FINDING 1, star/RFA price suppression:** of skater contracts starting 2018-2025 with a trailing anchor ≥3.5 WAR, **94% were signed with the player's own club and none came via trade-then-sign**; the only two open-market star signings in the window are Gaudreau (2022) and Panarin (2019). A left-censored fit on 2,468 contracts (position slope, own-club route, star×RFA interaction) reproduces the locked rate at baseline and shows the RFA main effect at zero (z=0.5), the star main effect at zero (z=0.3), and **only the interaction firing at −0.01789 cap share, z=−4.4, or −$1.71M**. A 4.5-WAR forward re-signing with his own club prices at $11.07M as a UFA against $9.43M as an RFA. **FINDING 2, from the same fit:** own-club re-signing carries a **level premium of +0.00603 cap share (z=5.1, +$0.58M)** with no slope component — 19% on a $3M player, 6% on a $10M star, so it lands hardest in the middle of the market and is a candidate mechanism for clubs getting into cap trouble on mid-tier players. Both exploratory; the pipeline was not touched. **Interpretive lock:** the claim that suppressed star pay creates surplus splits in two — the within-market RFA-vs-UFA differential is already partly captured (the pooled line sits between them), while the league-wide level claim cancels because the model's value side is itself a market prediction. Only the first is measurable from inside the data. **Three normative benchmarks written to Open Questions** (cap shadow price, marginal revenue product, championship probability); Thomas selected championship probability, on the grounds that a wins objective would likely recover the existing regression by another route. **SEQUENCING FRAMEWORK ADOPTED**, splitting work on whether a change touches the market rate: rate-touching changes (trailing-window adoption, star/RFA) refit the common currency and force a rebuild of every downstream pillar; downstream-only changes (both control-year fixes) do not. Order locked as **draft → prospect → rate-touching batch → back-test**, with the draft pillar first because it is closest to done and has been shown empirically insensitive to a rate change (the Stage 3 change moved the implied future-pick discount only 0.486→0.503), the prospect pillar second as the largest structural risk and the unblocker for both the repeat-sales estimator and the power-analysis re-run, and the rate batch last so the currency locks immediately before the back-test. **One condition:** the prospect model must APPLY the rate rather than fit against it, or the order inverts. Four sequencing documents produced (`00_Immediate_Work`, `01_Draft_Model_Sequence`, `02_Prospect_Model_Sequence`, `03_Player_Market_Model_Sequence`), superseding `OUTSTANDING_2026-07-28.md`. **DOCUMENTATION RECONCILIATION, and the reason for two new Standing Flags:** a cross-reference against an externally-produced summary of the last week found the entire 2026-07-29 goalie work stream recorded in neither Craft nor this file, and the split-sample check recorded as passed here while the Craft Work Queue still carried it open. The external summary also asserted Craft entries that did not exist, omitted both findings above, and carried a valuation figure appearing in no transcript. New flags: **record fragmentation across artifacts**, and **external summarisation is not a substitute for the record.** The 83-never-played-goalie open question is corrected above (it is 748 rows; `patch_goalie_stale_anchor.py` is written and unrun, and the 93 cascade-gap rows remain undecided). Craft updated in full this session: Open Questions ×2, Work Queue (reconciliation plus nine new tasks), Decision Log, Standing Flags ×2, Player Model Progress Log. **Drive sync deliberately deferred again by Thomas** and remains outstanding.
- **v2.7 (2026-07-28, evening — second update this date):** **VERIFICATION GAP LARGELY CLOSED; three results banked; two control-year decisions opened.** Two full local runs on Thomas's machine confirmed the Stage 3 position-split rate is in force (alpha 0.01324782 / beta_F 0.02123229 / beta_D 0.02410257, resolved through the projection module's own `skater_slope()` helper), the Stage 4 retention fix reproduces exactly (21.3% on n=1,231 → 27.0% on n=2,270, star/regular/fringe unmoved), item 1.10 reports 1,084 real salaries against 355 substitutes, and the full sweep prices 2,909 contracts with the k=0 identity at $0.00. **Caveat recorded:** `rfa_terminal_value.py` was rebuilt from the verified 2026-07-06 Drive copy after the local file was damaged mid-session, so its Stage 4 fix is a reimplementation matching documented behaviour rather than a guaranteed byte-identical original. Two Stage 2-5 items remain unverified because they live in other scripts (the Stage 2 length-term null test, and the rebuilt draft curve — until the latter closes, `draft_yield_curve.csv` on disk is the pre-rebuild version). **Banked:** the aging-curve split-sample stability check RUN AND PASSED (0 of 16 forward ages differ, 1 of 16 for defence against ~1.6 expected by chance), closing one of the two Stage 5 `[TBD]`s; the `[1b]` counter fixed and verified (666 rows, 6 divergences, threshold 19); the efficient-market null written into Open Questions. **Opened:** control-year departure is charged inconsistently — skaters get a tender gate but no post-tender exit (13.1%/yr uncounted, a D14(c) reopen), goaltenders get **no gate at all** (`survival: 1.0` on every terminal row, a new decision and the larger of the two). Thomas decided a pooled goalie rate and a one-game materialisation bar; the sensitivity showed more than half the naive correction at a 20-game bar was a threshold artifact. **Shelved with findings recorded:** the future-pick discount premium (the pure-pick sample cannot identify it, because clubs cannot trade cash so the smallest unit of consideration is a late pick and small-gap trades are corner solutions, not equilibrium prices) and skater trailing-window ADOPTION (the test itself was already run and 50/30/20 beat 60/40 in 1,000 of 1,000 bootstraps). **Resolved:** Samoskevich (not a join miss — the MIN_GP=20 filter excluding a 7-game rookie season, now generalised into a Standing Flag), `puckpedia_player_id` 17422 (Stanislav Demin, a prospect in the 2020 Lehner three-way), and `Reevaluation.pdf` (already actioned outside the project record). **New Standing Flags:** the yield-curve tail versus the minimum tradeable unit, and short first seasons losing the age−1 curve base; the one-directional-corrections flag is now partly answered, since this is the first change set to move values down. **Process note, recorded deliberately:** this session produced three avoidable errors of one kind — asserting the contents of Craft, of an Open Questions entry, and of a code file from context carried in memory rather than from reading the live artifact, plus handing over a non-runnable code sketch as if it were tested. Craft was fully overhauled at 17:09, AFTER the v2.6 snapshot at 11:26, so for six hours Craft was current and this file was stale. The standing rule going forward: **read the live artifact before asserting anything about it, and never hand over code that has not been executed.** Drive sync explicitly deferred by Thomas this session and remains outstanding.
- **v2.6 (2026-07-28): PLAYER-MODEL REVIEW STAGES 2-5 CLOSED — every item across the full five-stage review is now resolved.** Found via `recent_chats` during a full "Update all" housekeeping pass (the closing session, "Advancing to stage 2 of model review," was not yet reflected anywhere canonical — not in this file, not in Craft). Stage 2: pre-registered null test (Game Value vs. a contract-length term, 1,781 contracts, 3-season horizon, s=0) confirms the long-contract-negative-NPV finding is real, not a price-equation artifact. Stage 3: price equation rebuilt as a left-censored (Tobit) regression with position entering as a slope interaction and no length term — new rate alpha=1.325% cap ($1.265M) + 2.123%/win F ($2.028M) / 2.410%/win D ($2.302M), same n=2,349 sample; a benchmark-criteria error (judging specs against the league minimum instead of what marginal players earn) was caught and corrected mid-stage, forcing a re-ranking. Stage 4: fixed a selection-bias hole in the RFA retention calibration (1,039 of 2,270 decisions had been silently dropped because they had no production figure — exactly the players clubs walk away from); true walk-away rate moves 21.3%→27.0%; terminal value was overstated 12.3% at 3 control years (review estimated 20-25%); checked for over-correction and found none (model still more generous than clubs); withdrew a floor-timing change the review recommended after concluding the objection to it was stronger than the case for it. The draft-pick yield curve was found stale (built on the pre-review rate) and rebuilt — headline curve moved from $13.7M/$0.8M (pick 1/tail) to $13.65M/$0.61M, steepening the pick-1-to-tail ratio from about 16.9 to 22.4; bootstrap intervals and name-match exposure (16.3% of curve value rests on a name match, not an ID) computed and locked. Stage 5: all seven documentation items closed, including a correction to the aging curve's look-ahead claim (true for the projected player, not his comparables) and a resolved specification question on cap opportunity cost (cap-share IS the treatment; no separate charge). New Important open question and Standing Flag added: none of the Stage 2-5 changes have been run locally by Thomas or cross-checked, unlike Stage 1 — a real gap against the project's own verification discipline, flagged rather than papered over. Google Drive survey (this session) found script and run-log copies there are now two full sessions stale (behind both 07-27 Stage 1 and 07-28 Stage 2-5); `Reevaluation.pdf` remains unlogged and inaccessible; a `Model_Review_Resolution_July_2026.md` companion document was produced this session but is not confirmed uploaded anywhere durable. Craft tools were unavailable this session (consistent with several prior sessions); a paste-ready `CRAFT_UPDATE_2026-07-28.md` block was prepared instead of a live sync.
- **v2.5 (2026-07-27):** **PLAYER-MODEL REVIEW STAGE 1 CLOSED — all ten items.** Seven scripts changed: `goalie_value_engine.py` (v1.1, items 1.1 + 1.9), `contract_npv.py` (v1.3, items 1.2 + 1.4 reporting), `exit_hazard.py` (v1.2, item 1.4), `skater_forward_projection.py` (v1.2, items 1.3 + 1.5 + 1.6), `skater_value_engine.py` (item 1.5), `aging_curve.py` (items 1.6 + 1.7), `age_join.py` (item 1.8), `rfa_terminal_value.py` (item 1.10). Every fix built, run locally by Thomas, and reconciled line-by-line against an independent run before acceptance. Cumulative effect on `contract_npv_spine.csv`: the item 1.2 audit (which recomputes every run against whatever table is in force) reads 922 contracts moved / +$137.1M as of the final state; 1.3 +$8.4M; 1.4 +$16.6M; 1.5 +$2.30M on one contract; 1.6/1.7 +$30.5M across 1,011 contracts with a $5k median move. All locked guards still pass throughout: skater rate reproduction (Stage 0a/0b), goalie parity gate ($0.000284, 0 tag mismatches), Layer 1 ↔ Layer 2 k=0 identity ($0.00). **λ=0.55 re-tested after the curve rebuild and re-confirmed** (1.0068 beats 1.0110 at 0.45 and 1.0095 at 0.65) — not assumed. **Item 1.10 reclassified from correction to documented limitation** (its proposed remedy is unavailable: only 11 of 1,689 affected contracts have a salary on any season). **Item 1.8 counts corrected to 23 IDs / 217 rows / 47 players.** Three new Standing Flags: duplicated loader logic across two files (item 1.5 fixed in the value engine changed NOTHING until the projection's own copy was fixed too), the one-way direction of Stage 1's corrections, and the qualifying-offer substitute. Three new Important open questions: the 83 never-played goalie rows being load-bearing for `contract_npv` import, the negative-anchor k=1 backcast slip, and Stages 2-5 being unassessed. Recorded that the review was right about the existence of a problem in all ten items but wrong on mechanism or magnitude in five (1.1, 1.2, 1.3, 1.8, 1.10) — Stages 2-5 to be treated as hypotheses, not findings. NOTE: Craft tools were NOT available this session (connector linked, toolset absent) and Drive access was read-only — a paste-ready update block was produced instead; Craft remains out of sync until applied.
- **v2.4 (2026-07-19):** Phase 3a steps 1-2 closed (D22-D27) — yield curve built, locked, reproduced locally; Rule A canonical. Three data discoveries flagged (WAR_with_age ID pollution, Erik Gustafsson merged name, Goalies_WAR split rows). Work queue: 3a step 3 (traded-pick pricing) is next, future-pick premium decision comes due there. Craft hubs synced in the same session.
- **v2.3 (2026-07-14):** **PHASE 4B FULLY CLOSED — robustness leg run; Value_t circularity resolved in full.** GV-raw robustness (`gv_4b_robustness_check.py`, both variants, regular-season only, identical Bacon-side sample to the primary): rebased r=0.609/rho=0.523/R²=0.371, zero-sum r=0.564/rho=0.461/R²=0.318, vs GV-adj primary 0.576 — three validators in a 0.56-0.61 band, stable across all nine seasons, gentle t+1 decay in all three. Interpretation locked: robustness CONFIRMS the primary (not merely fails to contradict); GV-raw ≥ GV-adj explained by team-context signal shared with Bacon (persistence finding 0.809 vs 0.779), no revisit of the primary designation; rebased-D 0.442 flagged as inflated (documented rebase mechanism + deployment correlation), honest defence range stays 0.28-0.30. ALSO: corrected the stale 'Discount rate r undefined' Standing Flag (r locked 2026-07-05, D15-D18; flag text never updated) — fixed here and in Craft on Thomas's explicit confirmation. Status report docx updated (table row + Section 5 robustness sentence); Craft synced (Standing Flags ×2, Decision Log, Open Questions, Work Queue task closed, Back-Test Progress Log).
- **v2.2 (2026-07-14):** **Phase 4b PRIMARY VALIDATOR RUN — Value_t circularity resolved with stated limitations.** Tier 1 player-level design chosen by Thomas (trade-level Tier 2 deferred until draft/prospect components exist); outcome side in win units only (÷5.903 pooled goals/win), keeping the Bacon-derived dollar rate off the benchmark. Result: r=0.576 (n=6,027, 88% join), stable 0.55–0.61 across all nine seasons; F 0.648 vs D 0.302 (the known defensive-measurement wall); t+1 r=0.538. Framing locked (Thomas, Option A): descriptive convergent validity, no post-hoc pass/fail threshold. Three citation guardrails recorded in Standing Flags (win-units-only claim scope, defence partial, shared-reality caveat). Two data findings en route: (1) GV tables key on NHL id, not PuckPedia id — join fixed to spine nhl_id, zero-overlap tripwire added; (2) 47 spine duplicates identified as retention-split contract legs (two cost rows, one identical projection) — collapse rule + agreement guard added to the 4b script; a small structural confirmation of the retention mechanism. Canonical game-log DB declared: `Desktop\test\nhl_gamelogs.sqlite` (only copy with `gv_adjusted` + `player_game_value_repl`); `new_scrape` path superseded. New files: `gv_4b_inventory.py`, `gv_4b_circularity_check.py`, `gv_4b_outputs/` (3 CSVs). **Open sub-item: GV-raw robustness leg not yet run** — the locked validator design is paired; one local run closes 4b fully. Status report docx updated in parallel; Craft synced. NOTE: this is a TARGETED 4b update, not a full weekly refresh — the refresh protocol was not run this session.
- **v2.1 (2026-07-05):** Local run of the full player-NPV chain confirmed; all guards passed. Panel built (contract_npv_panel.py). Goalie [1b] divergences verified as benign name-variant recoveries. Per-pillar RUN_REQUIREMENTS manifests added.
- **v2.0 (2026-07-05):** D20 (COVID schedule proration + rate refits, both positions) and D21 (curve routing re-based to age−1, closing a t0-season look-ahead leak) locked and built; goalie_value_engine.py rebuilt with parity gate; surplus_no_survival rename; NPV sweep regenerated.

- **2026-06-30 (v1)** — Created from the Craft xNPV workspace (Resolved Decisions, Work Queue, Decision Log, Open Questions, Standing Flags, Regression Results, Model Spec, Data & Document Inventory, Player Model Progress Log). Four items flagged for Thomas.
- **2026-06-30 (v1.1)** — Folded in Thomas's resolutions: ELC valued via the RFA regression (RFA/UFA only, no ELC rate); back-test intent set to 2017-18 (to verify); the overview doc marked for replacement; dropped the p-value action item.
- **2026-06-30 (v1.2)** — Corrected the recurring mis-framing: the `..._Paper_v6` file is the model **overview / scoping document**, not a manuscript — no paper is written until the model is built. Reconciled the scripts inventory against what is locatable (finalize.py not yet built — P1 in progress; validator.py and parse_capfriendly_trades.py not located, both non-critical). Marked `NHL_Trade_Model_Build_Roadmap.docx` as an absent Cowork artifact (content already in the Work Queue). Open Questions v3 removed from the project. Re-dated to today.
- **2026-06-30 (v1.3)** — Corrected the P1 / clause-finalize story after checking past chats: `capspace_capwages_finalize.py` and `capspace_validator.py` were in fact built (2026-06-11), but the two-phase CapWages-adjudicated workflow was only tested on a 48-player subset and never run to completion. It was **superseded** by the direct join script (`join_clauses_to_spine.py`, 2026-06-19), which produces the live `contract_season_spine.csv` / `contract_level_spine.csv` straight from `capspace_clauses.csv`. **P1 is now closed, not in-progress** — clause data is already joined and live. `capspace_clauses_final.csv` marked abandoned, not pending. Matching corrections pushed to Craft (Scripts built + Pending/missing sections).
- **2026-06-30 (v1.4)** — Tested 12 goalie trailing-WAR weighting schemes on the full career panel (2007-08–2025-26); locked 50/30/20 (t-1/t-2/t-3) as the NPV projection weighting, with a fallback cascade, as a P2 sub-decision. Resolved an apparent conflict with the documented r=0.079 goalie YoY figure: reconstructed the original contract-signing-anchored methodology independently (r=0.093, n=220) and confirmed it is not a bug — the two figures answer different questions on differently-selected samples (contract-signing-anchored/established-only vs. full career panel), with the gap driven by goalie playing-time endogeneity. Added a new Standing Flag for this endogeneity issue. Updated Regression Results and Work Queue (P2) accordingly in both this file and Craft (Regression Results, Standing Flags, Decision Log, Player Model Progress Log, Work Queue). Remaining gap: goalie shrinkage lambda toward league-replacement not yet estimated.
- **2026-07-03 (v1.6)** — Phase 4a-i (game-level model) CLOSED: full four-script chain built, bug-hunted, and validated end-to-end on both machines (identity +0.000000; season-level R²=0.583 fitted to nothing; goals/win=5.90; v=0.2097). Scraper advanced v2 -> v2.4: HTML shift-report fallback recovered all 582 "missing" games (the earlier "NHL never published these" conclusion was wrong — found via the nhlscraper R package's source, verified 25/25 live, 0.00 min TOI reconciliation); UTF-8 export fix (once regressed via a bad file copy — diff-before-ship now standard); foreign-team shift filter. Discovered and neutralized NHL feed corruption in exactly 3 games (misfiled game, triplicated shifts, phantom scratch) via the roster-truth rule; found the only two playoff-type shootout games (COVID round-robin) and fixed shootout detection accordingly. Three xG label-leak bugs caught pre-ship by coefficient sanity checks (buggy versions had HIGHER AUC — leakage, not improvement). MoneyPuck used once as a validation *benchmark* only (single-provider discipline intact). NHL Records draft endpoint approved for pick-to-player linkage (94% ID join); nhlscraper's bundled contracts() REJECTED (unverifiable provenance); EDGE data rejected (2021+ only). Roadmap docx CORRECTED to located (Drive root). Fixed a shipped-path regression (Script 1 pointed at the pre-reorg DB folder — cause of one false "fix didn't work" round trip); all five scripts now verified to share one DB_PATH. Phase 4b unblocked. Craft write unavailable this session (connector toolset absent) — update block prepared for paste.
- **2026-06-30 (v1.5)** — Full P2 close-out and roadmap re-sequencing. Estimated goalie shrinkage lambda via player-split CV: **lambda=0.65** (GP>=20), surprisingly close to the skater lambda=0.55 (explained by goalie WAR's ~2x wider spread offsetting weaker persistence). Re-derived the goalie dollar rate using the locked 50/30/20 weighting (R-squared=0.526, confirmed the gain is from the weighting scheme on an identical sample). Wired goalie Value_t/Cost_t/Surplus_t end-to-end for 1,730/1,752 contract-seasons (`goalie_value_spine.csv`), catching and fixing a naive-join bug along the way. Ran the first power analysis (Phase 2): 946 trade groups, cleanest category 205 trades, only 14 fully priceable today, 154 blocked on the unwired skater NPV engine. Thomas flagged that running this against an almost-unbuilt model made the near-total-blockage result unsurprising and the framing should have set that expectation up front — noted as a fair critique, logged in Decision Log. **Discovered a genuine, previously-unflagged gap: the discount rate r has never been estimated anywhere in the project** — now the top Standing Flag and Open Question (Fatal tier). Built a full re-sequenced roadmap (this file, Craft Roadmap & Phases, and Work Queue all rewritten): Phase 1 (discount rate + skater Value_t + RFA terminal value + NPV summation) now sits ahead of the back-test items; draft picks moved ahead of prospects within Phase 3 (654 vs 138 trades); old P4/P5/P7 folded into Phase 4, with P7 (retention) flagged as parallelizable. Fixed pre-existing Craft drift: the clause-join task (old P1) was still shown in-progress in Craft despite being closed since 2026-06-19.
- **2026-07-04 (v1.7)** — Logged the GV-vs-Bacon architecture decision reached at the end of the 2026-07-04 session (until now recorded nowhere canonical — not in this file, the Craft Decision Log, or Standing Flags). Pre-registered four-test battery closed: Game Value does NOT replace Bacon for skater valuation — the defensive-value gap is structural (GV-adj forwards R²=0.504 vs 0.612; defencemen 0.012 vs 0.281-0.295), not a tuning problem. Hybrid roles LOCKED: Bacon = skater value levels, GV-raw = mid-season proportioning, GV-adj + GV-raw = paired Phase 4b circularity validators. GV-adj (RAPM-adjusted) built; 2006-07 backfill confirmed available (not run). **Downgraded Value_t circularity from Fatal to Important** (Thomas delegated the call): the structural threat — no independent test existed — is resolved now that the yardstick is built and the validator design locked; the residual is the unrun Phase 4b empirical check, not an unbroken loop. Discount rate r is now the sole Fatal item. Updated Resolved Decisions, Standing Flags, Open Questions (Fatal → Important), and the game-level section. Craft synced in parallel.
- **2026-07-05 (v1.8)** — Phase 1b Layer 1 (observed-season skater Value_t) CLOSED. Reproducing `WAR_AAV_Regression_Report_v2` byte-for-byte (a mandatory guard, not optional) surfaced an undocumented flaw: the locked regression pooled goalies into the skater sample, diluting the skater dollars-per-WAR rate ~26% and manufacturing part of the old RFA/UFA-distinctness finding. Decisions D1-D10 locked in sequence: D1 per-season RFA/UFA market label; D6 skater-only re-derivation (goalies removed, identical spec); D7 **one** skater market — the old distinctness result does not survive goalie removal (F=0.12, p=0.887 skater-only vs F=3.63, p=0.0266 pooled); D8 regression window narrowed to 2018-2025 starts (2015-2017 PuckPedia coverage is thin/selected: 63/223/452 contracts vs a stable ~700/yr from 2018); D9 no era/regime split (the flat-cap Chow break mostly does not survive the coverage fix either); D10 Value_t floors at the CBA league-minimum salary per season (exogenous constant, no identification exposure — binds on 5.3% of priced rows, +$182M aggregate). New locked skater rate: alpha=0.0184516, beta=0.0202139 (~$1.93M/WAR at 25-26 cap), R²=0.4638, n=2,349 — supersedes the old pooled headline (0.39-0.43 R², two-market split). Built and ran `skater_value_engine.py` (two-stage reproduction guard, then the spine build): `skater_value_spine.csv`, 11,821 skater contract-seasons, 6,892 priced (58.3%), sanity pattern holds (ELC +$1.14M mean surplus, UFA -$1.08M). Regression Results, Resolved Decisions, Data & Scripts Inventory, Work Queue, and Open Questions all updated; `WAR_AAV_Regression_Report_v2` flagged superseded pending a v3 rewrite (not yet written). Awaiting Thomas's local re-run of the engine for parity confirmation (D5) before Layer 2 (aging-curve forward projection) begins.
- **2026-07-05 (v1.9)** — **PHASE 1 CLOSED — the model produces real, discounted, contract-level NPVs for both positions, reproducible on both machines** (Thomas's local run matches: `[1a] max diff $0.00`, full sweep 2,909 contracts). Built Layer 2 (`skater_forward_projection.py`), RFA terminal value (`rfa_terminal_value.py`), the exit-hazard estimator (`exit_hazard.py`), and the NPV summation engine (`contract_npv.py`). Decisions D11-D19 locked: D11 ex-ante cap path (never realized futures); D12 v3 negative-anchor replacement-reversion (full v1-freeze → v2-reflection → v3 trail preserved for the paper appendix — v2 was Thomas's reflection rule, empirically inverted at long horizons, diagnosed via the finding that below-replacement players bounce back 93% of the time; v3 beat all alternatives +34/+22/+15%); D13 terminal-value truncation; D14(c) empirical qualify-rate calibration for fringe control years (the intercept convention predicted only 18% of real walk-aways; 1,231 observed decisions now calibrate the haircut); QO era rule locked as built (old bands through summer 2026, new 2026 CBA bands after); D15 GM impatience excluded from r (fundamentals-only, so the back-test can still detect mispricing); D16(i) survival multiplies value, cap-growth in denominator; D17 g=3% reused from D11; D18 exit hazard estimated from the panel (established players barely exit — star 1.1%/regular 0.9%/yr — vs fringe/negative 10.3%/19.4%, compounding with age; care-taken to capture only total-exit events so no double-count with the aging curve or D12); D19 goalie flat projection + **λ CONVENTION CORRECTION** (the documented "λ=0.65 kept, close to skater 0.55" had the label flipped — goalies keep 0.35, harder shrinkage; verified three ways; the shipped spine was always correct, only the wording was wrong) + goalie rookies now unpriced→prospect pillar (the old league-average fallback had wrongly topped the NPV list with unknown ELC goalies). Deferred flag logged: pick discount premium double-count risk (Phase 3). Discount rate r was the sole remaining Fatal item — **no Fatal-tier open questions now remain.** Three bugs caught and fixed mid-build (rookie-goalie mispricing, λ label, rounded-constant drift → engine now self-calibrates the goalie rate from the spine). One stale-file incident on Thomas's machine (a pre-D10 `skater_value_spine.csv`) traced and fixed via a new diagnostic in the k=0 check that names the offending player/season. Updated: Resolved Decisions (D11-D19), Work Queue (Phase 1 fully closed), Open Questions (Fatal now empty), Regression Results (goalie λ correction), Data & Scripts Inventory (5 new scripts, 2 new spines). Craft synced in parallel. New files: `skater_forward_projection.py`, `rfa_terminal_value.py`, `exit_hazard.py`, `contract_npv.py`, `contract_npv_spine.csv`, regenerated `WAR_with_age.csv`.

- **2026-09-10 (agreed Doc 2/5 review):** Applied user-authorized proposals 2 and 3. Corrected Doc 5's unimplemented fitted-profile stability leg; revised Doc 2 for precise weighting, normalized style measures, shared yardstick and completed variant test, eligibility/fallbacks, fitted exit rates, and clearer prose with explanatory detail retained. Production untouched. Core document checks pass; full validator/render unavailable. See `sessions/2026-09-10d.md`.

- **2026-09-10e Doc 2 formatting:** User-edited Downloads copy incorporated into Supervisor_Drafts with consistent fonts, heading hierarchy, and spacing. Text preserved exactly; core checks pass; visual pagination remains unverified. See `sessions/2026-09-10e.md`.

- **2026-09-10f:** Reviewed supervisor Docs 3-5 for factual scope, clear calculations, and repetitive prose. Added exact term-test sample/interval and forward subgroup result, existing QO-cost comparison and salary fallback, separate draft bootstrap intervals, correct cameo/Rule B scope, and terminal survival-chain behavior. Preserved substantive limitations and examples. Core WML checks pass; visual renderer unavailable. No production edits or new statistical runs. See `sessions/2026-09-10f.md`.

- **2026-09-11 sync tooling:** Two-machine GitHub sync scripted as `sync.ps1` (repo root) with `Sync-Desktop.cmd` / `Sync-Laptop.cmd` launchers and a `.gitattributes` CRLF rule. Prompted by a desktop stall in detached HEAD with a half-applied interactive rebase; no commits were lost. Pull is `--no-rebase` deliberately, and the script refuses to run mid-rebase/merge/cherry-pick or on a detached HEAD rather than compounding the state. Repo location comes from `$PSScriptRoot`, so the differing Windows usernames need no per-machine edit. Validated by AST parse plus six end-to-end cases against a throwaway repo pair, including a reproduction of the original stall; untested on Windows PowerShell 5.1 and on the real machines. No production, pipeline, or model code touched. See `sessions/2026-09-11.md`.

- **2026-09-11b formatting:** Matched the four other named explainers to Data, Production, and Aging's title, heading, font, spacing and page settings. Original copies archived; all text preserved; package checks pass. Renderer unavailable, so visual pagination unverified. Updated PROJECT_STATE and session log; no model decisions changed. See sessions/2026-09-11b.md.

- **2026-09-11c editorial pass:** Edited Doc_3_Player_Pillar_II_2.docx for repetition, flow and direct wording; matched Data, Production, and Aging formatting. Preserved results and limitations. Package/style checks pass; renderer unavailable. No model changes. See sessions/2026-09-11c.md.

- **2026-09-11d draft explainer rewrite:** Rewrote Doc_4_Drafting_Prospects_Unbuilt.docx for sequential explanations of historical yields, cost rules, sampling uncertainty, future picks, prospects and trade components. Preserved numerical results and implementation limitations; no model changes. See sessions/2026-09-11d.md.

**Change log 2026-09-15b — rebuild repair pass, items 1 to 3.**
Answered the independent review in `40_DOCS/model_evidence/Player_Rebuild_Candidate_Review_Response.md`
after checking each finding against the code: seven accepted as written, two accepted in
substance with the framing disputed, none found wrong. The reviewer accepted the response and
tightened four points, each adopted. Repaired the shortened-season units (rate built from the
raw total, D20 applied after aggregation, identity asserted, D20 unchanged in substance),
the games scoring unit, and four silent-default guards; brought the holdout inventory forward
and added enforcement on the market cohorts plus a committed inspection ledger. Nine scripts
bumped to 1.1; the `50_REBUILD/README.md` status table corrected where it described built
phases as not started. New: `repair_checks.py`, `Holdout_Inventory.md`, `inspection_ledger.csv`.
No locked decision reopened, no production file touched, nothing refit, and each dollar figure
in the candidate reports remains withdrawn. Files touched: PROJECT_STATE, WORK_QUEUE,
STANDING_FLAGS, DECISIONS, `sessions/2026-09-15b.md`.

**Change log 2026-09-15b (continued) — item 4, and a figure that needs re-deriving.**
Vendor exports supplied; production reproduction guard passes. Participation event moved to the
plan's one game, with rate and games targets conditioned on the same event and rate fits
weighted by games played. **Open decision, flagged not locked:** games weighting versus modelling
short appearances as their own low-production state. Eligibility now admits returning players
with a recorded history tier and a deep-lookback anchor (+120 careers on the 2021 page, as the
review predicted); age bands defined at the valuation season. Adopted leader's existing
predictions unchanged to 8.9e-16; the two-season benchmark moves 1.5e-02 on a legitimately
larger training sample. **The published -43.5% improvement at five seasons out does not
reproduce here, on repaired or unrepaired code, and the repairs are not the cause; age coverage
is 69.2% against the 98.3% on record because the Elite Prospects birthdate file is absent.
Re-derive before quoting either number.** Items 5 to 7 remain open.

**Change log 2026-09-15b (continued) — the age flag resolved, and a coverage guard.**
`ep_birthdates.csv` supplied; coverage 98.346%, matching the record. The published -15.8% and
-43.5% improvements reproduce exactly on pre-repair code at full coverage, so no published
figure was wrong; the earlier flag is rewritten as resolved in STANDING_FLAGS rather than left
standing. On identical rows the repairs move the five-season figure from -43.5% to -43.4%;
admitting the returning players moves it to -46.1%, because the flat benchmark handles that
population especially badly. All figures remain against the flat benchmark, not the live chain.
Added `MIN_AGE_COVERAGE` and a refusal in the season table for a starved age join, with an
explicit override.

**Change log 2026-09-15b (continued) — item 5, and the horizon coverage decision.**
Cameo rate weighting SETTLED by Thomas: games-weighted. Fitted horizon range is now decided per
page from the available training pairs, because the six-horizon limit was the earliest page's
constraint rather than a choice; models refuse past their own range. Contracts outrunning their
page use a declared extrapolation, continuing the decay observed at the end of the fitted range:
+3.0%/+10.0%/+19.8% mean bias at one/two/three seasons past, +32% worst page, rows tagged,
residual bias up and uncorrected. Hold-flat was tested and rejected at +36%/+88%/+170%. Market
fits are dated at the signing with an assertion, in the currency and in all three runners.
`cap_path()` gives ceilings as knowable at a decision date with 3% growth beyond; value and cost
both discounted at 3%; the D24 cancellation is demonstrated in the check suite. **Known gap:**
the announced 2026-27 and 2027-28 ceilings are absent from source and extrapolate instead.
Check suite 11 of 11. Items 6 and 7 remain.

**Change log 2026-09-15b (continued) — item 6, the production comparator.**
`production_adapter.ProductionChain` added: imports production's locked aging curve, decay path,
hazard table and survival convention rather than reimplementing them; built through `__new__` to
skip the contract-spine read the projection path never uses. Requires `.env` and
`30_OUTPUT/WAR_with_age.csv` from `age_join.py`, and refuses rather than falling back. **The
rebuild beats the live chain by 13.2% to 16.4% in mean absolute season-WAR error, against 17.6%
to 46.1% versus the flat benchmark. The advantage narrows with the horizon rather than growing;
the growth was the benchmark's missing aging path.** Old-player result survives: 53.8% at 34 and
over against the live chain. Benchmark renamed "flat benchmark"; the Phase 0 log line, the
module docstring and both affected reports corrected with dated notes. No production file
changed. Check suite 12 of 12.

**Change log 2026-09-15b (continued) — item 7, the development rerun.**
Three forecasts scored on identical development rows; results in
`40_DOCS/model_evidence/Repaired_Chain_Development_Results.md`. Gain over the live chain is 13.2% to
16.4% by horizon, concentrated by age (2.6% at 22 and under, 53.8% at 34 and over) and by level
(28.7% below replacement, 10.9% at three wins). **Two residuals recorded as open: the star
residual is INVERTED rather than fixed, from +0.68 over-projection on the live chain to -0.57
under-projection on the rebuilt one, 16% smaller and opposite in sign; the young-player
under-projection is improved from -0.39 to -0.25 with a 2.6% error advantage that is close to
nothing.** Do not add flexibility to chase the star residual without re-reading its sign. Repair
items 1 to 7 complete; check suite 12 of 12.

**Change log 2026-09-15b (final) — the repair report.**
`40_DOCS/model_evidence/Review_Repair_Report.md` written, closing the nine findings. Two corrections it
forced: the stress battery and the item 7 rerun both used the earlier leader while the register
records the hinge-and-evidence variant as adopted, now corrected in both (agreement to the third
decimal, no conclusion changed); and the new age-coverage guard would have aborted
`repair_checks.py` on a thin checkout, so the suite now builds with the guard disabled, reports
coverage, and skips the extrapolation check when the age join is too thin to measure a decay
rate. Verified at 11 passed 1 skipped on the thin join and 12 of 12 on the full one.

**Change log 2026-09-15b (final) — the verification, and a reversed subgroup claim.**
The repair report was reviewed; six further defects found, four P1, all repaired. Adapter now
calls production's `anchor()` and `multiplier()` rather than reimplementing them (266 negative
anchors, 120 unanswerable subjects, both reproducing the verification). **Corrected headline: the
rebuilt chain beats the live chain by 14.4% at the valuation season and 8% to 9% from one season
out, not 16.5% to 13.3%. The 28.6% below-replacement gain was the adapter's own defect and is
2.6% correctly measured; young players move from a 2.4% gain to a 0.4% loss; the old-player
result holds at 43.1%.** Also repaired: cap-share denominator dated at signing (31 pre-table
signings dropped and counted), discounting from the signing on both sides, extrapolation made
invariant to the requested horizons and subjects, entry points made runnable, market seal
requires a written reason. Check suite 12 rewritten as a row-by-row parity check against
production's methods; suite now 14 of 14. **The rebuild is an old-player fix and should be
described as one.**

**Change log 2026-09-15b (final, second verification) — three more repaired.**
Reviewed at `0e70d4b`; forecast results and production parity reproduced independently, so the
corrected headline stands. Named-player runner rewritten onto the repaired valuation path (dated
currency, signing-dated cap path, discounting from the signing, live chain as comparator);
**20 of 32 named cases are no longer showable because the first priceable signing is 2017-10-02
under signing-dated training, the 2016 group included.** Extrapolation now runs from the model's
own last fitted horizon rather than the caller's, so it is invariant to the requested endpoint
and serves a lone extrapolated year. Attachment horizon ceiling removed; uncoverable contracts
written to `attach_forecasts_rejected.csv` with a reason. Suite at 15; both new checks fail on
the preceding commit.

**Change log 2026-09-15b (third verification) — one price line, and clean empty batches.**
Named-player comparison now fits one reference currency per signing quarter, on the rebuilt
forecasts, and applies it to both columns; previously it fitted separately per forecast table and
differed in all 18 comparable quarters. **Effect: the live column moves $8.26M on average and
$19.18M at most, the rebuilt column not at all, and the correction runs against the rebuild,
which is the more conservative chain once both are priced on one line.** Attachment now returns
an empty result with its rejection report for an all-rejected or empty batch instead of raising.
Runner docstring corrected. Suite at 17; both new checks fail on the preceding commit.

### Change log, 2026-09-23 (goalie adoption and skater contract review)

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

### Change log, 2026-09-23 (skater signing-date closure)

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

Independent dollar rerun: leader RMSE $3.534M, status only $3.518M; bias
-$0.597M to -$0.549M, MAE $1.679M to $1.681M. Status only wins 1,999/2,000
primary and 2,000/2,000 sensitivity career resamples. The printed primary 100%
is rounded, not literally every draw. Recommendation remains provisional
status-only adoption on the declared squared-error score, followed by integration.

### Change log, 2026-09-23g (skater leader: contract status adopted provisionally)

**Adopted provisionally:** the skater leader is `A1HingeExposureStatus` (`ability_forecast.py`
v2.0): the previous leader with visible contract status in participation, the period indicator
excluded, contract state read at the signing for valuation. Basis: the matched test and its closure
review (squared dollar error lower in 1,999/2,000 player-resamples on the primary line, 2,000/2,000
on the sensitivity line; absolute dollar error slightly worse, $1.681M against $1.679M). Switch:
`run_npv_simulation.LEADER` (v2.4); `PRIOR_LEADER` keeps the no-contract model. Reversible in one
line. The goalie decision stays closed.
- `forecast_blocks` now reads contract state at each signing, like `attach_forecasts`; check 43
  (`repair_checks.py` v3.2) drives both callers; a page-dated mutant fails. Suite 43/43.
- Downstream rerun: path simulation, control years, goalie price line, goalie control years.
  Results in `Skater_Contract_Test.md`, "Downstream, after adoption".
- New finding and open decision: contract status enters participation only at horizons with
  training support, so long terms fall back to the no-contract forecast past it (a cliff);
  15 of 1,217 simulated terms cannot reproduce their marginals.
- State files: PROJECT_STATE, WORK_QUEUE, STANDING_FLAGS top entries; WORK_QUEUE decision items
  marked resolved; new standing flag on horizon-dependent feature support.

### Change log, 2026-09-23 (contract-status adoption review)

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

### Change log, 2026-09-23h (status-adoption review repairs)

Review of `7fee59b` (`acc4a33`, merged): keep the provisional contract-status leader; repair the
valuation chain, the missing-history diagnostic and the clipping claim; score the cliff sensitivity.
- `run_valuation_sensitivity.py` v2.1 takes `LEADER`/`PRIOR_LEADER` from `run_npv_simulation`; tiers
  cut on the adopted model (declared), previous membership printed beside it. `run_npv_simulation.py`
  v2.5 and `run_valuation_integration.py` v1.3 record and check the model class by name. Leakage,
  stress, uncertainty, coverage and player-comparison runners take `LEADER` from the switch.
- `participation_model.py` v1.8: a subject without an anchor gets NaT, not `int(NaN)`; adds
  `status_last_horizon` and `predict_carried`.
- `ability_forecast.py` v2.1: `_part_predict` hook; `A1HingeExposureStatusCarry` (sensitivity).
- `run_skater_contract_test.py` v1.2: scoring parameterised (defaults reproduce the recorded run);
  exact resample counts. `run_status_carry_sensitivity.py` v1.0 (new).
- `repair_checks.py` v3.3: checks 44 and 45. Suite 45/45.
- Withdrawn: "every downstream runner was rerun" (the market comparison was not); the 0.014 WAR
  clipping figure (simulation noise; exact 0.000415).
- Not adopted: carrying status past its support (worse on both primary scores). Baseline unchanged.
  The method carries the whole last supported fit, so its loss does not reject every extension of the
  status effect alone.
- CLAUDE.md: two rules (search for the old value by name when a default changes; exact effects, not
  simulated gaps).

### Change log, 2026-09-23 (contract-status adoption closure)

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

### Change log, 2026-09-24 (status-adoption review closed)

Closure review `3542bd3` merged: the adoption review closes; provisional status-only leader retained;
carried version a tested sensitivity. Reporting corrections: 28 up and 1 down (not "all upward");
clipping average among the 18 affected terms; the carried method's loss does not reject every
status-effect extension. CLAUDE.md: two rules. Next: star forecast residual.

### Change log, 2026-09-24b (star residual located)

The star residual is in the aging walk, not the valuation-season fit: the three-win tier's rate is
right at the valuation season and walked down ~0.27 a season against ~0.09 observed. Scored three
single changes to the adopted leader (`ability_forecast.py` v2.2; `run_star_residual.py` v1.0):
survivors-only curve, no level terms, per-season regression. No level terms fixes most of the star
tier (five-season rate miss −0.92 to −0.26) and breaks the lowest tiers; none separates on pooled
season WAR squared error or contract dollars. Nothing adopted; no combination scored (no single
improved a primary score). Report: `40_DOCS/model_evidence/Star_Residual.md`. State files and WORK_QUEUE
sequence item updated.

### Change log, 2026-09-23 (star residual review)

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

### Change log, 2026-09-24c (star residual review applied)

Review `e7a4979` merged. `aging_additive.py` v1.1: `sample` option, optional level knot, fit
fingerprint; the comment about unlagged pairs corrected. `ability_forecast.py` v2.3:
`A1StatusNoLevelAgingMatched`, `A1StatusAgingLevelHinge`; the unmatched no-level class's docstring
corrected. `repair_checks.py` v3.4: check 46; suite 46/46. `run_star_residual.py` v1.1. Withdrawn:
"one change" for the unmatched no-level candidate. Neither new candidate adopted. CLAUDE.md: rule on
formula changes that change the sample.

### Change log, 2026-09-24 (matched-aging closure)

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

### Change log, 2026-09-24d (star residual v1.2)

Review `82e9db8` merged (sample-matching repair closed). `aging_additive.py` v1.2 (`multi` level
mode; docstring claims on unlagged pairs and lagged-noise independence corrected);
`ability_forecast.py` v2.4 (`A1StatusAgingMultiLevel`); `repair_checks.py` v3.5 (check 46 covers
it); `run_star_residual.py` v1.2. The multi-season level is worse for stars and overall; not
adopted. Report file list, hinge wording and the runner's 1.06 figure corrected.

### Change log, 2026-09-24 (multi-season aging review)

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

### Change log, 2026-09-24e (star walk diagnostic)

Review `a9e039c` merged. Corrected: the star tier's definition (60/40 two-season total with
fallbacks, `forecast_harness.subjects_at`) in `Star_Residual.md`; "rejects this explanation" narrowed
to "rejects this repair" there and in the state files and session log. New
`run_star_walk_diagnostic.py` v1.0 (hindsight; frozen page fits; three arms on common rows and
weights; comparison groups; full cohort). CLAUDE.md: the group-definition example added to the
read-the-code rule; a rule against two-way diagnostic verdicts. No model changed.

### Change log, 2026-09-24 (star-walk diagnostic review)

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

### Change log, 2026-09-24f (star residual v1.3)

Review `6a14784` merged. `aging_additive.py` v1.3 (`sustained` option); `ability_forecast.py` v2.5
(`A1StatusAgingSustained`); `repair_checks.py` v3.6 (check 46 covers it); `run_star_residual.py`
v1.3 (every tier and horizon). Worse on every declared score; not adopted. `Star_Residual.md`: the
diagnostic's unit counts, career-resampled interval and survivor-selection qualification; v1.3
section; file list. CLAUDE.md: rule on reporting independent units behind a row count.

### Change log, 2026-09-24 (sustained-quality review)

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

### Change log, 2026-09-24g (star residual closed as a limitation)

Review `ebc9f9b` merged. `aging_additive.py` v1.4 (`recency_halflife`; rows-only fingerprint and
fitted weights recorded); `ability_forecast.py` v2.6 (`A1StatusAgingRecency`); `repair_checks.py`
v3.7 (check 46 asserts the recency fit's rows and declared weights; a half-life-4 mutant fails; suite 46/46);
`run_star_residual.py` v1.4. Recency weighting slightly worse; not adopted. **Decision recorded:** the
star residual is retained as a stated, quantified limitation of the adopted leader (standing flag
added); reopen only on new evidence for a specific repair. `Star_Residual.md` corrections (absolute
error; horizon-pattern inference; sustained construction scope) and v1.4 section. CLAUDE.md: the
universal-word rule's recurrence; rule against reading a cause off a horizon pattern.

### Change log, 2026-09-24h (star definition tested)

Thomas raised that the 3+ cut-off had never been tested. New `run_star_definition.py` v1.0 (reads
existing harness rows; no model changed): nine definitions declared before the run; membership,
the miss across the level range, headline figures and all eight candidates' star-group verdicts.
Three wins ≈ top 3% per page, inside the top-5% zone where the miss steps up; the headline's size
depends on the cut-off, its direction does not; six of eight verdicts unchanged, no adoption
decision affected. Report: `40_DOCS/model_evidence/Star_Definition.md`. Proposed (pending Thomas): keep three
wins and report the top 5% and top 2% beside it.

### Change log, 2026-09-24 (recency review closure)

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

### Change log, 2026-09-24i (star work closed; star definition decided)

Review `d320439` merged: recency results reproduce; the star investigation closes as a measured
limitation; proceed to Phase 5 acceptance. Corrected: the star tier's season-WAR miss one season out
is 0.42 (0.17 is the valuation season) in `Star_Residual.md`, the state files and the standing flag;
the limitation now says it warrants scrutiny of star-contract valuations without establishing a
dollar under-valuation of each contract. **Decision (Thomas):** three wins kept as a tested,
reasonable star measuring stick; results recorded in `Star_Definition.md`; no extra reporting
convention. CLAUDE.md: rule on copying figures with their row labels.

### Change log, 2026-09-24j (Phase 5 acceptance: skater dollar scoring)

New `dollar_scoring.py` (scoring helpers moved unchanged from `run_goalie_control_years.py`, now
v1.5, which reproduces its recorded run exactly); `run_npv_simulation.py` v2.6 (`point_valuation`
extracted unchanged); new `run_skater_dollar_scoring.py` v1.0; `repair_checks.py` v3.8 (check 47; suite 47/47).
Adopted leader wins dollar squared error on point and simulated valuations against the previous
leader, loses simulated absolute error; its simulated distribution passes the pooled calibration
tests. Report: `40_DOCS/model_evidence/Skater_Dollar_Scoring.md`. No model changed.

### Change log, 2026-09-24 (Player acceptance review)

**Player acceptance review, 2026-09-24:** `01e78a9` supplies the remaining
skater simulation dollar scoring. Suite 47/47; primary error table and all
comparison counts reproduce on 1,176 ended contracts / 767 players. Point
values match the previously reviewed integration to $1.49e-08. Two bounded
scoring repairs remain: the shared-target guard must check player and date
identity before reusing reference inputs; monetary calibration must recognise
ties at a declared dollar precision (17 contracts affected by floating-point
comparisons). The corrected calibration retains the qualitative conclusion.
No new forecast experiment is requested. Close the Player Model candidate after
these repairs and verification; adoption for the thesis remains a later decision
when separate Picks and Prospects Model work resumes. See
`40_DOCS/model_evidence/reviews/Player_Acceptance_Review_Codex.md`.

### Change log, 2026-09-24k (acceptance repairs; scorecard; Phase 6 set aside)

Review `674fe67` merged. `dollar_scoring.py`: field-by-field identity guard and independent targets;
declared monetary precision for calibration; point-only forecasts supported. `repair_checks.py` v3.9:
check 47 extended, check 48 new; suite 48/48. `run_skater_dollar_scoring.py` v1.1 (`price_and_simulate`);
valuations identical after the repair, calibration refreshed. New `run_model_scorecard.py` v1.0 and
`Model_Scorecard.md`. `run_stress_tests.py` v1.3 and `run_bakeoff.py` comment: the comparator is the
flat benchmark, not the live chain (a summary had called it "production's forecast"; corrected in
`Skater_Contract_Test.md` and the 2026-09-23 log). **Decision (Thomas): Phase 6 is not part of the
player-model rebuild; the rebuild ends at Phase 5 and a scorecard decision follows.** Pending
(Thomas): which player model to commit to; recommended: the adopted candidate. CLAUDE.md: three rules.

### Change log, 2026-09-24 (Player candidate acceptance closure)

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

### Change log, 2026-09-24l (player candidate closed; scorecard corrected; decision deferred)

Review `57d0be8` merged. **Decision recorded: the Player Model candidate closes at Phase 5 with its
recorded limitations (star under-forecast at long horizons, vendor-snapshot completeness assumption,
pooled-only calibration, no clean holdout); the choice between it and the current model is deferred
until the Picks and Prospects Models resume.** `run_model_scorecard.py` v1.1: production's answerable
sample for season forecasts (35,878 of 40,510) and contract dollars (1,111 of 1,176), the latter on the
fitted line, not a refit; `production_answerable` column in `model_scorecard_dollars.csv`. Results
reproduce the review (season RMSE 0.9129 vs 0.8640; dollar RMSE $3.648M vs $3.614M, 1246/2000 against
the review's 1245 from its faster resampler). `Model_Scorecard.md` corrected on six points (fallback
rows, "sealed", pooled calibration, RMSE vs MSE, B's dollar absolute error, reconciliation split) and
its recommendation narrowed. PROJECT_STATE / WORK_QUEUE / STANDING_FLAGS: pending-decision wording
replaced by the deferral. CLAUDE.md: fallback rows as a comparator's forecast; sealed holdout, pooled
calibration and naming the metric behind a percentage.

### Change log, 2026-09-24m (decision brief)

New `40_DOCS/model_evidence/Skater_Model_Decision.html`, a short page for the deferred choice between the
current skater chain and the rebuilt model: the seven steps side by side, what each replaces, the
corrected scorecard figures, limitations and options. Written from the scripts. No state change.

### Change log, 2026-09-24 (Player decision guide)

Created an illustrated HTML guide in 50_REBUILD/docs at Thomas's request for
clearer explanation of the previous model's problems and the rebuild's
responses. Three sections: paired flowcharts, five issue/response comparisons,
and evidence/limits for the adoption decision. Uses the production-answerable
samples (35,878 season rows; 1,111 ended contracts), distinguishes forecast
accuracy from full-chain valuation validity, and retains goalie/RFA/snapshot
limitations. Production and candidate mechanisms checked against code and the
completed acceptance audit. Browser layout inspected; no horizontal overflow.
Print styling supplied, physical print pagination not independently verified.
No new statistical run, production change, or adoption decision. Project state
and session record updated; existing explainers left unchanged.

### Change log, 2026-09-25 (aging walkthrough)

Built `20_CODE/valuation_walkthrough.py` v1.0 for the three-forward aging
walkthrough agreed after the September 25 working session (Thomas's scope:
O'Reilly, Kadri and Pacioretty; Excel plus optional explainer; aging only;
look-ahead flagged in prose). No locked decision touched; production code and
outputs unchanged. Corrected three session explanations against the code: the
yardstick is one pooled all-age median, 0.61 is the weight at one yardstick,
and the season-before fallback is the target's D21 base-age rule. A workbook
precedence bug (Excel's -x^2 = (+x^2)) was caught by the new Excel-rules guard
before any output was used. Verified on practice ages only; real run and
explainer open (WORK_QUEUE). Queued, not decided: per-82 starting level, CBA age
date, 50/30/20 weighting. PROJECT_STATE, WORK_QUEUE, MANIFEST and the session
log updated.

## Thesis scope discussion, 2026-09-24

Thomas asked whether the Player Model work has become too complex for a
Master's thesis, what a minimum viable project needs, and whether to retain
existing machinery. Applied the installed council skill: five independent
perspectives, five anonymous-response peer reviews, and root synthesis (batches
under the three-worker limit). Advisory report and full transcript saved in
40_DOCS/model_evidence/council-report-2026-09-24-thesis-scope.html and matching
council-transcript file. No new empirical run or model adoption.

Recommendation: freeze further player optimization; define a bounded complete
cross-asset study and choose the player implementation on validity and remaining
integration/documentation cost. Preserve all assets in included trade packages;
do not silently omit rights or prospects. Common information dates, currency,
control horizons, costs, and expectations remain necessary. Better development
forecasts do not establish global superiority or trade mispricing. Actual
submission deadline, coverage feasibility, and supervisor minimum remain to
be established. No changes to locked scope, work queue, or adoption status.

### Change log, 2026-09-25b (branch integration)

Reviewed each GitHub branch against main. To merge: the rebuild branch, the aging walkthrough, the
plain-language overview, and the two 2026-09-14 sessions (elite aging audit; cap inflation and the
g/rho flag). Already merged: three branches, plus one contained in the rebuild branch. Not merged:
the pre-migration history (three CLAUDE.md rules ported instead) and the unpinned third-party plugin
(opt-in). New `integrate_branches.py` builds and checks the result locally and pushes to main only
with `--push`. No model, state figure or locked decision changed.

### Change log, 2026-09-25c (main integrated; session close)

`main` now carries the rebuild branch, the aging walkthrough, the plain-language overview and the two
2026-09-14 sessions (pushed by `integrate_branches.py` v1.2, `ded9e18`). PROJECT_STATE and WORK_QUEUE:
integration entry, with the MANIFEST.csv re-audit as the open item. CLAUDE.md: one rule on commands
handed over for the Windows laptop. No model, state figure or locked decision changed.

### Change log, 2026-09-25d (manifest re-audit; repository tidy; branch clean-up)

`MANIFEST.csv` reconciled against the tracked tree (from Thomas's uploaded copy, identical to main's):
196 rows to 369. 41 git rows already correct; 96 updated (42 files whose content changed since their
row was written, 53 rows still carrying pre-2026-09-14 machine sizes, and the manifest's own row); 1
dropped (`00_Immediate_Work.md`, archived); 174 added (138 under `50_REBUILD`, now in scope; 27 under
`00_STATE`, mostly session logs; 7 under `40_DOCS`; 2 under `20_CODE`); 1 path corrected (the
2026-09-14d session log); 58 `dropbox`/`local` rows untouched. PROJECT_STATE's manifest section records
the extended scope and the dating rule for updated rows. `env` and `debug.log` untracked and ignored.
`sessions/2026-09-11e.md` preserves the Doc 2 review log from the retired pre-migration branch.
Branch deletions were refused to the cloud session (HTTP 403) and handed to Thomas. CLAUDE.md: one
rule on asking for decisions in plain terms. No model, state figure or locked decision changed.


### Change log, 2026-09-28 (aging hand-set choices, both models)

New test scripts `25_TESTS/aging_arbitrary_choices_test.py` v1.0 and
`50_REBUILD/code/run_aging_choices_test.py` v1.0; `50_REBUILD/code/aging_additive.py` v1.5 (degree,
age band and pair-weight options; defaults reproduce the committed curve, asserted on every
development page). Report `40_DOCS/model_evidence/Aging_Choices_Test.md`; session log
`sessions/2026-09-28.md`. PROJECT_STATE and STANDING_FLAGS: result entry. WORK_QUEUE: two open items
(pre-valuation aging pool decision; age table without the Elite Prospects fallback). The inspection
ledger records the real harness runs. No model, state figure or locked decision changed.

### Change log, 2026-09-28b (older careers missing from the aging pool)

New `25_TESTS/aging_ep_pool_test.py` v1.0; `50_REBUILD/code/run_aging_choices_test.py` v1.1 (two
live-chain arms: older careers added; added plus the pre-valuation pool). The earlier arms reproduce
exactly. Report section "The missing older careers" in `40_DOCS/model_evidence/Aging_Choices_Test.md`;
session log follow-up in `sessions/2026-09-28.md`. PROJECT_STATE and STANDING_FLAGS: finding entry.
WORK_QUEUE: the two open items restated as a decision (pre-valuation pool, revisits D3) and a fix
(`age_join.py` path). No model, state figure or locked decision changed.

## D3 revision, 2026-09-28 — the aging curve sees only seasons before the valuation page

**Decided by Thomas, 2026-09-28.** D3 (the aging curve applied as a decay path on the raw-WAR
anchor) stands. What changes is the curve it reads: it is fitted for each valuation page on
seasons that started before that page (`AgingModel(before=t0)`, `SkaterProjector.curve_for(t0)`).
Before, it was fitted once on every season in the file. A 2018 valuation's comparables, z-score
scale, yardstick and league-average curves therefore included seasons played after 2018.

- **Why.** The back-test asks whether teams mispriced given what they could know. A curve built
  partly from later seasons did not exist on the trade date. That holds even if aging itself is
  stable across eras, because the later seasons are extra observations teams did not have.
- **Evidence** (`40_DOCS/model_evidence/Aging_Choices_Test.md`, live chain, season-WAR RMSE):
  - +1.73% on today's age table;
  - +0.84% once the Elite Prospects ages are restored;
  - the revision together with those ages is 0.56% below the pre-revision chain.
- **Sensitivity.** The whole-file fit is kept as a reported sensitivity (`curve_for(None)`), not the
  specification.
- **Not covered.** The exit hazard, which is also fitted on every season, is not part of this
  revision (open).

**Age join fix, same day.** `age_join.py` reads `SOURCE_DIR/ep_birthdates.csv` first and stops if
no Elite Prospects file is found. The old `OUTPUT_DIR/ep_out/` path had skipped Pass 4 silently
since the 2026-07-30 migration.

### Change log, 2026-09-28c (D3 revision coded; age join fixed; weights swept)

Code:
- `aging_curve.py`: `before=`.
- `skater_forward_projection.py` v1.4.
- `rfa_terminal_value.py` and `pipeline_experiment.py`: page passed or named.
- `age_join.py`: EP path.
- `valuation_walkthrough.py`: stops until rebuilt per page.
- `production_adapter.py` v1.2; `review_latest_pass.py`.
- `run_aging_choices_test.py` v1.2: adopted production equals the tested arm exactly.

New test: `25_TESTS/aging_weight_sweep_test.py` v1.0. Report sections "Group weights, swept" and
"Adopted 2026-09-28".

State files:
- PROJECT_STATE: top entry and inventory lines for the four changed scripts.
- STANDING_FLAGS: top entry.
- WORK_QUEUE: the laptop re-run, the walkthrough rebuild and the exit hazard.

D3 is revised as above. No other locked decision changed. The chain was not re-run here: it needs
the contract export.

### Change log, 2026-09-28d (age join re-run verified; wrong fuzzy birthdates found)

`age_join.py` was re-run on the laptop and verified here against the previous table and the
rule-built table (identical on all 17,112 aged rows). Found, pre-existing: Pass 2's fuzzy match
gave 10 players another player's birthdate through a shared identifier (43 season rows, 25 with
20+ games). Session log and WORK_QUEUE updated. No code, model or locked decision changed.

### Change log, 2026-09-28e (sibling birthdates corrected in the age join)

`age_join.py`: Pass 5 applies ten birthdates hand-verified by Thomas (Rick Nash, Marcel Hossa, Jared
Staal, Taylor Pyatt, Brett and Brody Sutter, Mark Cullen, Patrick Holland, Chris Brown, Jeff
Schultz) and clears their borrowed identifiers. A guard stops on any identifier shared by names not
declared as one player. Simulated on the laptop's table: 43 rows change, all belonging to the 10.
Session log and WORK_QUEUE updated. No model or locked decision changed.

### Change log, 2026-09-28f (player chain re-run on the revised code)

The laptop re-ran the six player-chain scripts with the D3 revision and the corrected age table.
Guards and counts are as recorded. NPV p10 -$7.80M to -$8.10M; median +$0.29M to +$0.28M. The
figures are in PROJECT_STATE and the session log. No further code or decision change.

### Change log, 2026-09-28g (exit hazard window tested; spine comparison script)

New `50_REBUILD/code/run_exit_hazard_window_test.py` v1.0 and report
`40_DOCS/model_evidence/Exit_Hazard_Window_Test.md`: the pre-valuation hazard (expanding from 2007) is more
accurate than production's 2018-2024 table on the harness. New read-only
`20_CODE/npv_spine_compare.py`. PROJECT_STATE, WORK_QUEUE and the session log are updated. Nothing
adopted.

## D18 revision, 2026-09-28 — the skater exit hazard sees only exits before the valuation page

**Decided by Thomas, 2026-09-28.** D18 (exit hazard estimated from the panel; quality x age;
survival on the value side under D16(i)) stands. What changes is the window of the skater table.
It is fitted for each valuation page on transitions 2007 to two seasons before the page
(`exit_hazard.pre_valuation_window`, `NPVEngine.h_sk_for`). Before, one table on 2018-2024 served
every page, so a 2018 valuation read exits from 2019-2025 (review item 5.1).

- **Why the window can start in 2007.** The 2018 start rested on the age join missing the pre-2018
  retirees. Since 2026-09-28 the join carries the Elite Prospects ages (99.9% of rows).
- **Evidence** (`40_DOCS/model_evidence/Exit_Hazard_Window_Test.md`, harness, development pages):
  - Brier 0.2143 against 0.2275, season-WAR RMSE 0.8591 against 0.8619, both lower in 2000 of
    2000 resamples.
  - An all-seasons arm shows both the added history and the removed future lower the error.
- **Not covered.** The goalie table (untested) and the D14(c) control-year chain (never used the
  hazard) are unchanged.

### Change log, 2026-09-28h (D18 revised; contract comparison recorded)

Code:
- `exit_hazard.py`: window rule.
- `contract_npv.py` v1.5.
- `pipeline_experiment.py`: pinned to the pre-revision table.
- `production_adapter.py` v1.3; `run_exit_hazard_window_test.py` v1.1.

Report section "Adopted 2026-09-28". Laptop contract comparison recorded in the session log.
PROJECT_STATE, WORK_QUEUE and STANDING_FLAGS updated. D18 revised as above; nothing else locked
changed. `contract_npv.py` and the panel are owed a laptop re-run.

### Change log, 2026-09-28i (per-page skater hazard live)

The laptop re-ran `contract_npv.py` v1.5 and the panel. Guards are as recorded. 1,359 contracts
moved, net -$188.1M; the terminal part and goalies did not move. Figures are in PROJECT_STATE and
the session log. No code or decision change.

### Change log, 2026-09-28j (two birthdates; goalie exit risk blocked; changes document; merge to main)

`age_join.py`: two Elite Prospects overrides (Alex Picard F 1985-10-09; Mikko Lehtonen F
1987-04-01). The goalie exit risk is blocked on goalie birthdates for pre-2018 retirees. New
`40_DOCS/Model_Changes_September_2026.md`. The day's branch is merged into `main`. PROJECT_STATE,
STANDING_FLAGS, WORK_QUEUE and the session log are updated. No locked decision changed beyond the
D3 and D18 revisions already recorded.

### Change log, 2026-09-28k (stock-take; draft and prospect decisions; EP pull widened; documentation)

Session `sessions/2026-09-28b.md`. Decisions D29-D32 recorded above (break-test bands; own-slot
convention for unknown picks; conditional picks convey; EP pull widened); future-pick premium left
open; player-model choice deferred to the next supervisor meeting.

Code:
- `ep_extract.py` v3.0: 34 leagues, seasons from 2006-07, a draft pass, bios for drafted players;
  prints SCRIPT_VERSION. Draft pass run (4,765 picks).
- New `ep_nhl_bridge.py` v1.0: EP id to NHL id by draft slot plus PuckPedia pairs; 2,232 of 2,233
  agree. Proposal, not adopted.
- Recreated `slot_curve.py` v2.0 and `future_pick_premium.py` v2.0 (July versions not found
  anywhere). The sample reproduces 119/56/39/35/17; per-trade values and the 0.735 correlation do
  not.
- `skater_forward_projection.py`: comment only (the superseded rate at the top of the file was
  labelled "locked"). No behaviour change.

Verified, no change: the draft linkage and curve re-run to identical hashes.

Documents: `01_Draft_Model_Sequence.md` and `02_Prospect_Model_Sequence.md` rewritten. CLAUDE.md:
the stale skater rate replaced; two rules added. PROJECT_STATE refresh: Generated moved to
2026-09-28; inventory and pending list reconciled; Docs 1-5 read-through and pagination items
dropped (Thomas: long overtaken). STANDING_FLAGS: goalie birthdate count corrected (98 missing,
not 109), with a tested NHL API route; PuckPedia's Nick Henry id; Tyler Vesel's duplicate EP
profile. WORK_QUEUE: new top entry. MANIFEST.csv: new and changed tracked files.

### Change log, 2026-09-28l (EP pull fixed for pandas 3)

`ep_extract.py` v3.1: league pages read by the script itself; the package's clean-up fails under
pandas 3. Verified on six league-seasons and the full write path. CLAUDE.md: one rule. Session log,
PROJECT_STATE, WORK_QUEUE and STANDING_FLAGS updated. No decision changed.

### Change log, 2026-09-28m (dashboard launcher)

Session `sessions/2026-09-28c.md`. New `dashboard_refresh.py` v1.0 and `Open-Dashboard.cmd`: re-run
every script the dashboard reads (contract spines, age join, both value engines, the three guard
runs, contract NPV, panel), then build and open the dashboard. A step passes only on exit 0, no
guard-failure line, and its own files rewritten in this run; the launcher stops if GitHub is ahead.
`player_dashboard.py` v1.2 embeds the run record (valuation unchanged). `join_clauses_to_spine.py`
reads the clause scrape from `SOURCE_DIR` first (spines byte-identical). Scratch-folder test: 10 of
10 steps, 7.1 minutes; only the 5 age rows of the two pending birthdate fixes differ from the
accepted run, moving 1,358 contracts by net -$85,592. Live outputs not refreshed. CLAUDE.md run
section, PROJECT_STATE, WORK_QUEUE and MANIFEST.csv updated. No decision changed.

### Change log, 2026-09-28k (aging method head-to-head)

New `50_REBUILD/code/run_aging_method_test.py` v1.0 and report `40_DOCS/model_evidence/Aging_Method_Test.md`.
The fitted equation beats the comparables on most players' rates; the comparables beat it on 3+ win
players; season WAR cannot separate them. Nothing adopted. PROJECT_STATE, WORK_QUEUE and the session
log are updated.

### Change log, 2026-09-28l (piece-by-piece comparison; documents)

New `50_REBUILD/code/run_step_attribution.py` v1.0 and report `40_DOCS/model_evidence/Step_Attribution.md`:
the rebuilt forecast against the current model as it now runs, with each piece swapped in alone.
Three Claude Docs written for Thomas. The 2026-09-24 page `Skater_Model_Decision.html` is recorded as
misstating the participation event (10+ games; the code uses one). Nothing adopted; no locked
decision changed. PROJECT_STATE, WORK_QUEUE and the session log are updated.

### Change log, 2026-09-30 (the current model with every listed fix)

New `50_REBUILD/code/obvious_fixes.py` v1.0, `run_obvious_fixes_test.py` v1.0 and
`run_dollar_rescore.py` v1.0, and report `40_DOCS/model_evidence/Obvious_Fixes_Test.md`. The current model
with the listed fixes and its comparables aging ties the rebuilt model on season WAR. The dollar
re-score is written and owed on the laptop. Nothing adopted; no locked decision changed.
PROJECT_STATE, WORK_QUEUE and the session log are updated.

### Change log, 2026-09-30b (star bias candidates; branch merged to main)

The branch was merged into `main`, keeping both sides of the state-file conflicts; the session letters
2026-09-28k and 2026-09-28l were used on both sides for different entries. New
`50_REBUILD/code/star_candidates.py` v1.2 and `run_star_bias_test.py` v1.2, and report
`40_DOCS/model_evidence/Star_Bias_Test.md`. `run_dollar_rescore.py` is now v1.1 with change G added. Nothing
adopted; no locked decision changed. PROJECT_STATE, WORK_QUEUE and the session log are updated.

### Change log, 2026-09-30c (exit-risk separation fix)

`20_CODE/exit_hazard.py` v1.3: a window with a quality or age level that has no exits (or no stays)
is fitted with Firth's penalty. This extends the D18 revision to pages 2010-2016, which production
never values and the rebuild's harness and dollar scoring do. No table production values changes.
The four affected rebuild reports carry correction notes. CLAUDE.md gains a rule on shortened
estimation windows. PROJECT_STATE, WORK_QUEUE and the session log are updated.

### Change log, 2026-09-30d (ledger merge rule; faster dollar resampling)

- `.gitattributes`: the inspection ledger merges with git's union driver, so git keeps both sides'
  appended lines.
- `50_REBUILD/code/dollar_scoring.career_bootstrap` works from per-player sums. It uses the same draws
  and gives the same shares, about 300 times faster.
- No model changed. WORK_QUEUE and the session log are updated.

### Change log, 2026-09-30e (dollar re-score results)

New report `40_DOCS/model_evidence/Dollar_Rescore.md`, from Thomas's laptop run of
`run_dollar_rescore.py` v1.1. Nothing adopted; no locked decision changed. PROJECT_STATE, WORK_QUEUE
and the session log are updated.

### Change log, 2026-09-30f (late star miss: two quality-by-age terms)

`star_candidates.py` v1.3 (participation and start level x age) and new `run_star_late_test.py` v1.0.
The report is `40_DOCS/model_evidence/Star_Late_Test.md`. Neither term improves Model 3 under the declared
rule. Nothing adopted; PROJECT_STATE, WORK_QUEUE and the session log are updated.

### Change log, 2026-09-30g (contract-status test written)

`star_candidates.py` v1.4 adds contract status as a Model 3 switch and `RebuiltStatusGamesLevel`
(Model 7). New `50_REBUILD/code/run_contract_status_test.py` v1.0 is for the laptop. Tested here:
- it refuses without the export;
- the season path runs with synthetic contracts, all guards passing;
- signing-dated participation and horizons 0-9 were checked on four pages.

The dollar part is not run. Nothing adopted. WORK_QUEUE and the session log are updated.

### Change log, 2026-09-30h (contract-status results)

New report `40_DOCS/model_evidence/Contract_Status_Test.md`, from Thomas's laptop run of
`run_contract_status_test.py` v1.0. Model 6 does not improve Model 3 under the declared rule
(1,925/2000). Nothing adopted; no locked decision changed. PROJECT_STATE, WORK_QUEUE and the session
log are updated.

### Change log, 2026-09-30i (star-miss checks; participation drift)

- `star_candidates.py` v1.5 adds participation trend and window switches.
- New `run_participation_drift_test.py` v1.0 and report `40_DOCS/model_evidence/Star_Miss_Checks.md`.
- Nothing adopted. PROJECT_STATE, WORK_QUEUE and the session log are updated.

## D33, 2026-09-30 — the player model going forward is xNPV 1

**Decided by Thomas, 2026-09-30.** It still has to go to the supervisor change by change. It
settles the item D29-D32 left deferred (the player-model choice).

**Locked decisions it revises for skaters.** The first draft of this entry said none were reopened.
That was wrong, and it was corrected the same day after reading `obvious_fixes.py`.
- **D3.** The comparable-player curve stays. xNPV 1 **adds** its yearly changes to a **fitted
  start**, where D3 multiplied the raw-WAR anchor by the curve's ratio path.
- **D12 v3.** Negative anchors are no longer projected at replacement. The start is pulled toward
  the league average by the fitted rule, then carried forward with no floor.
- **D18.** The exit-hazard survival factor is replaced by the rebuilt chance of playing: one
  probability per future season, each read directly rather than chained. It becomes the survival
  term that D16(i) puts on the value side.

**Unchanged:** the Stage 3 price per win, D11 and D17 (the 3% cap path and discount), D13 and
D14(c) (the RFA terminal value), D16(i)'s structure, the goalie branch (D19), and every draft
decision.

- **Names.**
  - **xNPV 0** is the player model as it runs today in `20_CODE/`. The harness reads it through
    `production_adapter.ProductionChain`. It is "Model 1" in the 2026-09-30 reports.
  - **xNPV 1** is the model adopted here, `50_REBUILD/code/star_candidates.XNPV1`
    (= `candidate(gp=True, contracts=True)`, v1.6). It is "Model 6" in those reports.
  - Models 2-5 and 7 stay test labels inside the reports that used them.
- **What xNPV 1 changes from xNPV 0**, read from `obvious_fixes.py` v1.0 and `star_candidates.py`
  v1.6:
  1. **Starting level.** A three-season weighted rate per 82 games (50/30/20), pulled toward the
     league average by the rebuilt model's fitted rule.
     **Corrected 2026-10-04, from `skater_forecast.py`:** the weights' decay is fitted per page from
     a grid (0.75 on the 2015 page, 0.667 on each later page, so 47/32/21, not 50/30/20), and the
     fitted start's main input is the weighted season TOTAL (`tw_WAR`); the weighted per-82 rate
     only picks the decay. The target is next season's rate per 82, weighted by its games.
  2. **Games share.** The rebuilt model's games-share forecast. It also reads the player's level
     (trailing total and its slope above one win), so a star and a depth player with the same recent
     share are no longer forecast the same share.
  3. **Chance of playing.** The rebuilt model's participation model, reading contract status the way
     the rebuilt model does: status counted only where the export's coverage is complete, and the
     before/after-2018 indicator left out.
  4. **Aging.** Still xNPV 0's comparable-player curve with its settings unchanged. It is now fitted
     per valuation page on earlier seasons, on the corrected age table. Its yearly changes are
     **added** to the rate, not multiplied. Players who left the league enter the comparables at
     replacement level for the season they missed.
  5. **Valuation date.** Every fit rolls forward page by page. In dollars, the signing-dated
     machinery values the forecast.
- **Evidence** (`40_DOCS/model_evidence/Contract_Status_Test.md`, laptop run on the merged birthdate file;
  the 35,878 rows xNPV 0 answers; player resampling, 2,000 draws):
  - **Season WAR:** RMSE 0.8614 against xNPV 0's 0.9302. The report does not count resamples for
    this pair directly. xNPV 0 had lower squared error than Model 3 in 0 of 2,000, and xNPV 1 is
    below Model 3.
  - **Contract dollars** (adopted model's price line, 1,111 contracts): RMSE $3.543M against
    $3.681M.
  - **Against the same model without contract status** ("Model 3"): season squared error lower in
    1,925 of 2,000 and Brier lower. That is **short of the declared 1,950**. Dollar squared error is
    lower in 1,931-1,975 of 2,000 across the four tables.
  - Contract status is therefore a **deliberate choice**, not a pass of the declared season rule. The
    reason: it is a small gain in the same direction on every score, and dollars are the thesis's
    currency.
- **Stated limitations carried with it:**
  - **Stars.** Over seasons 1-5 the 3+ win tier is under-forecast by -0.26 [-0.56, +0.08]. Five
    players carry it (McDavid, Draisaitl, MacKinnon, Matthews, Crosby); without them the tier is
    unbiased (`Star_Miss_Checks.md`).
  - **Late chance of playing.** Good players now stay in the league longer than the training seasons
    taught.
  - **Long deals.** Six-to-eight-year deals are under-valued: 41 contracts, bias -$5.72M against
    xNPV 0's -$4.09M.
- **Not adopted with it:** fitting participation on the last nine seasons. It was clearly better on
  season error (2,000 of 2,000) but not on Brier (1,445), so it stays a reported option.
- **Not yet done:**
  - xNPV 1 runs only in `50_REBUILD/code/`. Production (`20_CODE/`), the dashboard and
    `run_npv_simulation.LEADER` still run xNPV 0 or the earlier rebuilt model. Moving them is queued
    as its own change.
  - The 2022-2025 pages have not scored xNPV 1. They are not sealed (earlier variants examined them),
    but they are the one set this choice was not made on.

### Change log, 2026-09-30j (xNPV 1 adopted; repository audit)

- D33 recorded above: Model 6 is adopted as the player model and named xNPV 1; the current model is
  xNPV 0. Production migration, supervisor review and a single confirmation score on 2022-2025 are
  queued.
- `star_candidates.py` v1.6 adds the `XNPV1` alias. `CLAUDE.md` now says D1 through D33.
- PROJECT_STATE and WORK_QUEUE updated. The session log carries a repository audit; nothing was moved
  or deleted.

### Change log, 2026-09-30k (repository tidy; D33 corrected; xNPV 1 follow-ups prepared)

- **D33 corrected in place.** It now names the locked decisions xNPV 1 revises for skaters (D3,
  D12 v3, D18) and those it leaves unchanged. The first draft said none were reopened.
- **Repository tidy** (Thomas approved):
  - new flat `25_TESTS/` for the 29 finished tests and `integrate_branches.py`;
  - `50_REBUILD/code/reviews/` and `40_DOCS/model_evidence/reviews/`;
  - `AGENTS.md` made a pointer to `CLAUDE.md`;
  - `sync.bat`, `README_RUN_ORDER.md` and the Doc 2-5 copies deleted.
  - `run_aging_choices_test.py` is v1.3 (path to `25_TESTS/`). MANIFEST paths follow.
- **New code** (nothing adopted):
  - `run_xnpv1_holdout.py` v1.1;
  - `run_brier_gap_check.py` v1.0;
  - `25_TESTS/goalie_hazard_firth_check.py` v1.0;
  - `50_REBUILD/code/README.md`.
- **New plan:** `40_DOCS/model_evidence/xNPV1_Migration_Plan.md`.
- **Ledger:** three lines, labelled CLOUD CODE TEST, record that a code test scored the 2022-2025
  pages (STANDING_FLAGS).
- PROJECT_STATE, WORK_QUEUE, STANDING_FLAGS, session log and `CLAUDE.md` updated (two rules added).

## D33 confirmation, 2026-10-02 — the one confirmatory run on 2022-2025

**Run by Thomas on the laptop** (`run_xnpv1_holdout.py` v1.1). The rule was declared in the runner
before the run.

- **Result: xNPV 1 is CONFIRMED against xNPV 0.** On 9,063 forecasts (1,171 players, zero to three
  seasons ahead):
  - season-WAR RMSE 0.9003 against 0.9788;
  - lower in 2,000 of 2,000 player resamples on squared error, absolute error and Brier.
- **Reported, not decided: against xNPV 1 without contract status.** RMSE 0.9022; xNPV 1 is lower in
  1,999 of 2,000 on squared error and 2,000 on Brier. This supports D33's deliberate contract-status
  choice on seasons it was not made on.
- **Two qualifications. Both must travel with any report of this result.**
  1. **The pages were partly seen before the run.** A cloud code test of v1.0 scored xNPV 0 and the
     no-contract twin on them (STANDING_FLAGS, ledger lines labelled CLOUD CODE TEST).
  2. **The run used a faulty production age table.** The laptop's `WAR_with_age.csv` had birthdates
     on 70.9% of rows instead of 99.9%. Both xNPV 1's comparable-player curve and xNPV 0's exit risk
     are fitted on it (session 2026-10-02).
- **Recommended, for Thomas to confirm:** once the table is rebuilt, re-run once with `--rerun
  "production age table at 70.9% birthdates"`, under the same rule. Report both runs. The rebuilt
  table's run becomes the confirmation of record, because the fault is in an input both arms share
  and the rule does not change.

### Change log, 2026-10-02 (confirmation; age-table fault; migration decisions)

- D33's confirmation recorded above.
- `ep_age_scraper.py` retired from `20_CODE/` (replaced by `ep_extract.py`). New
  `25_TESTS/archive_from_git.py` v1.0.
- `40_DOCS/model_evidence/xNPV1_Migration_Plan.md` v2 records Thomas's three answers: production keeps its
  own copy; xNPV 0 and `50_REBUILD/` go to the archive; the valuation season's chance of playing
  comes from the forecast. Still owed: the floor spread, and where the evidence documents and the
  ledger live.
- PROJECT_STATE, WORK_QUEUE, STANDING_FLAGS and the session log `sessions/2026-10-02.md` updated.

### Change log, 2026-10-02b (laptop age table rebuilt; coverage guard)

- The laptop's production age table was never rebuilt after 2026-07-28 ("reverted" corrected).
  Rebuilt to 99.94%; xNPV 0's laptop Brier is now 0.1917, the cloud's.
- `production_adapter.py` v1.4 refuses an age table under 99% birthdate coverage.
- The re-runs on the rebuilt table (contract-status test, the confirmation with `--rerun`, the
  dashboard) are still owed. Decision 3 is still owed.
- Session log, PROJECT_STATE, WORK_QUEUE, STANDING_FLAGS and the migration plan wording corrected.

### D33 evidence on the rebuilt age table, 2026-10-02

- **Contract-status test v1.1.** On the rebuilt table (99.94% birthdates) xNPV 1 beats the same
  model without contract status in **1,985 of 2,000** player resamples on season-WAR squared error.
  That **meets the declared 1,950**. On the faulty table it was 1,925, and D33's "deliberate choice,
  not a pass" was written from that figure. On the rebuilt table it is a pass. Brier: never higher
  (0 of 2,000). Dollar squared error: lower in 1,979-1,997 of 2,000 across the four tables.
- **Confirmation of record (re-run on the rebuilt table, per the recommendation above):** xNPV 1
  0.9001 against xNPV 0's 0.9724, lower in 2,000 of 2,000. **CONFIRMED.** The first run (0.9003 /
  0.9788) is reported beside it. The pages were partly seen beforehand (STANDING_FLAGS).
- **Migration decision 3 (Thomas):** the league-minimum floor's spread comes from xNPV 1's own
  WAR-if-plays misses, the valuation season included (`skater_forecast.WAR_IF_PLAYS_MAE`).

### Change log, 2026-10-02c (re-runs; xNPV 1 promoted into 20_CODE)

- D33 evidence and confirmation of record recorded above.
- **Promoted (migration step 1):**
  - new `20_CODE/skater_forecast.py` v1.0 and `forecast_config.py` v1.0;
  - production copies of `player_season_table`, `information_set`, `contract_source`,
    `participation_model` and `forecast_harness`;
  - `production_adapter.py` v1.5.
  New `25_TESTS/xnpv1_promotion_check.py` v1.0. Nothing is wired into `contract_npv.py` yet: the
  pipeline still prices on xNPV 0.
- Migration plan v3. Session log, PROJECT_STATE, WORK_QUEUE, STANDING_FLAGS and `CLAUDE.md` updated.

### Change log, 2026-10-02d (promotion verified on the laptop; season date; documents moved)

- `xnpv1_promotion_check.py` passed on the laptop with the real export (every gap 0).
- `information_set.py` v1.1: the 2025-26 season ended 16 April 2026 (Thomas).
- The rebuild documents moved to `40_DOCS/model_evidence/` and the ledger to
  `00_STATE/inspection_ledger.csv` (Thomas). Configs, `.gitattributes`, `CLAUDE.md`, the state files
  and the documents are updated.

### Change log, 2026-10-02e (xNPV 1 wired into contract_npv; migration step 2)

- Skater contracts price on xNPV 1 by default (`skater_forward_projection.SKATER_MODEL`):
  - `skater_forecast.py` v1.1 (`ContractForecaster`);
  - `skater_forward_projection.py` v1.5;
  - `contract_npv.py` v1.6 (survival = xNPV 1's chance of playing, the valuation season included,
    per migration decision 2; floor spread from xNPV 1's misses, decision 3);
  - `rfa_terminal_value.py` v1.4;
  - `contract_npv_panel.py` v1.2;
  - `dashboard_refresh.py` v1.1;
  - `valuation_walkthrough.py` v1.1 (pinned to xNPV 0).
- New `25_TESTS/xnpv1_switch_check.py`.
- Locked decisions as already recorded in D33. Unchanged: the Stage 3 rate, D10, D11/D17, D13,
  D14(c), D16(i), D28, goalies.
- Not yet run on real spines: the laptop switch comparison is owed before xNPV 0 is archived.

### Change log, 2026-10-02f (switch comparison; price-per-win units; launchers)

- Laptop switch comparison recorded in the session log:
  - goalies unchanged;
  - skater net −$706.9M on 2,591 contracts, with stars on long deals falling most;
  - 168 more contracts priced.
- **Finding:** the Stage 3 price per win is estimated per trailing 60/40 win, and xNPV 1 supplies
  forecast wins. xNPV 1's forecast is 0.18 + 0.674 × trailing, so the line under-prices good players
  under xNPV 1. The D14(c) qualify-rate calibration has the same mismatch.
- Recommended re-fit of the Stage 3 specification on xNPV 1's signing-dated forecast, which revisits
  a locked decision: Thomas to decide. xNPV 1 dollar values are provisional until then; xNPV 0 is not
  archived.
- `Open-Dashboard.cmd` split into `Update-Dashboard.cmd` (rebuild) and `Open-Dashboard.cmd` (reopen
  only).

### Change log, 2026-10-02g (price per win re-fitted on xNPV 1's forecast: code; constants owed)

- **Revisit approved by Thomas:** "yes, re-fit the price per win on xNPV 1's forecast".
  - The Stage 3 specification (left-censored at the league minimum, one intercept, a defence
    slope, the same contracts) is to be re-fitted for xNPV 1, with xNPV 1's valuation-season
    forecast of WAR if he plays as the input.
  - xNPV 0 and the draft curve keep the Stage 3 constants, which stay as locked.
- **The D14(c) qualify-rate calibration**, under xNPV 1, buckets each observed decision on xNPV 1's
  forecast for the season after the contract ends. Under xNPV 0 it still buckets on the trailing
  total. Stage 4's rule is kept: a decision with no figure enters the negative bucket.
- **New and changed files:**
  - `20_CODE/xnpv1_price_line.py` v1.0, new;
  - `skater_forward_projection.py` v1.6: `XNPV1_RATE = None`, `price_constants()`, row columns
    `price_line` and `alpha_used`;
  - `rfa_terminal_value.py` v1.5: `price_for()` and the qualify basis.
  - Code paths were tested in the cloud on synthetic data only.
- **Owed:** the laptop run, then `XNPV1_RATE` locked here as a D33 addendum with its log figures,
  then the switch comparison. xNPV 1 dollar values are provisional until then.
- `CLAUDE.md` run notes, `MANIFEST.csv`, `PROJECT_STATE.md`, `WORK_QUEUE.md`, `STANDING_FLAGS.md`
  and the session log are updated.

## D33 addendum, 2026-10-02 — xNPV 1's price per win

**Decision (Thomas approved the re-fit; the constants were locked from the laptop run he
returned).** xNPV 1's contract seasons and control years are priced on a line fitted in xNPV 1's
own units.

**Specification:** Stage 3's, unchanged.
- left-censored at the league minimum;
- one intercept and a defence slope;
- standard-level UFA and RFA skater contracts starting 2018-2025.

The input is xNPV 1's forecast of WAR if he plays in the contract's first season, from the start
year's page. Locked:

    XNPV1_RATE = dict(alpha=0.0076921739, beta=0.0308904772, beta_d_add=0.0146619104,
                      n=2347, sigma=0.02111929, rows_fingerprint="69a6edb291fe")

At the 2025-26 ceiling that is $0.735M at zero wins, $2.950M per forecast win for forwards and
$4.350M for defencemen.

Run figures (laptop, `xnpv1_price_line.py` v1.0):
- 2 of the 2,349 contracts have no forecast;
- the re-fit on the trailing total on the same rows is within 0.00003 of Stage 3 in every
  coefficient;
- censored log-likelihood: forecast 4,048.2 against trailing 3,902.1.

**Under xNPV 1 the D14(c) qualify rates are bucketed on xNPV 1's forecast.**

**Not changed:**
- the Stage 3 constants (still locked, and still in force for xNPV 0 and the draft curve);
- every other D33 element.

**Reproduction guard:** `xnpv1_price_line.py` v1.1 must give back these constants, the same n and
the same fingerprint.

**Flagged:** the defence premium per expected win is 47%, against 13.5% per trailing win under
Stage 3. The separate slope prices it as fair value (STANDING_FLAGS,
`40_DOCS/model_evidence/xNPV1_Price_Line.md`).

### Change log, 2026-10-02h (xNPV 1's price per win locked)

- `XNPV1_RATE` locked in `skater_forward_projection.py` (D33 addendum above).
- `xnpv1_price_line.py` v1.1 adds the reproduction guard.
- New: `25_TESTS/xnpv1_position_compression.py`, the cloud check that defencemen's forecasts and
  realised seasons regress harder than forwards'.
- New: `40_DOCS/model_evidence/xNPV1_Price_Line.md`.
- Updated: `PROJECT_STATE.md`, `WORK_QUEUE.md`, `STANDING_FLAGS.md` (the unit flag closed, a
  defence-premium flag added), `CLAUDE.md` (the rate in force, run notes), the session log and
  `MANIFEST.csv`.
- Owed: the switch comparison on the laptop.

### Change log, 2026-10-02i (defence premium parked as a possible finding)

- `WORK_QUEUE.md` item 5 (new): three readings of the 47% defence premium per expected win
  (positional scarcity, WAR under-measuring defencemen, clubs overpaying) and the shape each
  predicts.
  - The test: four price lines on identical rows, and the pay of the marginal defenceman against
    the marginal forward.
  - Parked at Thomas's request; no code, nothing locked changed.
- The session log is updated.

### Change log, 2026-10-02j (switch comparison on xNPV 1's own line)

- Laptop `xnpv1_switch_check.py` on the locked `XNPV1_RATE`:
  - goalies $0;
  - skaters net +$2,199.8M on 2,591 contracts (contract part +$2,129.0M, terminal +$70.8M);
  - by length, 1-2 / 3-5 / 6+ seasons: +$0.30M / +$1.29M / +$5.04M mean.
  - Recorded in the session log, `PROJECT_STATE.md` and `WORK_QUEUE.md`.
- 12 of the 15 largest rises are defencemen. This is noted under the parked defence-premium item.
- Acceptance of the comparison, and with it the archive of xNPV 0, is waiting on Thomas. No code
  changed.

### Change log, 2026-10-02k (switch accepted; xNPV 0 and 50_REBUILD archived)

- Thomas accepted the switch comparison (D33 migration step 3).
- xNPV 0 removed from the live code (migration step 4):
  - `skater_forward_projection.py`, `rfa_terminal_value.py` and `contract_npv.py` are v2.0;
  - `xnpv1_price_line.py` is v1.2.
  - The anchor-and-ratio machinery that carried D3 (aging applied as a ratio), D12 v3 (replacement
    reversion) and D18 (the exit hazard) for skaters is gone from the code. Those decisions stand
    as the record of xNPV 0. D18 still governs goalies.
- `valuation_walkthrough.py` and `50_REBUILD/` removed from the tree. The last commit with them is
  `7f91f0e`; the archive copies are written on the laptop by `archive_from_git.py`.
  `.gitignore` now ignores `50_REBUILD/`.
- Checked in the cloud on a synthetic spine: every xNPV 1 value is identical before and after.
  The real-spine check (`25_TESTS/xnpv0_removal_check.py`) is owed on the laptop.
- Updated: `CLAUDE.md` (folder map, run notes, the rate rule), `MANIFEST.csv`, the migration plan,
  `PROJECT_STATE.md`, `WORK_QUEUE.md` and the session log.

### Change log, 2026-10-03 (archive verified on the real spine)

- The laptop's `xnpv0_removal_check.py` passed: all 3,149 contracts are identical to the dollar
  before and after the removal of xNPV 0.
- Recorded in a new session log (`sessions/2026-10-03.md`), `PROJECT_STATE.md` and
  `WORK_QUEUE.md`. No code changed.

### Change log, 2026-10-03b (laptop archive steps done)

- `90_ARCHIVE/2026-10-02/` on the laptop now holds:
  - the pre-removal xNPV 0 files and the rebuild's code (104 files from 7f91f0e);
  - the rebuild's untracked outputs;
  - `ep_age_scraper.py` (from 02f6fda).
- `WORK_QUEUE.md`, `PROJECT_STATE.md` and the session log are updated. Update-Dashboard is
  still owed.

### Change log, 2026-10-03c (session close)

- `PROJECT_STATE.md` scripts inventory reconciled to the v2.0 pricing scripts and the promoted
  xNPV 1 modules; `valuation_walkthrough.py` marked archived; the `50_REBUILD/` section headed
  RETIRED.
- The `STANDING_FLAGS.md` unit-mismatch flag is updated.
- `MANIFEST.csv` state-file rows are refreshed and two session-log rows added.
- The dashboard refresh is running on the laptop; its result is carried to the next session.
- No code changed.

### Change log, 2026-10-03d (dashboard refresh clean; migration complete)

- Update-Dashboard ran clean on the post-removal code, the new xNPV 1 validation batteries
  included. That completes the xNPV 1 migration.
- `WORK_QUEUE.md`, `PROJECT_STATE.md` and the session log are updated. No code changed.

### Change log, 2026-10-03e (aging review meeting: questions, and the writing skill)

- New `40_DOCS/Aging_Review_Meeting_Followups.md` covers the supervisor's questions and requests from
  the aging review meeting. Each one is checked against the code and the recorded tests. Main
  findings:
  - The document under review describes xNPV 0.
  - Two meeting answers conflict with the record: the self-pair figure, and what the league weight
    of 10 does.
  - The 55/45 blend cancels out of xNPV 1's forecast (a code reading, not yet run).
  - The agreed yardstick changes would force a re-lock of `XNPV1_RATE`.
- New repo skill `.claude/skills/model-writeup/` holds the supervisor's writing feedback, a story-spine
  workflow, and STE-flavoured sentence rules. It includes a vendored MIT linter from
  danyuchn/asd-ste100-skill at 7d4a135.
- `.gitignore` now keeps `.claude/skills/` under version control. Other `.claude/` content stays
  ignored.
- `WORK_QUEUE.md` item 2 is extended. `MANIFEST.csv` rows are added. Session log
  `sessions/2026-10-03b.md`.
- No locked decision reopened. No code changed.

### Change log, 2026-10-04 (writing-style skill)

- `.claude/skills/model-writeup/` is renamed to `.claude/skills/writing-style/` and merged with the
  account skill `thomas-voice-humanizer`.
  - The voice rules take precedence over the STE rules: the semicolon plus a connector is allowed,
    and the linter runs with `--disable semicolon`.
  - The new skill is packaged as a `.skill` file for Thomas to install in his claude.ai profile.
- References updated in `WORK_QUEUE.md`, `Aging_Review_Meeting_Followups.md` and `MANIFEST.csv`.
  Session log `sessions/2026-10-04.md`. No code changed.
### Change log, 2026-10-04 (supervisor documents rewritten for xNPV 1)

- The four supervisor documents in `40_DOCS/Supervisor_Drafts/` now describe xNPV 1, written from
  the code. The xNPV 0 versions are in `90_ARCHIVE/2026-10-04/Supervisor_Drafts/` and in git.
- D33's description of the starting level corrected in place (fitted decay, weighted total).
- New `25_TESTS/late_signing_status_check.py` v1.0: a contract signed after July 1 cannot see itself
  in its own chance of playing (STANDING_FLAGS, WORK_QUEUE). No code changed; nothing locked moved.
- PROJECT_STATE, WORK_QUEUE, STANDING_FLAGS, MANIFEST and `sessions/2026-10-04.md` updated.

### Change log, 2026-10-04b (triage of the open list)

- Thomas triaged every open item. Parked until the model is complete: the defence premium and the
  three carried limitations. On hold until Karl is up to speed: the draft and prospect pillars and
  the back-test and thesis items. Dropped as belonging to xNPV 0 or the retired rebuild: the
  aging-pool options, the 55/45 weight by player type, the elite aging-weight scripts, the 25 Sept
  aging settings, regression-chosen comparable weights, the aging-method dollar comparison, the
  training-date gap and the simulated-distribution comparison. Removed: the 2026-10-03 meeting
  follow-ups and the version-line note.
- `WORK_QUEUE.md` (triage block; item 2 is now the meeting agenda), `STANDING_FLAGS.md`,
  `PROJECT_STATE.md` and `Aging_Review_Meeting_Followups.md` tagged accordingly.
- Repo copy of the writing-style skill removed (the account copy is the one in use); `.gitignore`
  ignores `.claude/` again. `Doc_1_Circularity_and_Game_Value.docx` and `Docs_3_4_5_Review_Notes.md`
  deleted. `Supervisor_Drafts/Project_Overview.pdf` not committed: it is byte-identical to the
  tracked `Project_Overview_Plain_Language.pdf`; Thomas declined the duplicate and it was deleted. `MANIFEST.csv` updated.
- `CLAUDE.md`: three rules (an item put to Thomas says what he is asked to do; his own answer or a
  settled choice is not a check owed; prune before reporting a remote branch).
- Session log `sessions/2026-10-04b.md`. No locked decision reopened. No code changed.

### Change log, 2026-10-04c (fitted decay rejected; simple starting level tested)

- **Thomas, 2026-10-04: no fitted decay.** The starting level is to be the best simple three-season
  weighting (50/30/20 expected), pulled toward a league or comparable-player average. The D33
  correction above records that the code picked 47/32/21 without approval.
- `25_TESTS/starting_level_simple_test.py` v1.0 (development pages): 50/30/20 is best; the
  comparable-player pull with aging to the valuation season, k = 0.65, is the best simple start
  (session log). Not adopted yet: production still runs the eight-term start.

### Change log, 2026-10-04d (model directives ledger)

- New `00_STATE/MODEL_DIRECTIVES.md`: Thomas's explicit directives from reading the xNPV 1 documents.
  Directed (code unchanged): 1, the starting level, 50/30/20 per-82 pulled 65/35 toward comparables,
  no fitted decay; 2, the aging curve's level 50/30/20 over three seasons; 3, one 65/35 blend
  replacing the curve's 55/45; 4, term-in price line (restores Decision A of 2026-09-15, dropped
  unflagged when xNPV 1 entered production); 5, signing-dated price-line forecasts (approved
  2026-10-02, built start-dated). To investigate, closed at six: A yardstick split, B the league
  average in the comparables, C departed players, D games-share form, E chance of playing under
  contract, F Game Value checks re-run. These revisit locked decisions (D3, D33 and its addendum);
  each is a deliberate revisit by Thomas.

## Draft and prospect decisions retired, 2026-10-04 (Thomas)

**D22-D27 and D29-D32 are retired.** Thomas: "we should scrap all draft and prospect modelling
decisions, keep the data obviously. starting from scratch allows us to have Karl in the development
process." The draft and prospect models restart from a specification agreed step by step, with the
supervisor involved, recorded in `MODEL_DIRECTIVES.md` (directive 6). Each retired decision may
return only as a fresh decision. Kept as data: the draft records, the Elite Prospects draft pages and
id bridge, the scraper, the NHLe table, the trade inventory, and the old linkage's output as a check.
D28 (signed extensions are part of the asset) is a player-model decision and is not retired.

### Change log, 2026-10-04e (draft and prospect restart)

- D22-D27 and D29-D32 retired (above); directive 6 in `MODEL_DIRECTIVES.md`.
- `01_Draft_Model_Sequence.md` and `02_Prospect_Model_Sequence.md` marked superseded. No code or
  data moved; the retired scripts are archived when the restart begins.
- `CLAUDE.md` lock rule, WORK_QUEUE, PROJECT_STATE, STANDING_FLAGS and the session log updated.

### Change log, 2026-10-04f (session close: ledger complete, plan of record)

- `MODEL_DIRECTIVES.md` complete as of 2026-10-04: six directives, investigations A-F (closed),
  three open decisions, and the plan of record (forecast directives on a branch first, then A-E and
  open decisions 1-2, then one price-line re-fit for directives 4-5, then checks, then the
  delivered-win price and the draft restart).
- `CLAUDE.md` names the ledger among the state files. No model code changed this session.

### Change log, 2026-10-04g (plan of record step 1: directive 1 detail 1)

- Directive 1, detail 1 (Thomas): the own 50/30/20 rate and the comparables' level use one
  weighting, plain or games-weighted, chosen on the new `25_TESTS/level_games_weighting_test.py`
  v1.0 (laptop run owed). A season counts toward the own rate at 10 games or more. Recorded in
  `MODEL_DIRECTIVES.md`; no model code changed.
- Detail 1 settled (Thomas): games-weighted on both sides, on the laptop run (start 1.1506 against
  plain's 1.1526; whole 1.3598 against 1.3618; 1,827 / 1,802 of 2,000). Directive 2's level changes
  from plain to games-weighted. Code unchanged.
- Detail 3 settled (Thomas): the start takes the curve's change to the valuation season (1.1506
  with it against 1.1611 without). Detail 4: Thomas asked for a check first; new
  `25_TESTS/thin_history_check.py` v1.0, laptop run owed. Code unchanged.
- Detail 4 settled (Thomas, 2026-10-05): rescale over the seasons he has. `thin_history_check.py`
  found the start runs high for thin histories (+0.166 one season) through the comparables' level,
  not the own rate; investigations B and C widened to cover it. Code unchanged.
- Build rules (Thomas, 2026-10-05): the aging walk takes the tested rule (one match at the last
  counted age). The trailing WAR input to the games-share and chance-of-playing equations goes to a
  test first, total against rate per 82 (`25_TESTS/war_input_uniformity_test.py` v1.0, laptop run
  owed); Thomas's stated preference is one uniform per-82 input. Directive 3's note corrected.
- Step 1 build (2026-10-05, branch `claude/amazing-einstein-tk4b08`): directives 1-3 and the build
  rules in `skater_forecast.py` v2.0 and `aging_curve.py`. This revisits D33's start (fitted decay
  and the eight-term line removed) and D3's curve (level rule, LAMBDA 0.65), each by Thomas's
  directive. One fix beyond the tested design: the walk holds at the curve's oldest age instead of
  falling back to the league path. `25_TESTS/directed_build_check.py` v1.0 (laptop run owed).
- Build check passed on the laptop (2026-10-05): `skater_forecast.py` v2.0 equals the tested design
  and reproduces every recorded figure; the walk fix moves 42 of 41,496 rates. Directives 1-3
  implemented on the branch at `64ab8bf`.
- Step 2 (Thomas, 2026-10-05): investigations A, B and C approved as one script of single-change
  versions against the build (A1, A2, B1, B2, C1-C6; C6 tests the 82-game filled-in season).
  `25_TESTS/aging_investigations_abc.py` v1.0, laptop run owed. Code unchanged.
- Step 2 decisions (Thomas, 2026-10-05, on `aging_investigations_abc.py` v1.0): investigation A,
  adopt the per-position yardstick, drop no-self-pairs; B closed, league weight ten kept (settles
  directive 1 detail 2); C, adopt returners-not-filled and the departed season at his own games,
  keep the zero. Combined run and the thin-history level-only test owed
  (`25_TESTS/aging_abc_followup.py` v1.0). Code unchanged.
- Step 2 closed (Thomas, 2026-10-05): A1 + C2 + C6 adopted on the combined run
  (`aging_abc_followup.py` v1.0: whole 1.3587 against 1.3598, season WAR 0.8088 against 0.8093,
  2,000 of 2,000 each); C5 dropped in both forms (the thin-history start and walk biases partly
  cancel; WORK_QUEUE). Built: `aging_curve.py` per-position yardstick, `skater_forecast.py` v2.1
  departures (returners skipped; own games). `25_TESTS/abc_build_check.py` v1.0, laptop run owed.
- Directive 1 detail 2 settled (Thomas, 2026-10-05): the comparables' level is the curve's estimate,
  league weight ten (investigation B). Step 3 versions approved: D1-D3, E0-E3 (E2 answers open
  decision 2); `25_TESTS/games_and_playing_de.py` v1.0, laptop run owed. Code unchanged.
- Step 3 decisions (Thomas, 2026-10-05, on `games_and_playing_de.py` v1.0): games share, adopt the
  curved age effect (D2; the logistic curve fitted the share better but cost season WAR); chance of
  playing, adopt the before-2018 marker (E1), drop the quality interaction (E3). Open decision 2
  DECIDED: contract status read at each contract's signing (log loss 0.2632 against 0.3309), built at
  step 6 with directive 5. Contracted players are under-forecast (0.687 against 0.858 five seasons
  out); a fix is under test (`25_TESTS/games_playing_followup.py` v1.0). Code unchanged.
- Step 3 closed (Thomas, 2026-10-05): D2 + E1 built (`skater_forecast.py` v2.2) on the combined run
  (season WAR 0.8075 against 0.8088, 1,998 of 2,000); the contracted-seasons chance of playing dropped
  (it over-forecast). Finding: before the 2019 page the chance of playing cannot see contracts (the
  export starts in 2018); WORK_QUEUE for step 6. `25_TESTS/de_build_check.py` v1.0, laptop run owed.
- Open decision 1 DECIDED (Thomas, 2026-10-05): RFA control years weighted by P(qualified) x
  P(plays | qualified) (the July method, reopening D14(c) as its July test proposed), the chain
  starting from his forecast chance of playing the contract's final season; goalie control years
  weighted for the first time (one pooled rate, one-game bar). Built and measured at step 6.
- Price line RE-LOCKED (Thomas, 2026-10-05; directives 4 and 5, revisiting the D33 addendum's
  XNPV1_RATE): term-in `XNPV1_RATE` alpha -0.0043574069, beta 0.0174691916, beta_d_add 0.0035971954,
  gamma_term 0.0089321965 (cap share per year of term), n 2,296, fingerprint b9067879bf72, fitted on
  skater_forecast v2.2's forecast dated at each signing; term-free `XNPV1_RATE_TERM_FREE` alpha
  0.0081646316, beta 0.0310794541, beta_d_add 0.0135178851 as the sensitivity. Term built into
  pricing (remaining term per contract season; one year per control year).
- Open decisions 1 and 2 built (2026-10-05): control years weighted by P(qualified) x P(plays |
  qualified), measured each run, the chain starting from the final contract season's chance of
  playing; goalie control years weighted (pooled, one-game bar) for the first time; a contract's
  first-season valuation dated at its signing when signed after 1 July. Laptop validation owed.
- Step 6 corrections (2026-10-05): floor spread re-measured on v2.2 and locked; the signing-date
  valuation keyed on the contract `npv()` values (a dashboard guard caught two values for one page);
  the control-year weight's P(plays | qualified) measured on NHL regulars only (Thomas: 10+ games in
  one of the three seasons before the decision; goalies both numbers), as the July method states.
  Finding carried to step 7: term-in puts long cheap deals for mid-level players at the top.
- Open decision 1, who counts at the decision (Thomas, 2026-10-05, replacing the 10-in-3 rule above):
  a player who played one NHL game or more in the contract's final season, skaters and goalies alike
  (`rfa_terminal_value.py` v2.2, `contract_npv.py` v2.2). `25_TESTS/control_weight_check.py` showed the
  10-in-3 rule charged a final-season absence twice (it is also the chain's starting event) and that
  July's figures come back with 20+ games in the final season. Laptop validation owed.
- Validated on the laptop (2026-10-05, refresh at `dca0831`, every step passed; the dashboard re-priced
  7,771 pages within $1 of the panel): directives 4 and 5, open decisions 1 and 2. Goalie control-year
  weight 0.902 x 0.859 = 0.775 a year (July 0.788); skater P(plays | qualified) 100% / 100% / 88.2% /
  67.8% by bucket, below July's for fringe and below replacement because the rule counts every player
  who played the final season, not only regulars.
- Step 6 closed (2026-10-05): the production and pricing supervisor documents rewritten for the built
  model (figures from `25_TESTS/document_figures.py`, laptop). Star under-forecast re-measured: -0.333 WAR
  a season one to five seasons out for 3+ trailing wins (95% range -0.63 to -0.01). No decision changed.
- Correction (2026-10-05, Thomas: the model uses 50/30/20, not 60/40): the documents' trailing-total
  figures restated on the forecast's own 50/30/20 total. Star under-forecast on that grouping: -0.402
  WAR a season one to five out (95% range -0.74 to -0.07, 73 players), replacing the -0.333 above,
  which grouped players by the harness's 60/40 label. Open for Thomas: the 60/40 total left in code
  (observed-season value and its price line; the harness's reporting tier).
- Harness tier label on 50/30/20 (Thomas, 2026-10-05): `forecast_harness.py` v1.4 labels tiers on the
  forecast's 50/30/20 trailing total; subjects unchanged (`25_TESTS/harness_tier_check.py`). Standing
  instruction for the draft and prospect restart: be certain 50/30/20 is used where needed (directive 6;
  CLAUDE.md). The observed-season value and its price line stay 60/40 until then.
- Goalies' two-season fallback 62.5/37.5 (Thomas, 2026-10-05), replacing the fixed 60/40 in the live
  goalie path (`goalie_value_engine.py` v1.2, `contract_npv.py` v2.3); the RAW parity regime keeps the
  locked 60/40. The live goalie rate re-fits on it each run; Stage L stops if lambda leaves 0.65.
  Validated (refresh at `9952a5d`): parity and raw guards pass; live goalie line 1.394% + 1.055% per WAR;
  lambda 0.65 held; [1b] unchanged at 13 join recoveries; skater values unchanged.
- Investigation F run (2026-10-05): the Game Value circularity checks on the built model. Same 6,027
  player-seasons: r 0.576 (60/40) -> 0.588 (50/30/20) -> 0.624 (WAR if he plays); none through contract
  status. No decision changed.
  Resampled (2,000 career draws): the forecast's gain over the 60/40 total holds in each draw, in every
  comparison. `Circularity and Game Value.docx` updated; investigation F closed.
- Price-line specification tests run (2026-10-05, `25_TESTS/price_line_spec_tests.py` v1.0; report
  only, Thomas's setup). The straight line holds held out; the line is stable 2018-21 against 2022-25;
  the length premium falls with quality (by group, held out better in 20 of 20). Thomas's decisions on
  them: **one price line for RFA and UFA signings** (no separate RFA line: four terms for a 0.17% RMSE
  gain, only RFA defence clearly non-zero); the length premium's shape is held until one step (a
  separate premium for players forecast below replacement) is scored beside the per-group premium; the
  hidden-quality test, where Game Value and Bacon WAR disagree in sign, is re-run with seasons not played
  dropped and with the forecast including the chance of playing as the control, each alone and together
  (v1.1). The locked line is unchanged.
- Price-line specification tests closed (2026-10-05, `price_line_spec_tests.py` v1.1; all reproduction
  guards passed). One step (a separate length premium below replacement: $1.103M a year against $0.821M)
  took most of the per-group gain with one term (held-out RMSE 1.2718 against 1.2712 per group and
  1.2809 locked); the per-group premium's two extra terms were not significant against it (p 0.083).
  **Thomas: the length premium stays flat; `XNPV1_RATE` unchanged.** Hidden quality: across three
  windows, two outcome treatments (seasons not played at zero or dropped) and three controls (first
  season, window, window with the chance of playing), Game Value's length effect is negative in all 18
  versions and Bacon WAR's positive in all 18 (34 of 36 intervals exclude zero); the measure split is
  not the zero convention or the chance of playing. On either measure, later production accounts for
  at most about a sixth of the length premium (shares -0.09 to +0.16). Thomas's reading of the split:
  Game Value's weakness in measuring defence (consistent with investigation F, where Game Value tracks
  the forecast's expected WAR at r 0.334 for defencemen against 0.682 for forwards; not tested on this
  split). [CORRECTED 2026-10-05: first recorded as 0.30 against 0.65, which are the 60/40 trailing
  total's rows, not the forecast's.]
- Validation of the changed forecast (Thomas, 2026-10-05): **one more scored run on 2022-2025**, rule
  declared before the run, reported as a second use of seasons already seen (the cloud code test of
  2026-09-30, the confirmation and its re-run, and the reads by investigation F and the price-line
  tests). `25_TESTS/run_revalidation_2022_2025.py` v1.0: the built forecast against the 10-02 confirmed
  forecast and xNPV 0, both read from the confirmation's saved forecasts (not re-run; guarded to give
  back RMSE 0.9001 and 0.9724). Rule: confirmed if its season-WAR squared error is lower than xNPV 0's
  in at least 1,950 of 2,000 player resamples on the rows xNPV 0 answers (the confirmation's rule).
  Against the 10-02 forecast: reported, not decided. Rows and targets are checked against the saved file
  before any model runs. Not yet run.
- Revalidation run (2026-10-05, laptop, `run_revalidation_2022_2025.py` v1.0; the second scored use of
  2022-2025). The 10-02 saved forecasts were lost; regenerated from 7f91f0e in a separate worktree
  (`run_xnpv1_holdout.py --rerun`, its merged birthdates rebuilt by `contract_source.py` and the dates
  normalised to year-month-day), reproducing 9,063 rows, RMSE 0.9001 / 0.9724, 2,000 of 2,000. Guards
  passed: the file gives back the record; today's 10,067 rows and realised targets equal it exactly.
  **The built forecast is CONFIRMED against xNPV 0** (rows xNPV 0 answers, 9,063 forecasts, 1,171
  players): RMSE 0.8932 against 0.9724; lower in 2,000 of 2,000 resamples on squared error, absolute
  error and Brier. Against the 10-02 forecast (reported, not decided): RMSE 0.8932 against 0.9001, mean
  squared error -0.0124 [-0.0252, -0.0003], lower squared error in 1,954 of 2,000; MAE 0.5823 against
  0.5809, lower absolute error in only 546 of 2,000; Brier 0.1221 against 0.1246, 1,991 of 2,000; RMSE
  lower at each of the four seasons ahead. 3+ tier bias one or more seasons ahead +0.196 [-0.202,
  +0.599] (10-02 +0.296, xNPV 0 +1.120). All 10,067 rows: RMSE 0.8504 against 0.8566 (xNPV 0 plus its
  fallback 0.9316); squared error lower in 1,939 of 2,000, interval [-0.0220, +0.0006] includes zero.
  Step 7 complete; next, step 8.

### Change log, 2026-10-05 (Elite Prospects bio pass: a pause after each player)

- The laptop's bio pass (4,853 players) was refused by Elite Prospects (403) after 48 players of its
  first batch. The package's `get_player_information()` requests every page back to back (its
  one-second pause is commented out), and its 403 retry waits 60 seconds and never gives up.
- `ep_extract.py` v3.2: the bio pass reads one player at a time through the package's own
  `get_info()` (same request and parsing) with a 4-second pause after each
  (`SLEEP_BETWEEN_BIO_REQUESTS`), about 5.5 hours for 4,853 players. One Ctrl+C, or a connection
  error, saves the bios read so far in the batch and stops; a rerun resumes at the next player.
  Checked on the laptop: three real players (2015 picks 1-3) read, parsed and written to a scratch
  database with birthdates and draft slots, and a second run found nothing to do; a simulated Ctrl+C
  after two real players saved both. The package's endless 60-second 403 retry is unchanged. No
  model code changed.
- `ep_extract.py` v3.3: the pause is 10 seconds a player (about 11 hours for the 3,995 bios still
  needed). With 4 seconds and nothing else running, EP refused the run after 9 players, then on the
  restart's first request; the earlier unpaced run's ~850 requests likely still counted against the
  connection, so the restart waits several hours. Not run against EP after the change (the block was
  in force); only the constant changed. Bios stored: 958 of 4,953.
- **Open decision 3 decided (Thomas, 2026-10-05): a delivered win is priced on the contract line.**
  Each delivered season, a player's or a drafted pick's, on both sides of every trade, is priced by the
  formula that prices a forecast season (`XNPV1_RATE`): intercept + price per win x wins delivered + the
  term premium of the contract he was on, floored at the league minimum; zero if he did not play. At
  the 2025-26 cap, $1.668M per win for forwards and $2.012M for defencemen. Reason: the line is straight,
  so with a forecast right on average the average delivered value equals the forecast value, and a
  back-test gap is mispricing or forecast error rather than a currency artefact. Rests on calibration
  (2022-2025 tier misses -0.24 to +0.09 wins a season); measured before the back-test is read. Not
  chosen: a line fitted on delivered wins; the Stage 3 line (retired with the draft curve's 60/40
  anchor). Plan of record step 8 complete; directive 6 (draft and prospect restart) unlocked.

### Change log, 2026-10-08 (Elite Prospects bio pass: the "403" was a false alarm)

- **Correction to the 2026-10-05 entries.** The bio pass's stalls were not Elite Prospects refusing
  requests. The package's `get_info()` takes any page whose first paragraph contains the letters
  "evil" for EP's block page, prints "403 Error" and retries every 60 seconds with no limit. David
  Clarkson's page (EP id 11018) opens with his OHL draft line, "by Belleville Bulls", and
  "Belleville" contains "evil": the page loaded with status 200 every time. He was the 10th player
  of the v3.2 run and the 1st of every restart after it, including 2026-10-08's, three days on. A
  plain request sent the way the package sends it got a normal page on 2026-10-08. The 4- and
  10-second pauses answered a block that did not exist. The first run's stall after 48 players may
  have been the same false alarm or a real block (its order came from a Python set and cannot be
  rebuilt).
- `ep_extract.py` v3.4: bios are read by the script's own `read_bio_page()`, field by field as
  `get_info()` reads them. A block is read only from the status code: a real 403 or 429 waits
  120 seconds, five times, then the pass stops and saves what it has. A page with no player record
  is skipped (it stays on the to-do list) instead of stored as a blank row; five such pages in a row
  stop the pass. One blank row was already stored (EP id 95853, Josh Anderson, the page title as
  his name and a dash in every field); title-only rows no longer count as stored, and the next run
  replaces his.
- Checked on the laptop: 9 stored bios re-read, 88 of 88 fields equal on the 8 good rows (the 9th
  was Anderson's blank row); 3 live pages, 33 of 33 fields equal to the package's own `get_info()`.
  End to end on a copy of the database: Clarkson (undrafted in the NHL, birthdate read), Anderson
  (blank row replaced, one row) and Schmaltz (new) stored, 958 to 960 rows, a second run found 0 to
  do. Faked responses: six 403s stop the pass; five 404s in a row stop it. The pause stays 10
  seconds (no evidence now that it needs to be over 4); Thomas's call. No model code changed.
- Thomas: "set it back to 4 seconds". `ep_extract.py` v3.5: `SLEEP_BETWEEN_BIO_REQUESTS = 4`, about
  4.5 hours for the 3,995 bios still needed. Only the constant changed.

### Change log, 2026-10-09 (Elite Prospects pull complete; bridge re-run with birthdates)

- The pull finished on the laptop on 2026-10-08 (database written 22:24). Production: 459,898 skater
  and 30,037 goalie rows; skaters cover 679 of the 680 league-seasons (34 leagues x 2006-07 to
  2025-26), goalies 677. Gaps: Czech U20 2019-20 (EP has no table, known) and OJHL goalies 2006-07
  and 2007-08 (EP's OJHL tables for those seasons hold one skater each). Bios: 4,953 of 4,953 wanted
  (1,055 trade assets and 3,898 more drafted players), 0 blank, 0 duplicate ids, 0 without a
  birthdate; draft string parsed for 4,777, undrafted or missing for 176.
- `audit_assets_without_production.csv`: 11 trade assets with no EP production rows, all born
  1979-1985 and drafted 1997-2004 (Marleau to Weber), whose junior seasons predate 2006-07. Expected
  (rostered players are valued from WAR, not EP production); no league to add.
- `ep_nhl_bridge.py` v1.0 re-run with the bios: everything as on 2026-09-28 except the birthdate
  check, now 4,734 of 4,760 drafted players agreeing. The 26 others: surnames agree in all 26, full
  names in 25, PuckPedia confirms the id for 2; same birth year in all 26; 3 are day/month swaps, 23
  differ by 1 day to 6 months. Read as typos in one source, not wrong matches. The two known
  exceptions are unchanged (Nick Henry, Tyler Vesel; work queue item 6). No code changed.



### Change log, 2026-10-09b (draft and prospect restart: meeting decisions recorded; old draft models archived)

- Supervisor meeting 2026-10-09 (transcript pasted by Thomas). Contracts read to the end: no change.
  Goalies: the 35/65 pull stays the exception. Draft picks: agreed in the meeting, recorded in
  `MODEL_DIRECTIVES.md` directive 6: one regression on slot with draft-year indicators, not bands; a
  pick a year or more ahead at its round's average (no slot persistence); a coming-draft pick at its
  projected slot on the trade date; post-entry-level cost a chain of one-year qualifying offers;
  top picks examined separately; every selection enters; the 2007-2017 classes' overlap with the
  traded picks accepted, flagged (STANDING_FLAGS 2026-10-09).
- Decided by Thomas the same day: archive the old draft models; price each player then regress the
  dollars; window to the end of the qualifying-offer chain (age 27 or seven NHL seasons); entry-level
  seasons priced as one-year deals; a season outside the NHL worth and costing zero; count incomplete
  classes before deciding; tests (line against log of the pick, slope by year, negative careers, top
  10 with top 15, slides) scored on left-out classes, resampling classes; undrafted prospects use the
  same model without the slot. Open: goalies in the pick curve.
- Archived to `90_ARCHIVE/2026-10-09/` (in git to `de67144`): `draft_yield_curve.py`, `slot_curve.py`,
  `future_pick_premium.py`, `01_Draft_Model_Sequence.md`, `02_Prospect_Model_Sequence.md`; the old
  curve's two outputs copied beside them. Nothing live imported them. MANIFEST rows removed; CLAUDE.md's
  run section and folder map updated.
- Corrected in chat and in the ledger: the entry-level term premium difference is about $2.6M over the
  deal against one-year pricing, not "roughly $5M" (that measured against no premium). Rule added to
  CLAUDE.md. Also corrected: the meeting's AI summary said the curve uses "2017 draft class onward"; the
  classes are 2007-2017.
- Later the same session (Thomas): goalies in the pick curve tested three ways (with skaters on the
  goalie line, separate, left out), first guess skaters only; the end of the qualifying-offer chain
  takes its age date and its definition of a season from the CBA, built for pre-2018-19 players and
  checked against PuckPedia's UFA year; age rules to be CBA-based across the project (each age the
  model reads to be listed for Thomas); cap growth kept at 3% with no sensitivity for now.
- Window count (`25_TESTS/draft_window_count.py` v1.0, from the CBA text): only the 2017 class has
  windows past 2025-26, 29 of 217 by one season (12 if Group 6 is assumed met); PuckPedia's UFA year
  agrees for 1,151 of 1,183 drafted players. Decision owed: drop the 2017 class or cut its window.
- Settled (Thomas): the 2017 class is kept as it is, its 29 one-season-short windows stated as a
  limitation; the leave-one-class-out refit without 2017 is reported, and the question returns to
  Thomas only if it moves the curve.
- First look at the pick regression (`25_TESTS/pick_regression_first_look.py` v1.0, skaters): mean
  $1.50M a pick; log(pick) R2 0.182 against 0.078 for a straight line; both under-fit the top picks
  (#1 raw $28.6M; fitted $12.8M and $4.3M) and log runs below the raw tail; year indicators barely move
  the slope. Not the declared tests. Open for Thomas: partial NHL seasons priced in full or scaled
  under 10 games ($1.50M against $1.68M a pick); 82/48 for 2012-13 WAR.
- Decided (Thomas): partial NHL seasons under 10 games scaled by games/82 in value and cost; 2012-13 WAR
  scaled x82/48. First look v1.1 re-run on that: mean $1.68M a pick; log(pick) R2 0.192, #1 fitted
  $13.2M against $28.6M raw.
- Pick curve shape test (`25_TESTS/pick_curve_shape_test.py` v1.0; bar 1,950 of 2,000, Thomas): the
  declared rule's verdict is log plus log-squared (held-out RMSE 5.213 against log's 5.384, beats log
  in 1,985), but that curve rises from pick 138 on; the bend (always falling) misses the bar by four
  redraws; Bacon's probabilities clear it with a higher miss. Adoption owed to Thomas. The 2017 refit
  moves the log curve by at most $0.35M.
- Decided (Thomas): the pick curve prices on Bacon's NHL-player and star probabilities by slot.
  Validation (`25_TESTS/pick_bacon_validation.py` v1.0): log(pick) adds nothing beyond them (p 0.91);
  our slot curves match his within $0.15-0.24M a pick on average; his NHL-player term carries no
  dollars once the star term is in. Open for Thomas: keep both terms, or price on the star probability
  alone (one fewer number).
- Decided (Thomas): price picks on Bacon's star chance alone. His definitions recorded (star: career
  WAR/82 1.8+ F, 1.23+ D; slot baseline a logistic on pick with a kink at 150). Form test
  (`25_TESTS/pick_star_form_test.py` v1.0): the through-zero line, surplus = $31.37M x P(star), is the
  rule's verdict; intercept, squared and power versions add nothing. Adoption owed to Thomas.
- ADOPTED (Thomas): the pick curve is surplus = $31.37M x Bacon's star chance for the slot, through
  zero, at the average draft year; provisional on the remaining draft tests.
- Top-pick look (`25_TESTS/top_pick_control_look.py` v1.1, report only): actual cap hits over the
  control window run 3.2x the modelled cost for picks 1-10, 2.3x for 11-15, 2.1x for 16-32. Not yet a
  like-for-like surplus: values are one-year-term while actual deals are mostly long (term premium),
  and the two sources treat entry-level bonuses differently. Questions to Thomas; nothing adopted.
- Decided (Thomas): picks keep the qualifying-offer chain for cost; the top-pick look is recorded as
  the size of its understatement (actual pay 2-3x); an arbitration-eligibility version is an optional
  later sensitivity.
- Skater pick tests (`25_TESTS/pick_cost_and_year_tests.py` v1.0): slides move the scale by under
  0.5%; flooring careers at zero +4.1%; the arbitration cost version -55%; the scale differs by draft
  class (p 0.002; spread beyond noise 29% of the pooled scale). Decisions owed: slides, floor.
- Goalie pick test (`25_TESTS/pick_goalie_test.py` v1.0): pooling goalies moves the scale +2%
  (31.37 to 32.00); a goalie-only scale (84.33) is not credible. Decision owed: skaters only, pooled,
  or apart.
- Decided (Thomas): no slides; negative careers kept; goalies pooled. Scale to be re-fitted on the package.
- Look-ahead check (`25_TESTS/pick_lookahead_check.py` v1.0): Bacon's shape holds in each era; the
  scale knowable at each trade season is 6-23% below the pooled one; traded picks -16.3% in total.
  Decision owed: pooled or knowable scale as the main one.
- Decided (Thomas): the pick curve's scale is the one knowable at each trade season (classes drafted
  T-9 or earlier); the pooled scale is the sensitivity.
- Pick checks (`25_TESTS/pick_star_and_rights_checks.py` v1.1): Bacon's star rates match ours within
  two standard errors in every pick range; 2.2% of the curve's surplus came from players whose rights
  lapsed (zeroing them: scale -0.5%). Decision owed: zero lapsed-rights players or not.
- Decided (Thomas): lapsed-rights picks are worth zero to the pick. Built: `20_CODE/pick_curve.py` v1.0
  (pooled scale 31.66; knowable 24.16-30.95 by trade season) and `20_CODE/traded_pick_values.py` v1.1
  (634 traded picks, $575.4M knowable, $704.8M pooled). CLAUDE.md run order updated.
- Document: `40_DOCS/Supervisor_Drafts/Valuing Draft Picks.docx` (built by `25_TESTS/pick_summary_doc.js` from
  `pick_summary_figures.py`'s numbers.json and the recorded test results). `pick_curve.py` v1.1 adds the
  season-by-season audit file (results unchanged, checked).
- Decided (Thomas, reviewing the document): one fixed star value from all eleven drafts (31.66), without
  2015-2016 (27.58) as the sensitivity; the trade-season scale retired (no trend once 2015-2016 are out,
  p 0.435). "Dollar scale" renamed "star value". The round average for future picks stays.
- Built: pick_curve.py v1.2 and traded_pick_values.py v1.2 on one star value (31.66; sensitivity 27.58);
  traded picks $704.8M ($614.0M). Persistence rebuilt from the draft records (pick_slot_persistence.py).
  Document v3.0 revised from Thomas's 38 comments (figures v1.2, builder v3.0).
- Final document: Thomas's own edit of v3 committed as `Valuing Draft Picks.docx`; `pick_summary_doc.js` v3.1
  carries his edits (text identical, checked paragraph by paragraph). The writing-style skill gained section 1.6
  (Thomas's review rules from his 38 comments and final edits), a spine-first step and a 1.6 review pass, and
  ten checklist items. CLAUDE.md rule added. Next session: the prospect model.
- Thomas: merge the branch into main; conditional picks deferred to the back-test analysis; the arbitration cost
  alternative for picks folded into the RFA arbitration idea (and probably prospects), to put to Karl next meeting.

### Change log, 2026-10-13 (meeting kit for the pick curve)

- `25_TESTS/pick_lookup.py` (answers questions from the saved outputs) and
  `40_DOCS/Valuing_Draft_Picks_Reproduction.md` (each finding, its command and expected value). Every command
  run in PowerShell on the laptop; the rebuild (draft_window_count, pick_curve, traded_pick_values) takes about
  15 seconds and reproduces 31.66 / 27.58 / $704.8M; each test reproduces its recorded figures. The lookup's
  per-draft star value uses Figure 2's joint model (first draft of it fitted one draft alone: 57.11 against
  the figure's 56.92; fixed before handing over). CLAUDE.md run line corrected (it still said "knowable and
  pooled scales").

### Change log, 2026-10-13b (supervisor meeting on Valuing Draft Picks)

- Recorded from the transcript (session `2026-10-13b`). Agreed: build the arbitration rule (control seasons priced at
  market from arbitration eligibility) for players and picks, and compare; adoption after the results. Accepted: the
  leave-one-draft-out score, one star value, the round average, negative careers, the CBA window. Raised: circularity
  between Bacon's star chance and our surplus (Karl: acceptable as reliance on his research). Asked: Table 2 re-run with
  a constant and dummies for all drafts but one.
- Checked: the adopted fit has ten sum-to-zero year columns and no constant (not the dummy-variable trap; it forces the
  average draft's intercept to zero). Karl's form: star value 31.04 (se 3.21) against 31.66, constant $0.13M at an
  average draft (p 0.35). `25_TESTS/pick_lookup.py regression` prints it (run in PowerShell). Decisions owed by Thomas:
  through zero or free constant; an independent circularity check or not; the arbitration rule's details.
- Files: MODEL_DIRECTIVES directive 6 (meeting block, summary row), WORK_QUEUE (Thursday list; idea status),
  STANDING_FLAGS (circularity flag; cost-asymmetry next step).

### Change log, 2026-10-13c (arbitration rule set; picks built; Game Value check)

- Thomas: the draft regression's form (through zero or a free constant) moved to its own session before the prospect
  work; the four forms compared (year indicators do not move the star value; the constant moves it -2%).
- Thomas: the arbitration rule uses the xNPV 1 contract line on 50/30/20 trailing WAR, floored at the qualifying offer,
  the same rule for picks and players. CBA 12.1 read from the 2013 text (the eligibility table matches; one secondary
  source had it wrong). Built for picks: `pick_curve.py` v1.3 writes the arbitration star value beside the main one
  (13.42, -57.6%; without 2015-2016 11.13); main unchanged (31.66 / 27.58, guards 2322/2322 and 2089/2089; traded
  picks $704.8M). Players: next build.
- Thomas: an independent check of Bacon's star chance on Game Value. `25_TESTS/pick_star_gv_check.py` v1.0: within
  two paired standard errors of the WAR rule in 9 of 9 rows; slope on his chance 1.05 (se 0.11).
- Files: pick_curve.py v1.3, pick_star_gv_check.py v1.0; WORK_QUEUE, MODEL_DIRECTIVES, STANDING_FLAGS; session 2026-10-13b.

### Change log, 2026-10-13d (arbitration rule on the player side)

- Thomas approved the player-side construction (seasons after the valuation date at the forecast's WAR if he plays,
  each counted as a played season). Built: `rfa_terminal_value.py` v2.3 (shared eligibility and 50/30/20 helpers;
  tv_adjusted_arb), `contract_npv.py` v2.4 (npv_total_arb, goalies on their own line and Goalies_WAR history),
  `contract_npv_panel.py` v1.4. Headline values unchanged; refresh passed (10 of 10 steps, 11.6 min).
- `25_TESTS/arbitration_player_compare.py` v1.0: 813 of 7,817 contract-pages fall, median -$0.75M; the top of the list
  loses young players early in their careers, not the middle-lineup players on long deals (no control-year value; their rank is
  the term premium's). Eligibility agrees with PuckPedia's flag on 64.1% (ours later on 541, mostly AHL players).
- Owed by Thomas: adopt or keep as the alternative; PuckPedia's flag for players' eligibility or not.

### Change log, 2026-10-13e (arbitration cost adopted)

- DECISION (Thomas, 2026-10-13): "I say adopt. I say use PuckPedia's flag." The arbitration cost becomes the main
  control-year cost for picks and players (revises the control-year cost of directive 4 detail 3 and open decision
  1; the one-year term, the control-year weights and D13 stand). Players' eligibility from PuckPedia's flag (0 = from
  the second control season, supported by 92.4% of 225 cases); drafted players keep the CBA count.
- Built: pick_curve.py v1.4 (13.42 / 11.13; chain 31.66 / 27.58 beside), traded picks $298.8M; rfa_terminal_value.py
  v2.4, contract_npv.py v2.5, contract_npv_panel.py v1.5 (npv_total_qo beside); refresh 10 of 10 steps;
  arbitration_player_compare.py v1.1: 811 of 7,817 contract-pages lower, median -$0.81M.
- Notes added: PROJECT_STATE header; superseded figures on 40_DOCS/Valuing_Draft_Picks_Reproduction.md; CLAUDE.md run
  line; STANDING_FLAGS (the flag's look-ahead).

### Change log, 2026-10-14 (work-queue audit; overlap check; id exceptions; age and weighting audits)

- Thomas's answers to the queue walk-through: a short bullet note for the 2026-10-15 meeting (built:
  `40_DOCS/Supervisor_Drafts/Arbitration Cost Update.docx`, `25_TESTS/control_cost_note_doc.js`); the regression
  form decided with the supervisor (on the arbitration cost: 13.42 through zero, 13.53 with a constant, p 0.77);
  the prospect model simplest first, parameters his; the overlap check, the age audit and the weighting audit run;
  the pricing-document paragraph dropped; everything parked stays parked; the work queue audited.
- `25_TESTS/pick_class_overlap_check.py` v1.0: no traded pick is for a 2007-2017 draft; leave-one-draft-out star
  values 12.09-14.59 (STANDING_FLAGS).
- `20_CODE/ep_nhl_bridge.py` v1.1: Nick Henry and Tyler Vesel resolved as named, asserted exceptions
  (STANDING_FLAGS); 5,572 EP ids, no conflicts, no NHL id claimed twice.
- `40_DOCS/Age_and_Weighting_Audit.md`: no 60/40 prices anything; the prospect model's inputs are all 50/30/20;
  five points for Thomas (performance age on February 1; drafted players' signing year; Group 6; the arbitration
  price raw; the 60/40 guards). No locked decision changed.
- WORK_QUEUE restructured: a live list at the top, earlier entries moved below unchanged. MODEL_DIRECTIVES
  directive 6 (prospects: how it is built). CLAUDE.md: the xNPV 1 rate in force is the term-in line of 2026-10-05,
  and the pick curve prices on it (both statements were stale).

### Change log, 2026-10-14b (age and arbitration decisions; PROJECT_STATE refresh v3.4)

- DECISION (Thomas, 2026-10-14): every age the model reads follows the CBA ("all age checks are consistent"): the
  performance age moves off February 1 and drafted players' signing age is read in the year they signed. This
  revisits the age convention behind the aging curve, the chance of playing and the `XNPV1_RATE` lock; the date and
  the re-lock are Thomas's. Not built yet.
- DECISION (Thomas, 2026-10-14): the arbitration price "should be consistent with the forecast" (revises the
  2026-10-13 rule's 50/30/20 raw trailing WAR once the reading is settled). Not built yet.
- DECISION (Thomas, 2026-10-14): the supervisor documents are point-in-time snapshots; no update is queued for
  them. CLAUDE.md rule added.
- CBA Group 6 measured (`25_TESTS/pick_group6_check.py` v1.0): -0.37% on the star value at its upper bound; left out.
- PROJECT_STATE v3.4 (refresh protocol): Generated 2026-10-14, Refresh due 2026-10-21; current sections rewritten
  from the code, superseded ones moved to History unchanged. CLAUDE.md current-state paragraph and 60/40 list updated.

### Change log, 2026-10-14c (Thomas's answers on the audit, built)

- DECISION (Thomas): the CBA date for every age is September 15 ("Sept 15"); the arbitration price follows reading (a)
  ("a)"); the 60/40 checks are retired ("retire").
- Built and verified: the 60/40 retirement (commit 35cbb62; 0 of 7,817 values moved); the CBA signing age and the
  forecast-consistent arbitration price (commit 364df7a; star value 13.42 -> 17.85, scored alone 13.71 and 17.57;
  traded picks $298.8M -> $397.3M; 787 of 7,817 contract valuations move, total -$48.1M).
- The September 15 age: built on branch claude/cba-age-sep15; the re-fitted price line and floor spread await
  Thomas's lock (WORK_QUEUE). The age convention revisits the input behind the aging curve, the chance of playing and
  the `XNPV1_RATE` lock (D33 addendum).

### Change log, 2026-10-14d (the line re-locked on September 15 ages; signing dates fetched; note rebuilt)

- DECISION (Thomas): "lock it": `XNPV1_RATE` -0.0043530319 / 0.0175137032 / +0.0038753270, term 0.0089195167;
  term-free 0.0081699059 / 0.0310586846 / +0.0139734816; WAR_IF_PLAYS_MAE {0.6767, 0.7545, 0.8026, 0.8499, 0.8770,
  0.8981}. Revisits the 2026-10-05 lock (D33 addendum) with the September 15 age. Lock guard PASS (gap 4.0e-11).
- DECISION (Thomas): "yes fetch": 230 CapWages pages; signing years for 1,092 of 1,157 drafted players who played.
- DECISION (Thomas): "new figures" for the meeting note (rebuilt, 2 pages).
- Results: refresh 10 of 10; 7,353 of 7,817 valuations move (total +$58.6M); star value 18.03 (se 1.73), 15.68
  without 2015-2016, chain 31.90; traded picks $401.3M. pick_curve's two guards recorded on the 2026-10-05 line now run
  only on that line.

### Change log, 2026-10-14e (the prospect model opens: four decisions, step one specified)

- DECISION (Thomas): a prospect is valued in the pick curve's currency; a prospect is whoever the player model does not
  take yet (skaters: no 10+ game NHL season in the three before; goalies: no NHL game in the six before, the goalie
  forecast's own reach); the simplest version is Bacon's star chance x a star value re-fitted for each season since
  the draft on players still prospects, seasons 4+ pooled; the overlap with the fit is a stated limitation, as for
  picks. Recorded in MODEL_DIRECTIVES directive 6 with step one's specification. Fresh decisions under directive 6;
  no locked decision is reopened.
- `25_TESTS/prospect_slot_years_check.py` v1.0: star value 18.03 / 17.60 / 15.73 / 8.88 / 2.01 (0, 1, 2, 3, 4+ seasons
  since the draft); guard reproduces the pick curve at the draft.
- MODEL_DIRECTIVES: the overlap range corrected to -8.0% to +7.5% (on 18.03; was the 13.42 figure); summary row 6.

### Change log, 2026-10-14f (prospects: step one built)

- DECISION (Thomas): build step one as a live script valuing the trade inventory's prospects, on the pick curve's
  through-zero form.
- Built `20_CODE/prospect_values.py` v1.0 (guards: reproduces the pick curve at the draft and the check's five star
  values). 197 traded prospects, $60.8M (own draft left out $59.3M). Name matching to drafted players is ours (short
  forms, initials, a namesake guard); recorded in MODEL_DIRECTIVES directive 6, step one item 7.
- PROJECT_STATE: prospects row, step one paragraph, two figures rows, scripts list. CLAUDE.md: state paragraph, run order.

### Change log, 2026-10-14g (prospects: O'Reilly and name matching, v1.1)

- Asked (Thomas): fix the O'Reilly case and the name matching before any further model step.
- `prospect_values.py` v1.1: a traded player's NHL id from PuckPedia (trade rows from 2019; contracts by cap hit on the
  trade date) decides first; names (now with Elite Prospects' spelling) second; disagreements listed and guarded.
  684 of 927 by id; 2 disagreements, both v1.0 errors worth zero (O'Reilly, Lehtonen). Values unchanged ($60.8M).
  PuckPedia is used for identity only, not as a value input (single-provider rule untouched).

### Change log, 2026-10-14h (prospects, step two: production adjusted to NHL terms, decided)

- DECISION (Thomas): production enters curved; seasons 0-2 since the draft slot + production, 3 and later production
  alone; measurement defaults accepted (10+ game seasons, 50/30/20 over the three before, 2012-13 NHLe filled from its
  neighbours, goalies on the slot alone, one rate for both positions). Fresh decisions under directive 6.
- `25_TESTS/prospect_nhle_look.py` v1.1: chosen combination 2.2015 against the slot's 2.2417 ($M held-out a row;
  1,832 of 2,000 redraws). Not built into `prospect_values.py`.

### Change log, 2026-10-14i (prospects: age decided; production and age built, v1.2)

- DECISION (Thomas): age enters as production discounted by years past first eligibility, in seasons 0-3 since the
  draft; a no-age version is kept beside to judge whether age earns its place; the measure accepted; undrafted
  prospects stay at zero until their own step. Fresh decisions under directive 6.
- `25_TESTS/prospect_age_look.py` v1.0: 2.1862 against 2.2015 ($M held-out a row; 1,997 of 2,000 redraws).
- `prospect_values.py` v1.2: traded prospects $72.72M (no age $70.73M; slot alone $60.82M). PROJECT_STATE, CLAUDE.md
  (state, run order), MODEL_DIRECTIVES, WORK_QUEUE updated.

### Change log, 2026-10-14j (prospects: age kept; undrafted players built, v1.3)

- DECISION (Thomas): keep the age version as the main value with the no-age version beside; revisit at the back-test.
- DECISION (Thomas): undrafted players count only on an NHL contract; valued by the same model with the slot term at
  zero, seasons from the first draft-eligible year. Fresh decisions under directive 6.
- `prospect_values.py` v1.3: 54 undrafted assets valued, $5.95M; all prospects $78.67M. The question's premise (75
  AHL contracts) was corrected: trades.db's AHL flag marks assignment, not contract type; PuckPedia decides.

### Change log, 2026-10-14k (coverage of traded players: name crosswalk, ids; price line re-lock pending)

- DECISIONS (Thomas): build a 2017-18 page; fix the id matching; veterans with no recent season at the cost above the
  AHL burial allowance (to confirm against D16(i)); fix the player model's name join in this session.
- Built: `war_name_crosswalk.py` v1.0 (34 ids) wired through `contract_source.war_full_name()` into the chain; the goalie
  carry audit accepts crosswalk-joined rows; `prospect_values.py` v1.4. Refresh 11/11: 87 more contract-pages priced.
- The locked price line (D33 addendum, 2026-10-14 lock) reproduces on its locked sample; the corrected sample would move
  it (beta +0.13%, defence add -3%). `xnpv1_price_line.py` fails its sample guard until Thomas decides. Not re-locked.

### Change log, 2026-10-14l (price line re-locked on the crosswalk sample; buried veterans; 2017-18 contracts)

- DECISION (Thomas): re-lock `XNPV1_RATE` on the corrected sample (D33 addendum: beta 0.0175356938, defence add
  0.0037579369, term 0.0089300596; term-free 0.0311507981 / +0.0137184862; n 2,323). Revisits the 2026-10-14 lock.
- DECISION (Thomas): traded veterans with no recent NHL season cost the cap hit above the burial allowance (minimum +
  $375K): a departure from D16(i) for these contracts only, taken knowingly. Built: `buried_contract_values.py`.
- DECISION (Thomas): build a 2017-18 page from CapWages contracts; 23 pages fetched. `contracts_2017.py` built; the
  page's valuation through the engine is not built yet.

### Change log, 2026-10-14m (the 2017 page)

- Built `page_2017_values.py` v1.0 (Thomas: "Continue the 2017-18 page here"): 132 of 135 traded 2017-18 assets priced
  on CapWages contracts through the unchanged engine at page 2017. CapWages chosen over PuckPedia's older rows for this
  page on evidence (trades.db sides with CapWages in all six disagreements). Reproduces PuckPedia's own pricing for 38
  of 38 shared contracts. 917 of 927 traded player assets are now valued by some model or rule.

### Change log, 2026-10-14n (post-season trades on the next page)

- DECISION (Thomas): a trade after its season's last regular-season game is valued on the next season's page, for
  players, prospects and picks (`trade_page.py`). Picks: no value depends on the page (138 post-season picks, none
  move). Prospects -$3.51M on 23 assets; players -$2.11M on 37, 18 by $1M or more. Contracts signed after a
  post-season trade are left out (look-ahead caught: Kevin Hayes 2019); 19 assets become rights only, rule pending.
- New: `traded_player_values.py` (traded players valued at their trade's page, 2018-19 on).

### Change log, 2026-10-14o (rights traded after the regular season: measured)

- `rfa_terminal_value.py` v2.6 (optional expired-contract argument; default path identical on 200 of 200 samples) and
  `rights_values.py` v1.0. Figures shown to Thomas before adoption: 19 rights assets, $0.78M (13 RFAs; 11 at zero by
  the qualifying-offer / arbitration cost and D13), 6 UFA rights at zero. Not adopted.

### Change log, 2026-10-14p (rights values adopted)

- DECISION (Thomas): rights traded after the regular season carry `rights_values.py`'s values (restricted: control years
  from the next page, the engine's terminal-value logic; unrestricted: zero). 19 assets, $0.78M. Written into
  traded_player_values.csv. buried_contract_values v1.2 no longer values an asset a second time.

### Change log, 2026-10-14q (offer sheets queued)

- WORK_QUEUE: added "look into offer sheets with the model" to the live list (Thomas), unscoped. No decision, code or
  model change.
- Corrected the same day (Thomas): the question is whether offer sheets are under-used; how to model it is undecided.
  Claude's suggested angles removed from the entry. CLAUDE.md rule added.

### Change log, 2026-10-14q (the prospect model's document)

- Built `40_DOCS/Supervisor_Drafts/Valuing Prospects.docx` (spine agreed with Thomas; Word) from
  `25_TESTS/prospect_doc_figures.py` and `25_TESTS/prospect_model_doc.js`. No model change.

### Change log, 2026-10-15 (Thomas's notes on the two supervisor documents)

- Applied Thomas's notes to his own edits of `40_DOCS/Supervisor_Drafts/Valuing Prospects.docx` (14 notes and the
  formula note) and `Arbitration Cost Update.docx` (the bar graph, by `25_TESTS/control_cost_figure.py` v1.0, run on the
  laptop). Both Word files are now the record; their builders say so. Arbitration note: the two cost ratios relabelled
  (they include entry-level seasons). `prospect_doc_figures.py` v1.1 (D+ labels). WORK_QUEUE: the figure step. CLAUDE.md:
  four rules. No model change; no locked decision touched. `sessions/2026-10-15.md`.

### Change log, 2026-10-15b (the meeting; deceased draftees excluded from every fit; prospect tests)

- Thomas's decision: drafted players who died before reaching the NHL are left out of every fit (pick curve, star
  values, prospect model). `20_CODE/deceased_draftees.py` v1.0 (six players, 2007-2017), `pick_curve.py` v1.6,
  `prospect_values.py` v1.6; tests `prospect_slot_years_check.py` v1.1, `prospect_age_look.py` v1.1. Star value
  18.02 -> 18.04; traded picks $401.25M -> $401.50M; traded drafted prospects $69.12M -> $70.39M. Recorded in
  MODEL_DIRECTIVES directive 6 ("deceased draftees"). The full production curve kept (Thomas); squared alone tested and
  not adopted. No locked decision (D1-D33) touched: the draft and prospect decisions sit under directive 6.
- Five tests added in `25_TESTS/` (curve vs line, fade rules, production form, age correlation, NHL arrival timing).
- The meeting recorded in WORK_QUEUE (outcomes, the supervisor's next steps, offer sheets parked). PROJECT_STATE
  figures in force updated. CLAUDE.md: transcript speaker-label rule. `sessions/2026-10-15b.md`.

### Change log, 2026-10-15c (prospects: age-removed version dropped, age centred at 18, square unscaled; the document rebuilt)

- Thomas's notes: age fully adopted with no age-removed version; age centred at 18; production squared not divided by
  10. `prospect_values.py` v1.7, `prospect_nhle_look.py` v1.2, `prospect_age_look.py` v1.2, the five new tests updated;
  adopted values unchanged (3.7e-14). MODEL_DIRECTIVES directive 6 ("age fully adopted, centred at 18").
- "Valuing Prospects" rebuilt (`25_TESTS/prospect_model_doc.js` v2.0, `prospect_doc_figures.py` v2.0): all 20 notes,
  the excluded-players table, arrival timing, the fade rules against the adopted one, NHLe factors, three production
  forms, age correlations, the regressions built up one term at a time. No locked decision (D1-D33) touched.

### Change log, 2026-10-15d (Thomas's 13 notes on the rebuilt "Valuing Prospects"; session 2026-10-15c)

- Thomas chose to report age as his age on September 15 of the valuation season (option A): the same values and age
  coefficient as years past first eligibility, a different reported production coefficient. Document only
  (`prospect_doc_figures.py` v2.1 refits and checks; `prospect_values.py` unchanged). MODEL_DIRECTIVES directive 6.
- "Valuing Prospects" builder v2.1 and figure script v2.1: draft position for slot, NHLe, root mean squared error,
  production forms named by their terms, the full set of interaction terms, arrival as shares of all picks, Figure 2
  in three panels, the age-centring argument cut from Section 2, missing prospect-seasons with the 2007 draft.
  Thomas's commented copy committed. Not yet run on the laptop. No locked decision (D1-D33) touched.
- CLAUDE.md: five rules (name a model by its terms; draft position, not slot; a cumulative share's base; no argument
  that rests on a section not yet read; a measure described by what it compares). `sessions/2026-10-15c.md`.

### Change log, 2026-10-16 (one stacked regression; Thomas's 10 notes on "Valuing Prospects")

- Thomas: "Just make the regression actually be the interaction terms." `prospect_values.py` v1.8 fits the star values
  and the production-and-age model as one regression with the full set of interaction terms (`fit_stacked`), errors
  clustered by player; coefficients and values unchanged (guarded). MODEL_DIRECTIVES directive 6.
- `prospect_doc_figures.py` v2.2 (every table from the stack; D+5-and-later joint tests), `prospect_model_doc.js` v2.2
  (his edits and notes). Thomas's commented copy committed. Not yet run on the laptop. No locked decision touched.
- CLAUDE.md: four rules (build the method asked for, not an equivalent; "statistically significant", not
  "reliable"; a rejected alternative is called one; a table's baseline named by its terms). `sessions/2026-10-16.md`.

### Change log, 2026-10-16b (the laptop: git repaired; prospect chain run; "Valuing Prospects" rebuilt)

- Git: an interrupted pull's leftover merge state cleared and the cloud commit a63f158 merged in (1b1d86f; no file
  changed). The laptop lacked the other computer's Elite Prospects database and CapWages caches (star value 17.72 against
  18.04); Thomas copied `30_OUTPUT` and `10_SOURCE`; the signing-date and pick-curve logs then matched line for line and
  the traded prospects came back at $70.39M.
- `contract_source.py` 1.2 `parse_export_dates()`: PuckPedia dates in either style, guarded; `prospect_values.py` v1.9,
  `buried_contract_values.py` v1.3, `page_2017_values.py` v1.1. No value change.
- "Valuing Prospects" rebuilt; every guard PASS; Table 6's note corrected (draft position is negative and significant
  from D+5 on, p = 0.028). D+5-and-later joint test: production and its square p = 0.089; all three terms p = 0.182.
  WORK_QUEUE, PROJECT_STATE (prospect row). No locked decision (D1-D33) touched. `sessions/2026-10-16b.md`.
- `25_TESTS/prospect_term_combinations.py` v1.0 (report only): every combination of draft position, production,
  production squared and the age discount from D+5 on. None beats the adopted model or draft position alone at 5%;
  values $0.24M to $26.51M against $18.97M. Found: the D+5-and-later star value ($2.01M) is goaltenders' signal
  (skaters $0.16M, p = 0.64; goaltenders $19.35M, p < 0.001). CLAUDE.md: one rule (a pooled estimate quoted for a
  subgroup).
- Decided (Thomas): D+5-and-later skater prospects keep the adopted model (production and its square). MODEL_DIRECTIVES
  directive 6; WORK_QUEUE (goaltender prospects parked for later, in Thomas's words). No code change.
- "Valuing Prospects": "rule" -> "alternative" in Figure 2 and Table 3 (Thomas: "go with alternatives"); builder and
  figures v2.3, rebuilt.
- "Valuing Prospects" v2.4: Thomas's concision edits (13 of 14 as proposed, one cut further) and his Section 1
  comments; 5,625 -> 4,928 words of prose and captions. One intercept for the pick curve and the prospect model:
  measured, not built; awaiting Thomas (traded picks +9.5%).
- Decided (Thomas): no intercept and no draft dummies in the pick curve and the prospect model (the pick curve's open
  regression form). `pick_curve.py` v1.7, `prospect_values.py` v1.10, seven document tests; star value $18.04M,
  traded picks $401.6M, traded prospects $75.60M. "Valuing Prospects" v2.5. MODEL_DIRECTIVES directive 6,
  WORK_QUEUE, PROJECT_STATE. No locked decision (D1-D33) touched.
- `40_DOCS/Valuing_Prospects_Feedback.md`: Thomas's notes on "Valuing Prospects" in five rounds, with themes and
  checks for the next draft; CLAUDE.md's document rule points to it.

### Change log, 2026-10-16c ("Valuing Players, Draft Picks, and Prospects")

- New document `40_DOCS/Supervisor_Drafts/Valuing Players, Draft Picks, and Prospects.docx` (20 pages), the write-up
  the supervisor asked for on 2026-10-15: the three models on one scale, each regression with its formula and a table
  that adds terms one at a time, the Pacioretty trade carried through. Built by `25_TESTS/model_doc.js` v1.0 from
  `25_TESTS/model_doc_figures.py` v1.0 (every guard PASS). No model code changed; no locked decision (D1-D33) touched.
- `30_OUTPUT/traded_player_values.csv` refreshed on this laptop (`traded_player_values.py`, then `rights_values.py`):
  it predated today's rebuilt signing dates and birthdates; 321 of 523 values moved by at most $229.
- Found, for Thomas: the pick curve's draft intercepts are jointly significant (p = 0.017); the goaltender control
  weight measures 0.767 (recorded 0.775); the goaltender price line is fitted on trailing WAR but prices the pulled
  forecast; how the back-test counts an extension signed at a trade, and at which cap it adds the three asset kinds,
  is not decided. WORK_QUEUE, PROJECT_STATE (goalie control weight). `sessions/2026-10-16c.md`.

### Change log, 2026-10-18 (bug sweep before the three models are joined)

- A sweep of the live code behind player, pick and prospect values and their joins, asked by Thomas before the
  back-test. No code changed; no locked decision (D1-D33) touched. The trade-valuation chain was re-run on a scratch
  copy of 30_OUTPUT and reproduces the laptop's files (guards pass; the 2017 page within $60 an asset).
- Found, for Thomas to decide (WORK_QUEUE, `sessions/2026-10-18.md`): contracts signed after an in-window trade are
  valued as part of it (26 assets, -$52.63M); the draft linkage misses four drafted players spelled differently in WAR;
  the forecast's season table ages 12 players born September 16-17 a year too old in 49 seasons; the files to be joined
  sit at two caps, 17 assets appear in two of them and 6 in none; smaller points listed there.
- Finding 1 built on the local branch `claude/rights-for-unsigned-trades` (`traded_player_values.py` v1.1,
  `rights_values.py` v1.2), not adopted: a trade made before the player signed his page contract is valued as rights.
  The 26 assets: -$52.61M to +$2.16M at their pages' caps; nothing else moves. Awaiting Thomas.

### Change log, 2026-10-18b (rights for players traded before they signed: adopted)

- DECISION (Thomas, 2026-10-18, after the 26 values before and after were shown: "great, implement"): a traded player
  whose contract for the page's season was signed after the trade is valued as rights, by `rights_values.py`'s rule
  (restricted: control years from the page; unrestricted: zero), for every trade, not only those after the regular
  season (extends 2026-10-14p). `traded_player_values.py` v1.1, `rights_values.py` v1.2 (commit 78ce479). Laptop
  outputs re-run and equal to the scratch run: 26 assets -$52.61M -> +$2.16M at their pages' caps; priced traded
  players -$780.67M -> -$725.89M; 4 assets without a forecast change label only; buried contracts unchanged.
- Finding 2 built on the local branch `claude/linkage-spellings` (`draft_pick_linkage.py` v1.2, sixteen verified
  aliases; `prospect_age_look.py` v1.4), not adopted. Star value 18.0400 -> 18.0396; traded picks $401.580M ->
  $401.571M; traded prospects $75.601M -> $75.688M. Correction: the sweep said O'Regan's 2018 trade was misrouted as
  a prospect; he had 3 NHL games before that season and is a prospect. Only Brown's 2020 trade is.

### Change log, 2026-10-18c (draft linkage spellings: adopted)

- DECISION (Thomas, 2026-10-18: "Adopt the linkage fix"): `draft_pick_linkage.py` v1.2, sixteen hand-verified alias
  entries (commit bc8db88); `prospect_age_look.py` v1.4 (row fingerprint 8cb34e6c56c4). The draft and prospect chain
  re-run on the laptop equals the tested run in all 18 files. Star value $18.0396M (was 18.0400; se 1.75); traded
  picks $401.57M; traded prospects 196 drafted assets $69.88M (slot alone $57.95M), 53 undrafted $5.80M, all $75.69M;
  Joshua Brown's 2020-10-02 trade is the player model's (RFA rights, $0.00). PROJECT_STATE figures in force; CLAUDE.md
  notes the four document tests that reproduce only from git before bc8db88. On this laptop `contracts_2017.csv` and
  `page_2017_values.csv` are now rebuilt here (the stored-path defect itself is not fixed).
- Finding 3 built on the local branch `claude/september-ages` (`player_season_table.py` v1.5: integer age counted on
  the calendar), not adopted. Price line and floor spread re-fit inside their locks' tolerance. Tkachuk's 2021 page
  +$4.54M, Matthews 2021 +$1.82M; star value 18.0396 -> 18.0144; traded players +$0.80M. Awaiting Thomas.

### Change log, 2026-10-18d (the season table's calendar ages: adopted, locks kept)

- DECISION (Thomas, 2026-10-18: "Adopt the age fix and keep both locks"): `player_season_table.py` v1.5 counts the
  integer age as the years completed by September 15 (commit 64cfb00). `XNPV1_RATE`, `XNPV1_RATE_TERM_FREE` and
  `WAR_IF_PLAYS_MAE` are kept: re-fitted on the corrected ages they come back inside their guards (gaps 1.6e-05 and
  3.1e-05 against a tolerance of 5e-05; the spread by at most 0.0008). No locked decision (D1-D33) reopened.
- Laptop: `dashboard_refresh.py --no-open` (11 of 11 steps, 18.8 min), then the draft, prospect and trade chain; all
  18 outputs equal the tested scratch run. Panel 7,904 pages, total $-13,349.77M; star value
  $18.0144M; traded picks $401.01M; traded prospects $69.86M drafted, $5.80M undrafted;
  priced traded players $-725.09M. PROJECT_STATE figures in force and refresh date updated.
- Finding 4 built on the local branch `claude/join-files` (`trade_asset_values.py` v1.0 new; `contract_npv.py` v2.8,
  labels only; `page_2017_values.py` v1.2, one cap), not adopted. 1,561 traded assets, 1,557 valued; Borgstrom's and
  Aberg's rights now valued ($0.47M, $0.00). Awaiting Thomas, with the CapWages fetch and the cap rule.

### Change log, 2026-10-18e (the trade files joined: adopted; two CapWages pages fetched)

- DECISION (Thomas, 2026-10-18: "Adopt the join ... Also fetch the CapWages pages for J.T. Miller and Greg McKegg"):
  `trade_asset_values.py` v1.0, `contract_npv.py` v2.8 (labels only), `page_2017_values.py` v1.2 (one cap), commit
  78ce479. Laptop run equals the tested run (traded players, rights, buried contracts, audit, 2017 page, the join;
  `contracts_2017.csv` differs only in its stored page paths).
- `contracts_2017.py` v1.1, to carry out the fetch: a cached page listing no contract counts as missing, a page with
  contracts is preferred when two caches hold one, and `--only` limits a fetch to named players (without it the fetch
  would also have requested Josh Archibald's page, which was not approved). Fetched: Greg McKegg (still no contracts
  on CapWages); J.T. Miller from `capwages.com/players/j-t-miller` (the recorded `jt-miller` now answers 404; draft
  line 2011 #15 checked). Miller on the 2017 page: -$0.57M (2017-18 cap), -$0.73M (2025-26 cap).
- 1,561 assets (927 players, 634 picks), 1,558 valued; at the 2025-26 cap players $-929.40M, picks $401.01M. Not valued: Mike Sislo (no NHL id), Greg McKegg (no contract on CapWages), Adam Chapie (position unknown;
  under the burial allowance).

### Change log, 2026-10-18f (finding 5: the smaller items)

- Plain bugs fixed, no value moved (commit 68d2bff): the CBA age on the calendar (`rfa_terminal_value.cba_age`, in
  `pick_curve.py` v1.8, `contract_npv.py` v2.9, `rights_values.py` v1.3); `page_2017_values.py` v1.3 (pages found
  locally; buried rule from the page on, ex-ante caps); `buried_contract_values.py` v1.4 (ex-ante caps); `trade_page.py`
  docstring; STANDING_FLAGS notes the NHLe table's single vintage. Laptop re-run: 17 outputs unchanged.
- Built, not adopted: prospect fits inside club control (branch `claude/prospect-control-rows`). Found, for Thomas: 22
  "lapsed" picks signed by the drafting club (star value +0.43% if counted). No locked decision (D1-D33) touched.

### Change log, 2026-10-18g (prospect fits inside club control: adopted)

- DECISION (Thomas, 2026-10-18: "Adopt the prospect-fit change"): `prospect_values.py` v1.11,
  `prospect_slot_years_check.py` v1.3, `prospect_age_look.py` v1.5 (commit 3cf849d). A season past club control is not
  a fit row. Laptop re-run of the prospect and trade chain matches the tested run's recorded figures: star value D+5 on
  1.9440 (was 1.9343); 12,996 training rows; 170 traded prospects move, all D+5 on, at most $0.046M; traded prospects
  $76.15M (drafted $70.19M, undrafted $5.96M); traded players, rights, buried contracts and the 2017 page unchanged; the
  join's total -$527.91M at the 2025-26 cap. PROJECT_STATE figures in force updated. The four finished document tests
  pinned to older prospect rows reproduce only from git before bc8db88 (CLAUDE.md).


### Change log, 2026-10-18h (one runner for the draft, prospect and trade chain)

- `trade_refresh.py` v1.0 (new; the name Thomas's): runs the 17 steps from `draft_pick_linkage.py` to
  `trade_asset_values.py`, with the five `25_TESTS/` checks the scripts guard against, and stops at the first step that
  exits with an error, prints a guard failure, prints no version line, or leaves an output unwritten. No script and no
  value changed. Tested into a copy of 30_OUTPUT: 17 of 17 passed (8.1 min); 23 of the 24 data files byte-identical to
  the laptop's, `contracts_2017.csv` different only in its stored page paths, the logs only in their input-path and
  write-time lines. CLAUDE.md run list, PROJECT_STATE inventory, WORK_QUEUE item 5 and MANIFEST updated. No locked
  decision (D1-D33) touched.

### Change log, 2026-10-19 (picks signed by the drafting club keep their surplus)

- DECISION (Thomas, 2026-10-19: "Count the 22 ... and treat P.O. Joseph as traded"): `elc_signing_dates.py` v1.2 records
  the entry-level signing club; `pick_curve.py` v1.9 keeps a pick whose player signed his entry-level deal with the
  drafting club (route "signed by the drafting club") and matches Joseph's 2019 trade (commit e1e4f60). Refines the
  2026-10-09 lapsed-rights decision (MODEL_DIRECTIVES directive 6). Run on a scratch copy, then on the laptop with
  `trade_refresh.py` (17 of 17 steps); all 20 outputs equal the scratch run.
- Figures: 20 picks kept (net $+8.33M; Driedger +$6.98M, Hickey +$4.34M, Gazdic -$1.78M); star value
  18.0144 -> 18.0928 (without 2015-2016 15.6842 -> 15.7792); traded picks $401.01M -> $402.75M;
  prospect star values 18.09/17.81/16.00/9.29/2.51; traded prospects $76.15M -> $76.51M; traded players, rights, buried
  contracts and the 2017 page unchanged. Hutchinson stays lapsed (PuckPedia's mislabelled entry-level date; separate).
- Built, not adopted: `elc_signing_dates.py` v1.3 (branch `claude/elc-date-check`): entry-level dates after the first
  NHL season ended set aside (six). Hutchinson kept (+$3.34M); star value 18.0928 -> 18.0975. Awaiting Thomas.

### Change log, 2026-10-19 (should the age discount reach production squared? report only)

- `25_TESTS/prospect_age_form_look.py` v1.0 (new), asked by Thomas: why age discounts production through its own term
  rather than the production terms already in the model. Four forms against the adopted one on the age test's rows
  (D+1 to D+4): production squared x age added; it in place of production x age; one discount on all of production;
  age-adjusted points in both terms. None predicts better at the 5% level (one-sided p 0.16 to 0.43; held-out error
  -0.02% to -0.12%); in sample the square's discount is statistically significant (p = 0.0027). The centre of age moves
  no verdict. Traded drafted prospects $70.51M move by -$0.75M to +$0.12M. Recorded in sessions/2026-10-19.md; WORK_QUEUE
  item added for Thomas's decision; MANIFEST row. No code in 20_CODE/, no MODEL_DIRECTIVES.md section and no locked
  decision (D1-D33) touched.

### Change log, 2026-10-19b (the age-form test merged; the age discount kept; formulas written in full)

- Branch `claude/gifted-hypatia-65fd41` (commit c263a54, the age-form test) merged into main on Thomas's say (merge
  64dd682; the one conflict, this change log, kept both 2026-10-19 entries).
- DECISION (Thomas, 2026-10-19: "For the form of the prospects age discounting I'm content with what we have then"):
  the prospect model's age discount stays on production alone. Recorded in MODEL_DIRECTIVES directive 6 (prospects,
  age); the WORK_QUEUE item is closed. No code change.
- CLAUDE.md: new rule, write every model's formula in full with its discount shown (Thomas, after asking why picks and
  prospects are not discounted; they are: cap-share sums, where 3% cap growth and 3% discounting cancel, D11 and D17).
  Session log sessions/2026-10-19b.md. No locked decision (D1-D33) touched.

### Change log, 2026-10-19c (entry-level dates after the first NHL season set aside: adopted)

- DECISION (Thomas, 2026-10-19: "Adopt the entry-level date check"): `elc_signing_dates.py` v1.3 (commit 718e541). An
  entry-level deal is signed before the player's first NHL season ends; a later date is set aside and the other source's
  date used, else the first NHL season stands in as before. Six set aside (PuckPedia's 2018 "entry_level" deals for
  Hutchinson, Donovan, Ullstrom and McNeill; CapWages dates for Yakupov and Rask). Laptop `trade_refresh.py`: 17 of 17
  steps; all 20 outputs equal the tested scratch run.
- Figures: Hutchinson (2008 #77) signed by the drafting club, +$3.34M; Donovan -$0.87M (was -$1.11M); Ullstrom -$0.58M
  (was -$0.84M); 21 picks now kept as signed by the drafting club. Star value 18.0928 -> 18.0975 (without
  2015-2016 15.7849); traded picks $402.86M; prospect star values 18.10/17.82/16.02/9.32/2.54; traded prospects
  $76.58M (drafted $70.57M, undrafted $6.01M); traded players, rights, buried contracts and
  the 2017 page unchanged; the join $-525.63M at the 2025-26 cap. PROJECT_STATE figures in force updated.

### Change log, 2026-10-19d (the back-test's three accounting rules decided)

- DECISIONS (Thomas, 2026-10-19), answering the three questions left by the bug sweep: (1) "2025-26": the back-test adds
  every asset's value at the 2025-26 cap; (2) "Yes, include retained salary"; (3) "Yes, account for in-season trades".
  Recorded in WORK_QUEUE with the counts (72 retained assets; 897 assets traded during a regular season). Not built yet:
  the build details go to Thomas first. No locked decision (D1-D33) touched; (3) completes the July convention
  "Mid-season trades charged prorated cap cost".

### Change log, 2026-10-19e (the three back-test rules built, not adopted; a contract-table finding)

- DETAILS (Thomas, 2026-10-19): the season left counts "Days left, value and cap"; prospects "No, keep the full season";
  retained salary: "Retaining club pays it". Built on the local branch `claude/in-season-and-retention` (commit 8527b50):
  `trade_page.season_left_share` (the last day from the schedule published before the season: 2019-20 April 4, 2020-21
  May 8, 2021-22 April 29; the last game played would let a 2020-02-24 valuation see the March 12 pause);
  `contract_npv.py` v3.0 (`first_season_share`, `retained_pct`; defaults leave the panel and dashboard unchanged);
  `traded_player_values.py` v1.2, `rights_values.py` v1.4, `buried_contract_values.py` v1.5, `page_2017_values.py` v1.4,
  `trade_asset_values.py` v1.1 (one "retained salary" entry per retained asset, charged to the retaining club). Scratch
  run 17 of 17: the join at the 2025-26 cap $-525.63M -> $-335.61M. Not adopted. No locked decision (D1-D33) touched;
  completes the July convention "Mid-season trades charged prorated cap cost" on the value side as well.
- FOUND: the contract table's cap-hit column (clause pipeline ahead of PuckPedia) carries another contract's figure on 143
  season rows (83 contracts), places 59 rows (36 contracts) in seasons before signing, and leaves 55 player-seasons with
  two contracts. Recorded in WORK_QUEUE for Thomas; not fixed.

### Change log, 2026-10-19f (session 2026-10-19c: "Valuing Players, Draft Picks, and Prospects" v2)

- DOCUMENT: v2 of the three-model write-up, after Thomas's reading of v1: the detail of the earlier supervisor documents,
  each decision with its options and reasons, statistics, formulas and terms explained. `model_doc_figures.py` v2.0 (14
  guards PASS; the price-line guards now within the lock's tolerance, 5e-5) and `model_doc.js` v2.0 build
  `40_DOCS/Supervisor_Drafts/Valuing Players, Draft Picks, and Prospects.docx` (38 pages). No model change and no
  figure in force moved; no locked decision (D1-D33) touched.
- FOUND: 15 of the 87 valued traded players with a retention in `trades.db`'s row text have no retained amount in its
  fields (Tatar among them); the retention rule on `claude/in-season-and-retention` reads the fields only. Queued for
  Thomas. The draft intercepts' joint p is 0.020 on today's data (0.017 recorded 2026-10-16); the queue item is updated.
- WORK_QUEUE: the read item now points at v2; the cap question removed from it (decided 2026-10-19); MANIFEST rows for
  the three files updated. Committed to `main` from a separate worktree, because the working folder held another
  session's branch (`claude/contract-dating`) and its uncommitted edits.

### Change log, 2026-10-20 (contracts dated one way; PuckPedia's cap hit; price line re-locked; the back-test rules adopted)

- DECISIONS (Thomas, 2026-10-19/20): the contract dating fix goes "Everywhere, re-lock" (the contract table, the
  chance-of-playing model's contract coverage, both price lines' samples); "Full term until buyout" (a valuation dated
  before a buyout sees the full signed term; the buyout is known from free agency's opening day after the last season
  played); the cost is "PuckPedia's" cap hit, with "Clause data after year 1" on a late signing; then "Adopt both: lock
  the re-fitted price line, bring both branches onto main, run dashboard_refresh.py and trade_refresh.py on the
  laptop, check against the tested runs, and record it."
- CODE (main, 4773efb to 4433672; the lock 4b65e49): `contract_source.py` v1.3, `join_clauses_to_spine.py` v2.1,
  `skater_forward_projection.py` v2.2, `contract_npv.py` v3.1, `rfa_terminal_value.py` v2.8, `participation_model.py`
  v1.9, `xnpv1_price_line.py` v2.3, `goalie_value_engine.py` (samples, cost, carry report), `buried_contract_values.py`
  v1.6; the back-test rules as built 2026-10-19 (`trade_page.season_left_share`, `traded_player_values.py` v1.2,
  `rights_values.py` v1.4, `page_2017_values.py` v1.4, `trade_asset_values.py` v1.1).
- LOCK: `XNPV1_RATE` re-locked on the corrected sample: alpha -0.0043026112, beta 0.0175297693, beta_d_add
  0.0039447231, gamma_term 0.0089105379, n 2,336, rows d9d1d82777bf; term-free 0.0081818739 / 0.0312216498 /
  +0.0140759564. Sample 2,388, fingerprint 12490b6ee630. The 2026-10-14 crosswalk line is superseded.
- CHECKED AGAINST: D33 (the xNPV 1 line, re-locked with Thomas's approval); participation's span, "the production
  engine's locked fix" (end - length + 1), kept for every contract but the 38 that ended early; D28 (extensions count
  from their signing date: unchanged rule); open decision 2 (`first_season_as_of`: unchanged rule, keyed on the chain's
  new first contract); D14(c) (qualify rates: unchanged rule); D11 and D17 (3% growth and discount) unchanged. The cost
  source had no recorded decision (the clause figure came first from the initial commit).
- RESULT: the laptop's data files equal the tested runs. Panel: 3,158 of 7,852 player-pages move by more than $0.01M,
  143 by more than $1M, sum $-236.47M; 3 pages gone. Trade join at the 2025-26 cap $-525.63M -> $-357.29M (contract fix
  alone $-534.21M). Star value 18.18; traded picks $404.71M; all prospects $77.32M.
- CORRECTED: three examples in the questions put to Thomas (Phaneuf's trade already charged through 2020-21 on the
  2017 page; Pacioretty's disagreement is his 2023-24 Washington season; Lehner's $0 is a Vegas season). Session log
  sessions/2026-10-18.md, its 2026-10-20 section.

### Change log, 2026-10-20b (the 15 retentions kept only in the trade ledger's text)

- DECISION (Thomas, 2026-10-20): "Charge the 15 retentions recorded only in the trade ledger's text: read each amount
  from the row text, show me the values before and after, then adopt." `trade_page.retention()` reads the ledger's
  fields where set (72) and the row text where not (15, every one with a decimal share the parser skipped), guarded
  against each other; `traded_player_values.py` v1.3, `page_2017_values.py` v1.5, `buried_contract_values.py` v1.7,
  `trade_asset_values.py` v1.2 read it. Laptop equals the tested run. The 15 acquirers $-73.27M -> $-54.02M, their
  retaining clubs $-19.25M; the join total unchanged at $-357.29M; retained salary in all $-92.63M. No locked decision
  (D1-D33) touched: it completes the retained-salary rule decided 2026-10-19. Session log sessions/2026-10-18.md.

### Change log, 2026-10-20c (the three models put together; the back-test run)

- DECISIONS (Thomas, 2026-10-20, asked before anything ran; each the recommended option): the outcome "Played + rest
  re-valued" (seasons through 2025-26 as delivered, the rest by the same models at the 2026-27 page); the cost of control
  and draftee seasons "The model's rule"; the statistic "Dollar gap per club", which reopens the July convention that
  outputs are surplus ratios (Modeling conventions, "Outputs are surplus ratios"; flagged for review 2026-09-09); a
  contract signed with the acquirer on the trade date "Leave the extension out" (closes the WORK_QUEUE Pacioretty item).
- BUILT: `trade_sides.py` v1.0 (club sides, zero-sum, retention moved once); `traded_player_values.py` v1.4,
  `page_2017_values.py` v1.6 (15 same-day contracts left out; join $-357.29M -> $-274.27M at the 2025-26 cap);
  `pick_curve.py` v1.10 (2018-2025 drafts priced for the back-test, in no fit; the curve's outputs unchanged);
  `40_DOCS/Backtest_Protocol.md` committed before the run (0d898b4), two amendments after the first run (buyouts,
  spellings); `backtest.py` v1.2.
- RESULTS (563 complete trades; sessions/2026-10-20.md has every figure): the forecast's verdict comes true on average
  (slope 0.919 [0.746, 1.061]; the favoured club ahead in 57.2% of trades); players delivered less than forecast (mean
  -$0.341M an asset, p = 0.001); the club taking picks and prospects for players gains in forecast and outcome (+$1.49M,
  +$1.19M a side), a group the draftee costing flag bears on; buyers higher in the standings lose less than forecast
  (+$0.32M, p = 0.014, one of nine tests). Not yet the Game Value check: no group finding is called systematic.
- Locked decisions touched: the surplus-ratio convention (above, Thomas's choice). D11/D17 unchanged (realised seasons at
  actual caps, as the pick curve). D13-D14(c) are forecast rules; the outcome uses whether he played. Session log
  sessions/2026-10-20.md.

### Change log, 2026-10-20d (the qualifying-offer look-ahead fixed; LTIR decided)

- FIX (Thomas, 2026-10-20: "Fix the QO look ahead"): PuckPedia's "UFA no QO" is read only once the club's decision is
  known (free agency open after the contract's last season); before that the expiry is RFA and the D14(c) gate prices
  the walk-away. `rfa_terminal_value.py` v2.9 (expiry_known), `contract_npv.py` 3.2, `rights_values.py` v1.5 (on the
  trade date), `page_2017_values.py` v1.7, `backtest.py` v1.3. Panel: 126 pages up, +$46.1M; traded assets: 20 up,
  +$10.12M; back-test slope 0.918. This revisits the terminal value's "UFA or 'UFA no QO' -> zero" rule (rfa_terminal_value
  rule 1) for valuations dated before the decision; after it, unchanged.
- DECISIONS (Thomas, 2026-10-20): LTIR relief, "All of it", "Outcome + known at trade", from "a real LTIR log", Spotrac's
  pages saved by Thomas. Directed, not built. Session log sessions/2026-10-20.md.

### Change log, 2026-10-20e (LTIR relief built and adopted)

- DECISION (Thomas, 2026-10-20): LTIR spells are "Label + CBA test": Spotrac's "Long-Term IR" spells and any IR spell
  of 24+ days and 10+ team games (CBA 50.10). With the earlier choices ("Fetch a real LTIR log", "All of it", "Outcome +
  known at trade"): `ltir.py` v1.0, `traded_player_values.py` v1.5, `page_2017_values.py` v1.8, `buried_contract_values.py`
  v1.8, `backtest.py` v1.4. The join $-264.15M -> $-216.87M; the back-test's slope 0.741; the players' shortfall gone
  (+$0.014M an asset, p = 0.92); futures-for-players' outcome minus forecast -0.48 (p = 0.031).
- Locked decisions touched: D16(i) (a buried or injured player's cap hit counted in full) is departed from for LTIR
  seasons, as Thomas directed: in the outcome for every LTIR day, in a trade's forecast for a player on LTIR when traded.
  The contract panel and dashboard are unchanged (no LTIR in the contract chain). Session log sessions/2026-10-20.md.

### Change log, 2026-10-20f (the Game Value check of the back-test)

- RUN (Thomas, 2026-10-20: "Run the Game Value check on the back-test's outcomes, as the protocol says"): design and
  verdict rule declared and pushed first (db3e04e); `backtest.py` v1.5, `25_TESTS/backtest_gv_compare.py` v1.0. The WAR
  run reproduces v1.4 exactly. Verdicts: 9 hold on Game Value (the forecast predicts the outcome, slope 0.726 on GV-adj;
  the futures-for-players club ahead; retained salary, nothing back, clause-holder groups), 1 not confirmed (the futures
  group below its forecast), 9 were not WAR findings. Rate-free agreement of club net wins r = 0.901. No locked decision
  touched: it runs the locked validators (2026-07-04, 2026-07-14) at trade level, as deferred in July. Session log
  sessions/2026-10-20.md.

### Change log, 2026-10-21 ("Valuing Players, Draft Picks, and Prospects" v3)

- DOCUMENT: Thomas's first round of notes on v2 (14 comments) done throughout; `model_doc.js` v3.0 and
  `model_doc_figures.py` v3.0 (every guard PASS) rebuild the document on the model as it runs after 2026-10-20: the two
  traded players valued as `traded_player_values.py` v1.5 values them, the clubs' sides from `trade_sides.csv`. Three
  prospect tests re-run on today's rows (stale outputs). No model change; no locked decision (D1-D33) touched.
- NEW: `40_DOCS/Valuing_Players_Feedback.md` (his notes, themes, checks); seven CLAUDE.md rules from them. His annotated
  v2 kept in `90_ARCHIVE/2026-10-21/`.
- WORK_QUEUE: the read item now points at v3; the two items decided 2026-10-20 removed from it. Asked in chat, not
  queued: the trade ledger's source (Thomas: PuckPedia; `trades.db` and DECISIONS 2026-09-14e: CapFriendly).
- MANIFEST: rows for the two scripts and the document updated; the feedback file added. Session log sessions/2026-10-21.md.

### Change log, 2026-10-21b ("Valuing Prospects" brought to the model after 2026-10-20)

- DOCUMENT: `prospect_model_doc.js` v2.6 rebuilds "Valuing Prospects" on today's outputs; the fit rows described as inside
  club control (prospect_values.py v1.11); linear production's verdict (p = 0.053) and draft position's from D+5
  (+$0.07M, p = 0.944) now follow the numbers. Two finished tests re-pinned to today's rows (v1.4). No model change; no
  locked decision (D1-D33) touched. MANIFEST rows updated. Session log sessions/2026-10-21.md.

### Change log, 2026-10-21c (Thomas's second round of notes on "Valuing Players, Draft Picks, and Prospects")

- NOTES: 39 comments and 15 text edits on v3, transcribed with themes and the work they ask for in
  `40_DOCS/Valuing_Players_Feedback.md` (Round 2); his annotated copy committed as saved and kept in `90_ARCHIVE/2026-10-21/`.
  Seven CLAUDE.md rules from them. No model change yet; no locked decision (D1-D33) touched.
- WORK_QUEUE: a "Do" item for the round's model work and the rebuild, ahead of the read item. Session log
  sessions/2026-10-21.md.

### Change log, 2026-10-21d (the round-2 notes discussed; decisions before any test)

- DECIDED (Thomas, in chat): drop linear production from the prospect model; check every adopted regression for terms
  not statistically significant, by a rule agreed before any result (MODEL_DIRECTIVES, "Thomas's second round of
  notes", item 2); tests of the games share's position term, floor and centring, the games weighting and the counting
  threshold; a contract signed on the trade date left out of the chance of playing as of the value; a design for
  pricing over the term; goaltenders after skaters; one re-lock after all forecast changes.
- RECORDED BEFORE THE RERUN: these changes do not come from the back-test's outcomes.
- Nothing built. Session log sessions/2026-10-21.md.

### Change log, 2026-10-21e (prospect model: linear production kept)

- DECIDED (Thomas): keep linear production in the prospect model, reversing 2026-10-21d's item 1 after
  `25_TESTS/prospect_linear_drop_centre.py` v1.0 showed that without it the traded prospects' value and the term's
  significance both hang on the centre of age. "Valuing Prospects" to explain why the coefficient's p-value is not the
  test of whether it belongs. No code change; no locked decision touched.

### Change log, 2026-10-21f (the forecast audit decided)

- DECIDED (Thomas): drop the games share's defenceman term and the chance of playing's age squared and seasons since
  debut; keep the no-contract-record marker; games-share floor 0; age centred at 27.22; keep the games weighting; keep
  10 games. MODEL_DIRECTIVES, "The forecast audit decided". Touches D33's forecast specification (the games-share and
  chance-of-playing inputs, as adopted 2026-10-05); a deliberate revisit by Thomas. Re-lock pending.

### Change log, 2026-10-21g (the prospect check and the goaltender review decided)

- DECIDED (Thomas): prospects without the no-record indicator, production from D+5 kept; goaltenders with a straight-line
  age term, a price line refitted on the pulled forecast dated at the signing (censored, with term), a chance of playing
  by season ahead in place of the exit chain, the two Matt Murrays apart; the 35% pull, no games filter and the pooled
  control weight kept. MODEL_DIRECTIVES, "The prospect check and the goaltender review decided". Revisits the goalie
  model's July decisions (no aging curve, the goalie rate, the exit hazard for goalies; D18's goalie side). Being built.

### Change log, 2026-10-21h (goaltender line locked; everything rerun; the back-test)

- LOCKED (Thomas, option 1): contract_npv.GOALIE_RATE, the goaltender line on the track-record forecast dated at the
  signing, censored, with term; values on the forecast with its age term. MODEL_DIRECTIVES item 4 of "The prospect check
  and the goaltender review decided" reads: fitted on the forecast WITHOUT the age term (decided after
  goalie_line_check.py), applied to the forecast with it.
- BUILT: rights_values v1.6, pick_curve v1.11, backtest v1.6; prospect_values' guard against the looks refits their
  columns with the dropped indicator. Dashboard chain, trade chain, back-test and Game Value check rerun (session log).
- WORK_QUEUE: the do-not-run item replaced by the next steps (the two documents; the PROJECT_STATE refresh). CLAUDE.md:
  the locks in force. MANIFEST rows updated.

### Change log, 2026-10-22 (PROJECT_STATE refresh, v3.5)

- REFRESH (Thomas: "Do the PROJECT_STATE refresh first"): PROJECT_STATE v3.5, generated 2026-10-22, due 2026-10-29. The
  current state, the model as built, the figures in force and the inventory rewritten from the code (versions as
  printed) and the 2026-10-21 runs; the 2026-10-14 sections moved to History unchanged. Session logs 2026-10-14 to
  2026-10-21 read; git log for 00_STATE and 20_CODE cross-checked (104 commits). STANDING_FLAGS: the goaltender
  birthdate flag resolved. Questions for Thomas: listed in sessions/2026-10-22.md.

### Change log, 2026-10-22b ("Valuing Prospects" rebuilt on the model as it runs)

- DOCUMENT (Thomas: "rebuild Valuing Players, Draft Picks, and Prospects v4 and Valuing Prospects on the model as it now
  runs"): "Valuing Prospects" built by `prospect_model_doc.js` v3.0 from `prospect_doc_figures.py` v3.0: no no-record
  indicator; why linear production stays, with the centring test as Table 11 (read from its output, guarded); production
  from D+5 kept, with its numbers; Thomas's round-2 writing rules applied. `model_doc.js` v4.1: one personified phrase
  fixed, the player document rebuilt. No model change. MANIFEST rows for both builders, the figures script and both
  documents updated. Session log: sessions/2026-10-22.md.


### Change log, 2026-10-22c (independent document review and rewrite)

- DOCUMENT: Reviewed both supplied drafts and all 39 old-draft comments; created a separate independent rewrite and review in 40_DOCS/Model_Explanation_Review. Detailed tests remain beside each model component, as Thomas requested. Current code and saved outputs checked; 17 arithmetic reconciliation assertions passed. No full pipeline rerun or model change. Both Word documents rendered and all 26 pages visually inspected. Supplied documents and the pre-existing edited Valuing Prospects.docx preserved. See sessions/2026-10-22c.md.

### Change log, 2026-10-22c ("Valuing Players" v4 revised: xNPV, Word equations, the review's fixes)

- TERM (Thomas, 2026-10-22: "retire using Surplus Value ... use Expected Net Present Value and xNPV"): in the documents an
  asset's value is its expected net present value (xNPV), a played career's its NPV, a season's value less cost its net
  value. No model change. CLAUDE.md: two rules (the term; label a column from the code that fills it).
- DOCUMENT: `model_doc.js` v4.2 and `model_doc_figures.py` v4.1 rebuilt "Valuing Players, Draft Picks, and Prospects" with
  Astra's review's confirmed errors fixed, repeated explanations cut, equations as Word equations, every table, figure,
  appendix and Thomas's edits kept. `25_TESTS/pick_choices_current.py` v1.0 re-measured Appendix C's five qualifying-offer-era
  effects on the arbitration cost. MANIFEST updated. Session log: sessions/2026-10-22.md.

### Change log, 2026-10-23 (Stata data for the pick and prospect regressions)

- TOOL (Thomas: "create a small handful of master csvs that I can use when in stata"): `20_CODE/stata_export.py` v1.0
  writes the pick curve's and the prospect model's regression data to `30_OUTPUT/stata/` (draft_players.csv,
  prospect_seasons.csv, production_seasons.csv) from prospect_values' own functions, and refits the pick curve and
  "Valuing Prospects" Tables 2 and 9 from the CSVs (all five checks PASS on prospect_values v1.12, pick_curve v1.11).
  Codebook: `40_DOCS/Stata_Data_Codebook.md`. No model change. CLAUDE.md: the run line and two rules (wait for data Thomas
  can supply; no Stata runs unasked). MANIFEST: two rows. Session log: sessions/2026-10-23.md.

- TOOL (Thomas: "you should probably create stata csvs for everything"; scope and "every page" his): 
  `20_CODE/stata_export_players.py` v1.0 (the skater and goalie price lines; the games share, chance of playing and goalie
  age term on every page 2010-2026) and `20_CODE/stata_export_backtest.py` v1.0 (the back-test's tests A, B and C for the
  WAR and both Game Value runs; Game Value's validation regressions and goals per win). Every refit from the CSVs equals
  the model (the locked lines to 1e-8, the page fits to 1e-9 and 1e-6, the back-test's 29 estimates a run to 1e-9).
  No model change. Codebook rewritten for all fourteen CSVs; CLAUDE.md run line; MANIFEST rows.

### Change log, 2026-10-23b (back-test and document items decided; the age tests run)

- DECIDED (Thomas): no draftee-costs-at-actual-pay sensitivity; the star group left out of the back-test's reported
  results, to revisit later (`40_DOCS/Backtest_Protocol.md` amendment 5; `backtest.py` unchanged); the reason for no
  draft intercepts in the pick curve confirmed; the five references to be checked later.
- TEST (the supervisor meeting's action item; Thomas: "some form of actual discounting (X/y^z)"):
  `25_TESTS/prospect_age_discount_look.py` v1.0 scores age alone, age-adjusted points (a straight-line markdown and a
  discount P / y^age) and production's value discounted against production x age, on R-squared, significance (the
  discount's by resampling players) and economic significance, held-out error beside. No model change; the form is
  Thomas's decision. WORK_QUEUE: the meeting's action items added. MANIFEST: one row. Session log: sessions/2026-10-23.md.

### Change log, 2026-10-24 (do the prospect terms need their own coefficient each season?)

- TEST (Thomas, from the supervisor's question): `25_TESTS/prospect_pooled_terms_look.py` v1.0 pools production, the
  age term, or both across the seasons after the draft (only the star chance by season in the last). The adopted model,
  every term by season, is best on R-squared (0.1998 against 0.1577 to 0.1983), adjusted R-squared and held-out error;
  equal coefficients are rejected for production (Wald p = 3.2e-07) and the age term (p = 0.018). Verdicts checked under
  three age measures. No model change. Also: the y profile and the Stata steps for the discounted-points form (chat).
  WORK_QUEUE, MANIFEST, session log sessions/2026-10-23.md.

### Change log, 2026-10-24b (the prospect age form kept)

- DECIDED (Thomas: "for now I will say to keep the model as is"): production x age stays the prospect model's age term;
  the discount forms are recorded as tested (MODEL_DIRECTIVES directive 6). No code change, no rerun. WORK_QUEUE items 1
  and 2 closed. Session log: sessions/2026-10-23.md.

### Change log, 2026-10-24c (defenceman terms in the pick curve and the prospect model)

- TEST (Thomas: "i want you to run all those tests"): `25_TESTS/defence_terms_look.py` v1.0. Pick curve: defenceman x
  star chance statistically significant (p = 0.002; defencemen $11.15M against $21.04M); with goaltender x star chance,
  goaltenders $70.97M. Prospect model: defenceman x production jointly significant (p = 0.033), held-out not better at 5%;
  defenceman x star chance not (p = 0.139). No model change; Thomas decides. WORK_QUEUE item 5, MANIFEST, session log
  sessions/2026-10-23.md.

### Change log, 2026-10-24d (defenceman x production in the prospect model)

- DECIDED (Thomas: "ok go for it"): defenceman x production enters the prospect model in every season after the draft
  (`prospect_values.py` v1.13; MODEL_DIRECTIVES directive 6). Downstream re-run on the desktop: trade chain (17 of 17),
  `backtest.py` v1.7 and both Game Value runs (slope 0.748; verdicts unchanged), `stata_export.py` v1.1 and
  `stata_export_backtest.py` (PASS). Traded prospects: drafted $76.28M, undrafted $7.09M. PROJECT_STATE (prospects,
  back-test rows), WORK_QUEUE item 5, codebook, MANIFEST, CLAUDE.md (one rule), session log sessions/2026-10-23.md.

### Change log, 2026-10-24e (one star value in the pick curve)

- DECIDED (Thomas): the pick curve keeps one star value; defenceman x star chance (p = 0.002) reported in the document as
  tested, a pick traded before its draft having no position. No code change. Session log sessions/2026-10-23.md.

### Change log, 2026-10-27 ("Valuing Prospects" v4.0)

- DOCUMENT (Thomas: "rebuild Valuing Prospects now with all of those changes, carrying my Word edits into the builder"):
  `25_TESTS/prospect_doc_figures.py` v4.0 fits every model the document compares with one engine on the 12,996
  prospect-seasons (R-squared from zero, adjusted, Wald tests clustered by player, traded totals, held-out error); guards
  PASS (the adopted model's columns, fitted values and each traded prospect's value; seven held-out errors, three
  R-squared and the defenceman test reproduce their recorded tests). `25_TESTS/prospect_model_doc.js` v4.0 builds
  `40_DOCS/Supervisor_Drafts/Valuing Prospects.docx` (19 pages): the meeting of 2026-10-23's measures and full equations;
  Section 4 Defencemen (the meeting's wording; the pick curve's position result as tested); the age-form and pooled-terms
  tests; xNPV / remaining NPV for "surplus"; Thomas's v3.0 Word edits carried in and checked present. No model change.
  His edited v3.0 is in git (acc5d67) and `90_ARCHIVE/2026-10-27/`. Codebook table numbers updated. MANIFEST four rows.
  WORK_QUEUE items 3 to 6. Session log sessions/2026-10-27.md.

### Change log, 2026-10-27b ("Valuing Prospects" v4.1, shorter)

- DOCUMENT (Thomas: "Just try to shorten the document a bit"): `prospect_model_doc.js` v4.1; his four Word edits of v4.0
  carried in (his copy committed before the rebuild); the pooled-terms section and the discounted-points table cut, the
  Defencemen section trimmed; 5,581 words, 18 pages. No model change. MANIFEST two rows, WORK_QUEUE item 6, session log
  sessions/2026-10-27.md.

### Change log, 2026-10-27c ("Valuing Prospects" v4.2)

- DOCUMENT: Thomas's Word edits of v4.1 carried into `prospect_model_doc.js` v4.2 (his copy committed first, 43b4ecb);
  his two comments answered: the same percentage decline of the star value tested (`prospect_doc_figures.py` v4.1,
  delta-method Wald, p = 0.094, not rejected) and "the season he was drafted (D0)". No model change. MANIFEST three rows,
  WORK_QUEUE item 6, session log sessions/2026-10-27.md.

### Change log, 2026-10-27d ("Valuing Prospects" v4.3)

- DOCUMENT (Thomas: "Apply cuts 1 to 19 and the 2,316 fix"): `prospect_model_doc.js` v4.3; 4,903 words, 16 pages. No
  model change. MANIFEST two rows, WORK_QUEUE item 6, session log sessions/2026-10-27.md.

### Change log, 2026-10-27e (the reporting rule; Stata commands; the player document v4.3)

- DECIDED (Thomas): every model choice is tested by significance and held-out error; a document states the p-value and
  reports held-out error only where the significance test is inconclusive (MODEL_DIRECTIVES, 2026-10-27).
- DOCUMENT: codebook section 8 (Stata commands for each test in "Valuing Prospects" v4.3, untested in Stata); "Valuing
  Players, Draft Picks, and Prospects" v4.3 (`model_doc.js` v4.3, `model_doc_figures.py` v4.2, every guard PASS) on the
  model as of today and the rule; Thomas's two Word edits of v4.2 carried in. No model change. "Valuing Prospects" sent
  (Thomas). MANIFEST four rows, WORK_QUEUE items 5, 6 and 6a, session log sessions/2026-10-27.md.

### Change log, 2026-11-08 (decisions on open items; the Stata walkthrough)

- DECIDED (Thomas): undrafted prospects all on NHL contracts, and the chance of playing before 2019 not seeing contracts,
  are stated limitations (STANDING_FLAGS); no save-percentage test for goaltender prospects. DROPPED: the back-test's star
  group, goaltender prospects, the five references (for now). LATER: offer sheets, "not at this time". WORK_QUEUE updated.
- BUILT (Thomas: "simple and ready to go", one command, comprehensive): `stata_refresh.py` v1.0, `stata_expected.py`
  v1.0, `stata_walkthrough_template.do`, `xnpv_load.do`; `stata_export.py` v1.2, `stata_export_players.py` v1.1,
  `stata_export_backtest.py` v1.1; the guide `40_DOCS/Stata_Data_Codebook.md` rewritten step by step (steps 0 to 32).
  Every export guard PASS; every recorded Wald statistic reproduced from the CSVs. No model change; untested in Stata.
  CLAUDE.md's Stata paragraph, MANIFEST eight rows, session log sessions/2026-11-08.md.

### Change log, 2026-11-08b (the Stata guide as commands only)

- DOCUMENT (Thomas: "I wanted the md file to just be the command I need to write out to get the regression for each
  thing"; "I want to import csvs"): `40_DOCS/Stata_Data_Codebook.md` is the commands alone by pillar; each section imports
  its CSV; `xnpv_load.do` (frames) retired to `90_ARCHIVE/2026-11-08/`; the do-file renumbered 1 to 31 to match;
  `stata_refresh.py` v1.1 checks the guide against the do-file. No model change. CLAUDE.md rule; MANIFEST three rows and one
  removed; session log sessions/2026-11-08.md.

### Change log, 2026-11-08c (the Stata variables described)

- DOCUMENT (Thomas: a short description of the variables involved): a variable table under each Load block of
  `40_DOCS/Stata_Data_Codebook.md`; `label variable` lines after each import in the do-file template. No model change.
  MANIFEST three rows; session log sessions/2026-11-08.md.

### Change log, 2026-11-08d (each Stata command in plain English)

- DOCUMENT (Thomas: "I need to know what the commands do"): a plain-English line above every command in
  `40_DOCS/Stata_Data_Codebook.md` and a table of the recurring option words. No model change. MANIFEST one row; session
  log sessions/2026-11-08.md.

### Change log, 2026-11-09 (the Stata names and equations)

- DECIDED (Thomas: "Apply as listed"): plain names for every variable the Stata commands use; leaner CSVs; an equation
  line per regression. BUILT: `stata_refresh.py` v1.2 (`RENAMES`, `check_names`), the do-file template and
  `40_DOCS/Stata_Data_Codebook.md` in the new names with 68 equation lines. Every check PASS; key regressions refitted from
  the renamed CSVs equal the do-file's figures. No model change. CLAUDE.md's Stata paragraph; MANIFEST three rows; session
  log sessions/2026-11-09.md.

### Change log, 2026-11-09b (each Stata step runs on its own)

- DOCUMENT: steps 8 and 15 refit the regression their tests read (Thomas's first Stata run stopped at step 8 run alone).
  No model change. MANIFEST two rows; session log sessions/2026-11-09.md.

### Change log, 2026-11-09c (paste-ready Stata blocks)

- DOCUMENT (Thomas): every command on one line (no `///`); the guide's blocks hold only commands, with each description
  and equation as text above it. No model change. MANIFEST two rows; session log sessions/2026-11-09.md.

### Change log, 2026-11-09d (a defenceman dummy tested)

- TESTED (Thomas: "run the test"; report only): `25_TESTS/defence_dummy_look.py` v1.0. A defenceman dummy in the prospect
  model is not statistically significant alone (p = 0.092) and adds nothing given defenceman x production (p = 0.20), which
  stays significant given the dummy (p = 0.0044); held-out error lowest for the adopted model. No model change. MANIFEST one
  row; session log sessions/2026-11-09.md.

### Change log, 2026-11-11 (the back-test's exploratory cuts)

- CHECKED: the back-test's outputs (2026-10-24) are current; the 2026-11-08 dashboard refresh left the contract-side
  inputs byte-identical (the 2026-11-08 log's "moved the contract side" is corrected in sessions/2026-11-11.md).
- DECIDED (Thomas: "Yes, dollar gap"): exploratory cuts are measured by the dollar gap per club side, not a ratio.
- RUN (report only): `25_TESTS/backtest_cuts.py` v1.0 on cuts declared in `40_DOCS/Backtest_Protocol.md` before they were
  computed (commit ba0e7c4). Results in sessions/2026-11-11.md. No model change. MANIFEST one row.

### Change log, 2026-11-11b (the PuckPedia trades export reconciled against the trade ledger)

- CHECKED (Thomas: "Extend", "Yes, reconcile"; report only): `25_TESTS/trade_ledger_reconcile.py` v1.1. From 2019-20 on the
  export holds 317 of the ledger's 320 trades and the same acquiring club for 1,037 of 1,044 matched assets; the cap-hit
  differences are retention, minor-league players and buried-contract relief. The export lacks the ledger's minor-league
  and signing-rights flags and 14 of 71 conditional flags. No model change; nothing extended. MANIFEST one row; session
  log sessions/2026-11-11.md.

### Change log, 2026-11-11c (the trade ledger extended to March 2026; the cuts replicated)

- BUILT (Thomas: "Yes, build it"): `trade_ledger_extend.py` v1.0 writes `30_OUTPUT/trades_extended.db` from PuckPedia's
  trades export (518 trades after 2022-03-28); the trade scripts read it only when `XNPV_TRADES_DB` names it. Validated
  on 2019-22 (844 of 855 matched assets equal to $1,000). `pick_curve.py` not switched (it would change the fit).
- FIXED: `trade_refresh.py --output-dir` copies `goalie_birthdates.csv`. `prospect_values.py`: eleven reviewed spellings.
- RUN (report only): the trade chain and back-test on the extended ledger into `30_OUTPUT/_extended_run/`;
  `backtest_cuts.py` v1.1 on the new and all trades, declared in the protocol first. The declared window's values and
  results are unchanged. No model change. MANIFEST rows updated; session log sessions/2026-11-11.md.

### Change log, 2026-11-11d (the pick curve's rights rule on the ledger to 2026)

- MODEL (Thomas: "Yes, switch"): `pick_curve.py` v1.12 reads `trades_extended.db` for the rule on rights that lapsed. One
  fitted player changes (the star value $18.288594M -> $18.288394M); eleven draftees of 2018-2023 change from lapsed to
  traded. `trade_refresh.py` v1.1 (18 steps). Protocol amendment 6.
- RE-RUN: the trade chain, back-test, Game Value check, cuts and Stata files, live and extended. Declared back-test:
  picks' mean outcome minus forecast -0.198 -> -0.188; nothing else moves beyond the second decimal.
- SET ASIDE: `defence_terms_coefficients.csv` (the prospect step's defenceman guard does not run) and the documents'
  `numbers.json` files (the Stata export's document checks do not run); each predates the switch and its test cannot be
  re-run as written. Copies in `30_OUTPUT/_before_switch/`. MANIFEST rows updated; session log sessions/2026-11-11.md.

### Change log, 2026-11-12 (four more exploratory cuts: top picks held, cap pressure, offer sheets, GM tenure)

- RUN (Thomas: "continue with 5a, 8, 16, and GM tenure"; report only): `25_TESTS/backtest_cuts_more.py` v1.1 on the
  extended run, declared in the protocol first (bc1118c). Results in sessions/2026-11-12.md. The general managers' dates
  are Wikipedia's club lists; five of the eight offer-sheet threshold years are recalled, not read from a printed source.
  No model change. MANIFEST one row.

### Change log, 2026-11-12b (offer-sheet thresholds as printed)

- DATA (Thomas supplied the 2018-2025 table): `backtest_cuts_more.py` v1.2 reads the printed thresholds. No result
  changes (no contract changes tier). MANIFEST one row; session log sessions/2026-11-12.md.

### Change log, 2026-11-12c (why traded contracts carry negative values)

- TESTED (Thomas: "start with 1"; report only): `25_TESTS/contract_value_by_age.py` v1.1. The negative level of traded
  players' values is the remaining-term rule (directive 4 as built), measured on every contract as it ages; selection
  adds under $1M and the forecast is not the source. STANDING_FLAGS entry; no model change. MANIFEST one row; session
  log sessions/2026-11-12.md.

### Change log, 2026-11-12d (the original-term sensitivity)

- BUILT, off by default: `XNPV_TERM_BASIS=original` (`skater_forward_projection.py`, `contract_npv.py`,
  `page_2017_values.py`, `backtest.py`); unset, every extended-run value is reproduced exactly. Protocol declaration
  before the run. `backtest_cuts.py` v1.3.
- RUN (report only): the back-test and every cut on the original term, into `30_OUTPUT/_original_term_run/`. Traded
  players' forecast -$1,028.5M -> -$108.1M; priced findings mostly hold, outcome findings mostly do not (session
  2026-11-12). No model change: directive 4's term basis is open for Thomas. MANIFEST rows updated.

### Change log, 2026-11-15 (does term carry quality the forecast misses?)

- TESTED (Thomas: "Yes, run it"; report only; declared 9ff10d0): `25_TESTS/term_quality_test.py` v1.1. Per extra year of
  term, out-performance of +$0.08M to +$0.17M a season, 9% to 20% of the term premium. No model change; the term basis
  stays open for Thomas. STANDING_FLAGS updated; MANIFEST one row; session log sessions/2026-11-15.md.

### Change log, 2026-11-15b (term basis)

- DECIDED (Thomas: "Keep term left"): mid-contract seasons stay priced on the term left (directive 4 as built). The
  original-term run is the sensitivity. No code change. STANDING_FLAGS entry closed; session log sessions/2026-11-15.md.

### Change log, 2026-11-15c (which findings survive each other)

- RUN (Thomas: "Yes, run it"; report only; declared 15a705d): `25_TESTS/joint_regression.py` v1.1 on 913 two-team trades.
  Outcome results that survive the others: main player 28 to 31, a clause, a defenceman. Pricing only: futures for
  players, cap dumps, one asset for two or more, the new GM. Deadline buyer and retained salary absorbed. MANIFEST rows;
  session log sessions/2026-11-15.md.

### Change log, 2026-11-15d (the seasons played only)

- RUN (Thomas: "Yes, run it"; report only; declared 49cf206): the cuts and the joint regression on the outcome through
  2025-26 only. The three surviving outcome findings (age 28 to 31, a clause, a defenceman) hold on the seasons played.
  `backtest_cuts.py` v1.5, `joint_regression.py` v1.2. Session log sessions/2026-11-15.md.

### Change log, 2026-11-15e (PROJECT_STATE refresh, v3.6)

- REFRESH (Thomas: "Refresh state first"): PROJECT_STATE v3.6, Generated 2026-11-15, due 2026-11-22. Current state, model
  as built, figures in force and inventory rewritten from the code and the runs of 2026-11-11 to 2026-11-15; the back-test's
  findings added; the 2026-10-22 sections moved to History unchanged. WORK_QUEUE: a new live list (six items, each with
  what Thomas is asked to do); the old one kept, renamed. CLAUDE.md's state summary updated. Session logs 2026-10-23 to
  2026-11-15 read; commits checked against them.

### Change log, 2026-11-15f (clustered standard errors; outcome on price by group)

- RUN (Thomas: "Yes, re-run them"; report only; declared 762307a): `25_TESTS/groups_clustered.py` v1.0. Clustered
  intervals equal the resampled ones (width ratio 0.95 to 1.06). Holm, declared window: four outcome groups on WAR. With
  the price held, no group's outcome differs from what its price predicts in the declared window, except defencemen in
  the joint regression. MANIFEST one row; session log sessions/2026-11-15.md.

### Change log, 2026-11-15g (the defenceman checks)

- RUN (Thomas: "Yes, run them"; report only; declared 345700a): `25_TESTS/defence_checks.py` v1.1. Traded defencemen
  delivered their forecast by games, ice time and every part of WAR; defenceman club sides came out as priced. The
  price-held defenceman coefficient was the contrast with forward sides, which beat their price on what they gave. The
  reading that the models overvalue defencemen is withdrawn. MANIFEST one row; session log sessions/2026-11-15.md.

### Change log, 2026-11-15h (the findings in Stata)

- BUILT (Thomas: "some way to verify what you're saying through stata"): `stata_export_backtest.py` v1.2 (two CSVs and
  their expected figures, checked against `groups_clustered.csv`), `stata_refresh.py` v1.3, the do-file template's Part 6
  and the guide's "Findings" section. Untested in Stata. MANIFEST rows; session log sessions/2026-11-15.md.

### Change log, 2026-11-15i (the bullet-point writeup)

- DOCUMENT (Thomas): `40_DOCS/Back-test Findings and Methods.docx`, built by `25_TESTS/findings_doc.js` v1.0 on the five
  agreed take-aways. No model change. MANIFEST one row; session log sessions/2026-11-15.md.

### Change log, 2026-11-17 (the clause checks)

- RUN (Thomas: "Yes, run them"; report only; declared 89f1b3b): `25_TESTS/clause_checks.py` v1.2. The clause effect is
  the main player's cap hit (each $1M: -0.98 priced, -0.54 outcome); not the free-agent signing, not reputation. The cap
  hit also absorbs the futures-for-players result. Take-aways 2 and 3 open for Thomas. MANIFEST one row; session log
  sessions/2026-11-17.md.

### Change log, 2026-11-17b (what the cap hit explains; who clubs overpay)

- RUN (Thomas; report only, exploratory; declared bd58087): `25_TESTS/who_overpaid.py` v1.0. The cap hit absorbs the
  clause, futures-for-players, cap-dump and 32+ results and replicates after 2022. Without it, clubs overpay for players
  aged 28 and over, former top-15 picks and clause players (price and outcome), defencemen (outcome). Trade prices follow
  about a quarter of contract-value differences. Take-aways open for Thomas. MANIFEST one row; session log 2026-11-17.

### Change log, 2026-11-17c (who is overpaid on mature outcomes; model error or the market)

- RUN (Thomas: "Yes, run both"; report only; declared b2ad2f3): `25_TESTS/who_overpaid_checks.py` v1.1. Clause and
  former-top-15-pick results replicate after 2022 and on the seasons played; age 28 to 31 on the seasons played and the
  declared window. With model error removed (two-stage) prices follow about 40 cents per dollar of contract value.
  MANIFEST one row; session log sessions/2026-11-17.md.

### Change log, 2026-11-17d (the take-aways and the writeup rebuilt)

- DECIDED (Thomas: "Yes, rebuild them"): take-aways 2 and 3 replaced by who is overpaid (age, pedigree, clauses) and how
  prices follow contract quality (about 40 cents a dollar). `findings_doc.js` v1.1 rebuilds the writeup. MANIFEST one row;
  session log sessions/2026-11-17.md.

### Change log, 2026-11-17e (the writeup rewritten for readability)

- DOCUMENT (Thomas): `findings_doc.js` v2.0 writes `40_DOCS/Trade Back-test, What We Found and How.docx`, rewritten from
  scratch in plain point form; findings unchanged. MANIFEST one row; session log sessions/2026-11-17.md.

### Change log, 2026-11-18 (the writeup revised on Thomas's comments)

- DOCUMENT (Thomas's 35 comments and edits): `findings_doc.js` v2.1 writes `40_DOCS/Trade Back-test, What We Found and How,
  revised.docx`; offer sheets dropped from the paper (Thomas); Holm's adjustment left out pending his call (no finding
  changes). RUN (Thomas's request; report only; declared after a first count): `25_TESTS/played_out_trades.py` v1.0, 197
  of 563 trades in 2017-22 fully played out. WORK_QUEUE live item 1 and the offer-sheet entry; protocol amendment; MANIFEST
  two rows; session log sessions/2026-11-18.md.
- DECIDED (Thomas: "Keep it as a check, remove Holm, no re-run"): played-out trades a check, not the main test; Holm's
  adjustment out of the writeup; no signed-term re-run of the who-is-overpaid regression. WORK_QUEUE live item 1; session log.
- RUN (Thomas; report only; declared 947764b): `25_TESTS/who_overpaid_any.py` v1.0, who is overpaid with each characteristic
  from any player received; the findings keep their direction and significance on all trades, age and pedigree about a
  fifth smaller. FOUND: the clause flag is any player received (backtest.py g_clause), mislabelled "main player" since;
  writeup builder v2.2 (not yet written to 40_DOCS) and the Stata codebook corrected. MANIFEST rows; session log.
- DOCUMENT (Thomas's second round): `findings_doc.js` v2.3 writes `40_DOCS/Trade Back-test Findings.docx`; RUN
  `who_overpaid_checks.py` v1.2 (resampled standard errors and p-values for the two-stage rows; intervals unchanged).
  WORK_QUEUE 1 and 1b (his note for the paper); MANIFEST rows; session log.
- DOCUMENT (Thomas: "Move to limits"): `findings_doc.js` v2.4, the term section folded into one limit. MANIFEST row.
- DECIDED (Thomas: "switch to just yes or no on the trade types, not by if it's the player with the highest cap"): the
  who-is-overpaid regression uses each characteristic from any player received; the main-player rule is a sensitivity.
  RUN `who_overpaid_any.py` v1.1 (protocol amendment). DOCUMENT `findings_doc.js` v2.5. CLAUDE.md rule added. MANIFEST rows;
  WORK_QUEUE item 1; session log.
- DECIDED (Thomas: "I want to report both sides. One with the biggest contract lens and one without it"; replaces the
  any-player-only decision above): both rules reported side by side. DOCUMENT `findings_doc.js` v2.6. WORK_QUEUE 1a;
  MANIFEST row; session log.
- DECIDED (Thomas: "Keep age as a headline finding, yes check all other categories for the any player version"). RUN
  (report only; declared dbd6855): `25_TESTS/groups_any.py` v1.0, the five one-player categories with an any-player version;
  no conclusion changes. DOCUMENT `findings_doc.js` v2.7. WORK_QUEUE 1a; MANIFEST rows; session log.
- DECIDED (Thomas, third round of notes on the findings document): every characteristic and category under both rules; under
  the any player rule the measured characteristics are totals (games share cap-weighted). RUN (report only; declared 247f5d6):
  who_overpaid_any.py v1.2, groups_any.py v1.1, trend_both.py v1.0. DOCUMENT findings_doc.js v2.8 (his annotated copy
  committed first, 0689571). WORK_QUEUE 1a; MANIFEST rows; session log.
- DECIDED (Thomas: "Cap-weighted"): under the any player rule, production, the record above the forecast and the games share
  are cap-weighted averages over the players received. RUN who_overpaid_any.py v1.3 (protocol amendment 5452b68). DOCUMENT
  findings_doc.js v2.9. WORK_QUEUE 1a closed; MANIFEST rows; session log.
- DECIDED (Thomas: "I would do 2017-22 for both trade day and realized value"; "All trades, played seasons"): the findings
  document on the declared window; Section 4 on all trades with the correction instrumented by the seasons played; the
  final-season restricted free agent and late picks added to the joint regression ("it really should be added"). RUN
  (report only; protocol 2ec8523, 906b4c2): who_overpaid_any.py v1.4, groups_any.py v1.2, trend_both.py v1.1,
  who_overpaid.py v1.1. DOCUMENT findings_doc.js v3.0 (his annotated copy 68fcf09). PROJECT_STATE line; WORK_QUEUE 1a
  (the defenceman question open); MANIFEST rows; session log.
- DECIDED (Thomas: "Yes, move to Section 3"): the defenceman is a finding under the main player rule (joint regression,
  2017-22); it does not meet the rule in the Section 3 regression or under the any player rule, and the document says so.
  DOCUMENT findings_doc.js v3.1. WORK_QUEUE 1a; PROJECT_STATE line; MANIFEST row; session log.
- DECIDED (Thomas: "I want to see handedness, size, playoff performance, and European or not"; "Both terms", "Height and
  weight", "Fetch spring 2017"). RUN (report only; protocol 973c3e8): `25_TESTS/traits_test.py` v1.0. None is a finding.
  MANIFEST row; session log.
- RUN (Thomas: "Replace 28-31 and 32+ with just 28+ ... curious"; report only; protocol 395c98c): age_band_test.py v1.0,
  groups_any.py v1.3 part 6, traits_test.py v1.1. The findings document unchanged. WORK_QUEUE 1c (the traits tested, for
  the paper's second reader); MANIFEST rows; session log.
- DECIDED (Thomas: "Keep the two bands"): age 28 to 31 and 32 or over stay the main specification; 28 and over is a
  sensitivity only (age_band_test.py, groups_any.py part 6). Session log.
- DOCUMENT (2026-11-19; Thomas's fifth round, "Maybe swap sections 4 and 5"): findings_doc.js v3.2, Sections 4 and 5
  swapped, the defenceman in Section 4 with its regression; his annotated copy 479489f. MANIFEST row; session log 2026-11-19.
- RUN (report only; protocol 0349335; Thomas: "let's see the results of this change"): one_regression.py v1.0, the two
  regressions merged; groups_any.py v1.4 (flags written, results unchanged). Open: whether it replaces the two. MANIFEST
  rows; session log.
- RUN (Thomas: "Drop the below average one"; protocol 08b8a87): one_regression.py v1.1, the below-average top-15 term
  left out of the merged regression. Still report only. MANIFEST row; session log.
- DECIDED (Thomas: "Yes, rewrite"): one regression replaces the two in the findings document (protocol e289869);
  findings_doc.js v3.3 (not yet written: the document is open). PROJECT_STATE line; WORK_QUEUE 1a; MANIFEST; session log.
- RUN (Thomas: "I want as many usable trades in the sample as possible"; protocol d9c96d9, 89d191a): facts_fill.py v1.1,
  one_regression.py v2.0, all 556 trades. The findings document not yet updated. MANIFEST rows; session log.
- RUN (Thomas: "What are the chances that the clause finding is a different finding in disguise?"; report only; protocol
  7de3900, 8cf492b): clause_disguise.py v1.0; one_regression.py v2.1. MANIFEST rows; session log.
- DOCUMENT (Thomas: "Yes, rebuild with it. Just keep the new clause discussion brief"): findings_doc.js v3.4 on all 556
  trades, the clause reading in one bullet; his 11:30 edit carried (716960f). PROJECT_STATE; WORK_QUEUE 1a; MANIFEST; log.
- RUN (Thomas: "yes add the goalie indicator and rerun"; protocol b309c1e): facts_fill.py v1.2, one_regression.py v2.2,
  clause_disguise.py v1.1. The defenceman is a finding again under the main player rule. Document not yet changed.
- DOCUMENT (Thomas: "Yes, rebuild it"): findings_doc.js v3.5 on one_regression v2.2 (the goalie indicator); his 12:17
  edits carried (482f24b); Step 5's design bullet reworded. PROJECT_STATE; MANIFEST; session log.
- RUN (Thomas: "I guess run the tests"; report only; protocol a7e1a09): findings_checks.py v1.0, an outside review's two
  checks on the one regression. Cap hit held, main player rule: age 28 to 31 stays a finding; the defenceman and the clause
  keep a realized loss but lose the trade-day overpay; the cap hit is itself a finding. Benjamini-Hochberg: age and the clause
  0.037 over the 12 characteristics, 0.072 over all 23 terms. The 2026-11-18 decision (Holm out; replication after 2022 the
  guard) stands unless Thomas changes it. Document unchanged. WORK_QUEUE 1a; MANIFEST row; session log.
- RUN (Thomas: "I guess run the regression"; report only; protocol 9c83408): one_regression_replication.py v1.0, the one
  regression on the 357 two-team trades after 2022 (the guard chosen 2026-11-18). Age 28 to 31 replicates in full; the
  clause on trade day only (realized values after 2022 mostly re-valuation); the defenceman does not replicate. Document
  unchanged. WORK_QUEUE 1a; MANIFEST row; session log.
- DECIDED (Thomas, 2026-11-19, after speaking with Karl: "He agreed with the model and findings methods as is currently
  written in the documents. So we are looking at trade day and realized value and we are investigating on both the main
  player and any player rules. He said not to worry about adjustments"; "the model findings are done as is per the
  documents methods"): the findings document v3.5 stands; no adjusted p-values; the cap-hit and after-2022 runs stay
  report only (Thomas did not ask Karl about the replication and expects the same answer). CHECKED the same day: every
  figure in the document against its output. PROJECT_STATE line; WORK_QUEUE 1a; session log.
- DOCUMENT (Thomas: "Yes, fix them"): findings_doc.js v3.6, the three wording points from the figure check (two-team trades
  named in Step 5; age 6% to 27%; the benchmark per 82 games). No figure or finding changed. MANIFEST row; session log.
- DOCUMENT (Thomas's notes on v3.6, his copy f9b0fa2): findings_doc.js v3.7, his edits carried (no bold lead-ins; labels,
  captions and bullets cut; the types of trade table to two columns; "No Change over time"; "Limitations"); Step 5 lists
  all 23 variables ("Best to just list all variables"). Two worked examples given in chat. MANIFEST row; session log.
- DECIDED (Thomas, 2026-11-19): "Keep the 10-14 rule" for the arbitration price (RFA re-signing pay measured at about
  zero, not built); the clause gap filled from CapWages ("has to be fixed"); the seller group "sold a player for just picks
  and prospects"; the regression presented two rows a trade ("I'd like it if it were presented that way"). BUILT (protocol
  05cc924): clause_fill.py v1.0, backtest.py v1.8, backtest_cuts.py v1.6 (re-pinned), one_regression.py v2.3, readers
  re-pointed; every guard PASS; the findings unchanged. DOCUMENT findings_doc.js v3.8. STANDING_FLAGS (the clause flag
  fixed); PROJECT_STATE; WORK_QUEUE 1a; MANIFEST rows; session log.
- RUN (Thomas: "Yes, re-run them"): the stale readers of the back-test's flags on backtest.py v1.8: backtest_cuts.py (six
  runs), joint_regression.py (two), clause_checks.py v1.3 (guard reads joint_regression.csv), stata_refresh.py; every check
  PASS. WORK_QUEUE 1a; MANIFEST row; session log.
- BUILT (Thomas: "I need a csv for all the data and a stata codebook styled like the last codebook"; scope chosen: the
  findings document): stata_export_findings.py v1.0 (findings_data.csv, findings_walkthrough.do; six checks PASS) and
  40_DOCS/Stata_Findings_Codebook.md. MANIFEST rows; session log; CLAUDE.md run line.
- DOCUMENT (Thomas: "Yes, make those changes at the rebuild"): findings_doc.js v3.9, his 21:01 edits (29a7abb) and the
  outside review's accepted prose changes. No figure changed. MANIFEST row; session log.
- DOCUMENT (Thomas: "Yes, cut it"): findings_doc.js v3.10, the repeated 40-cents bullet cut. Session log; MANIFEST row.
- DOCUMENT (Thomas: "teams overpaid for D despite them meeting their projections, which is a result of being compared to
  forwards"): findings_doc.js v3.11, his saved edits (4a92b7e) carried and the picks clause cut (defence_gap_split.py).
  A first build wrote over his saved copy; restored from a copy; CLAUDE.md rule added. MANIFEST row; session log.
- RUN (Thomas: "variable names that make sense"): stata_export_findings.py v1.1, plain names in the findings CSV, do-file
  and codebook; six checks PASS. MANIFEST rows; session log.
- DOCUMENT (2026-11-20; Thomas: "put full regression result tables in at the end"; scope: the two regressions the findings
  rest on): findings_doc.js v3.12, Tables A1-A3 (190 cells checked against the outputs); his two Section 4 edits
  (8f15144) carried. MANIFEST row; session log 2026-11-20.
- DOCUMENT (Thomas: "Yes, match it"): findings_doc.js v3.13, "over the rest of team control" in Section 4's regression
  sentence. MANIFEST row; session log.
- CHECK (2026-11-21; Thomas: "Yes, check the p-values first"): 25_TESTS/one_row_pcheck.py, every two-row fit refitted on
  one row a trade with robust standard errors; no finding changes; the goalie's realized-WAR p 0.049 -> 0.052. Whether to
  switch is open. Session log 2026-11-21.
- REGRESSION (2026-11-21; Thomas: "Yes, switch"): Section 3's regression back to one row a trade with robust (HC1)
  standard errors (one_regression.py v2.4; protocol amendment of the date); callers, the Stata export (v1.2) and the
  codebook moved with it; findings_doc.js v3.14 built with Thomas's saved edits (d6eccf3) carried. No finding changes.
  MANIFEST rows; PROJECT_STATE and WORK_QUEUE notes; session log 2026-11-21.

### Change log, 2026-11-23 (the findings meeting; the plan to the deadline)

- MEETING (2026-11-23, the supervisor; Granola's summary and Thomas's pasted transcript): the findings document presented;
  no change asked of the model or the findings. Karl's asks queued in his words (WORK_QUEUE 0a-0e): the complete write-up
  in half-hour chunks, a new flow diagram, a figures and regressions document beside each chunk, all the data with a
  codebook for replication, and the share of players traded more than once. Thomas's cap-share idea and Karl's top-10
  remark queued as 0f and 0g; the four wordings flagged 2026-11-21 and the findings file's uncommitted rename as 0h; the
  parked items read back as 7. No decision taken. WORK_QUEUE; session log 2026-11-23.
- CHECK (2026-11-23; Thomas: "Yes, count it"; Karl's question at the meeting): 25_TESTS/repeat_traded_players.py v1.0.
  Of Section 3's 556 trades, 153 of 698 players (21.9%) are in two or more; 342 of 885 player assets (38.6%) were traded
  again later (to 2026-03-13). Report only; no finding changed or tested. WORK_QUEUE 0e; MANIFEST row; session log.

### Change log, 2026-11-24 (realized value stopped when the club trades the asset on)

- SENSITIVITY (Thomas: "Yes, test it"; "His value at the flip"; "Players and picks"; declared first, protocol 5b41477):
  backtest.py v1.9's XNPV_STOP_AT_FLIP (unset, no change) holds an asset its acquirer traded on later only to that trade and
  credits the model's trade-day value of it there; 25_TESTS/flip_stop_check.py v1.0 refits Section 3's regression. 470
  assets in 316 of the 556 trades held to a second trade. Every finding holds with the exit value and with nothing after
  the flip; none changes status; nothing in the findings document changed. MANIFEST rows; CLAUDE.md run line; WORK_QUEUE
  0e; session log 2026-11-24.
- DECISIONS (2026-11-24, Thomas, on the open list): the write-up in four chunks (player model, pick model, prospect
  model, findings); a codebook for each document, sparse, PuckPedia data may be sent; dollar figures as a share of the
  cap; the top-10 test first; the stop-at-flip check out of the write-up; the four flagged wordings agreed; the findings
  file named Findings.docx (findings_doc.js writes it; rename committed); the cap-dump note in the discussion section;
  the prospect tests rebuilt; Suzuki closed; the defence premium closed; offer sheets out; goalie birthdates to be
  addressed; the retention rule's date September 16, 2026 (protocol amendment; no figure moves); PROJECT_STATE refresh.
  WORK_QUEUE 0a-0i, 1b, 2-7; session log 2026-11-24.
- CHECK (2026-11-24; Karl's remark, Thomas: "Swap in top-10"; declared first, 53fe7d0): 25_TESTS/top10_swap.py v1.0.
  The former top-10 pick in place of the top-15: a finding under both rules (realized WAR p = 0.013 and 0.017), Game Value
  not met; no other term changes status. Exploratory; nothing in the findings document changed. MANIFEST row; WORK_QUEUE
  0g; session log.
- CHECK (2026-11-24; Thomas: "Yes, replicate it"; declared first, 37d4db9): 25_TESTS/top10_replication.py v1.0. The former
  top-10 pick on the 357 trades after 2022: same sign, about half the size; realized WAR p = 0.033 and 0.043, trade-day
  grade p = 0.100 and 0.119: "realized value only" by the declared reading. Nothing in the findings document changed.
  MANIFEST row; WORK_QUEUE 0g; session log.
- DECISION (2026-11-24, Thomas: "As exploratory"): the former top-10 pick in the findings as an exploratory result, not
  a finding; written at the next findings build. WORK_QUEUE 0g; session log.
- REBUILD (2026-11-24; Thomas: "Build"): prospect_age_form_look v1.2, prospect_pooled_terms_look v1.1, defence_terms_look
  v1.1, prospect_age_discount_look v1.2 on today's model (their traded-values guards re-tied to the live fits); the
  documents' numbers.json rebuilt; prospect_values' defenceman guard and stata_export's 24 document checks PASS again. No
  model value moved. Erik Gustafsson checked: one 2013-14 season misattributed in the forecast's data, read by no trade
  (fix or record: Thomas). MANIFEST rows; WORK_QUEUE 4, 7; session log.

### Change log, 2026-11-24b (PROJECT_STATE v3.7 refresh)

- REFRESH (Thomas: "update project state"; due 2026-11-22): PROJECT_STATE v3.7, Generated 2026-11-24, due 2026-12-01. The
  current state, the model as built, the figures in force and the inventory rewritten from the code and the runs of
  2026-11-17 to 2026-11-24; the 2026-11-15 sections moved to History unchanged; session logs 2026-11-17 to 2026-11-24 read
  against `git log` (each of the seven days with commits has a session log; commits not matched one by one). STANDING_FLAGS: the Gustafsson check, the goalie
  exit risk's look-ahead a stated limitation. CLAUDE.md: the state paragraph and the rebuilt prospect tests. One open
  question for Thomas: the Gustafsson row (fix or record).

### Change log, 2026-11-24c (the Gustafsson row)

- FIX (Thomas: "Fix it"; protocol amendment first, 0e6ff50): `war_rows.py` v1.0 moves the b.1988 Erik Gustafsson's 2013-14
  PHI row to his label in age_join, player_season_table 1.6, skater_value_engine v2.1, exit_hazard v1.4. The price line
  refits within its lock's tolerance (2.4e-06): LOCK KEPT (Thomas: "Keep the lock"), as with the September age fix. Every
  chain re-run (contract, trade on both ledgers, back-test with Game Value and stop-at-flip, every reader, the prospect
  tests, the documents' numbers, Stata). Star value 18.288394 -> 18.288385; no asset outcome moves more than $0.01M; the
  headline and every finding unchanged. stata_export_players v1.2: its skater price-line checks at the lock's tolerance.
  MANIFEST rows; PROJECT_STATE, STANDING_FLAGS, WORK_QUEUE 7; CLAUDE.md rule; session log.
- CLEANUP (2026-11-24, Thomas: "go ahead with cleanup as recommended"): the spelling cases read by Thomas (Peterka asked);
  two remote branches deleted; three superseded drafts and the week's scratch outputs archived; STANDING_FLAGS' open
  questions sorted (nothing open; three limitations to WORK_QUEUE 8). No decision changed. Session log.

### Change log, 2026-11-25 (the documents)

- DOCUMENT (Thomas: "update the big Players Picks Prospects doc with updated information"; "Both documents" in cap
  shares): "Valuing Players, Draft Picks, and Prospects" v5.0 (model_doc.js v5.0, model_doc_figures.py v4.3): every value
  a share of the cap; the ledger's sources corrected; the term premium's out-performance on today's forecast; Section 9's
  limits re-measured (star_miss_current.py v1.0, term_quality_test.py). CORRECTION: the goaltender exit-risk limitation of
  2026-11-24 withdrawn (the table prices nothing). MANIFEST rows; WORK_QUEUE 8; PROJECT_STATE; STANDING_FLAGS; CLAUDE.md
  rule; session log 2026-11-25.
- DOCUMENT (Thomas: "turn the Findings doc into a fully worded one of the same format"): Findings.docx v4.0
  (findings_doc.js v4.0, findings_numbers.py v1.0 new): prose in the big document's format; trade-day xNPV, realized NPV,
  difference variables; shares of the cap; the former top-10 pick as exploratory; the cap-dump note in the discussion. Four
  stale readers re-run first (defence_checks, defence_gap_split, trend_both, played_out_trades). MANIFEST rows; WORK_QUEUE
  0a, 0f, 0g, 0h; session log 2026-11-25.

### Change log, 2026-11-25b (the writing skill, and a check on every build)

- PROCESS (Thomas: "Yes, merge and add it"): the writing-style skill version 2.0, his revamp with version 1's
  personification ban, project vocabulary, worked rewrites, mechanical-check step and "write what you say" merged in;
  copy in 40_DOCS/writing-style/SKILL.md. 25_TESTS/doc_check.py v1.0 (new) lists the banned patterns; model_doc.js and
  findings_doc.js run it on each build (no change to either document's text). CLAUDE.md working style: chat in plain
  English, documents in the skill's register with the standard econometric terms. MANIFEST rows; session log 2026-11-25.
- PROCESS (Thomas: "yes I approve the download"): the clarity linter ste-lint.py (MIT, current head) and its licence
  restored in 40_DOCS/writing-style/scripts/ after the plugin sync dropped the skill's scripts; writing-style.zip
  (gitignored) built for the upload. MANIFEST rows; session log 2026-11-25.

### Change log, 2026-11-25c (the October tests on today's model)

- TEST (Thomas: "Yes, re-run them"; "All five now"): the eleven tests behind v5.0's dated passages re-run on
  skater_forecast v2.4 (October outputs archived in 90_ARCHIVE/2026-11-25/october_tests/). Six ran unchanged; the five
  forecast tests built on the October model are replaced by 25_TESTS/model_choices_current.py v1.0 (today's model the
  baseline, forecast_term_audit's scoring); price_line_spec_tests.py v1.2 runs on today's lock at its tolerance. Every
  choice the document defends holds. New for Thomas: WORK_QUEUE 0j (the comparables' level without the league average).
  No model change. MANIFEST rows; inspection ledger; session log 2026-11-25.
- DECISION (Thomas: "Keep the model"): WORK_QUEUE 0j closed. The comparable players' level keeps the league average at
  weight ten; the alternative found by model_choices_current.py (season WAR 0.8048 against 0.8054, found by a search over
  231 blends on the same rows) is not tested further. No model change.

### Change log, 2026-11-25d (the player document)

- DOCUMENT (Thomas: "Agreed, build it"): "Valuing Players" v1.0 (40_DOCS/Valuing Players.docx; 25_TESTS/player_doc.js v1.0
  and player_doc_figures.py v1.0, new), the first write-up chunk, from v5.0's player sections with his 55 edits and his
  comments, every tested figure from today's runs. Banned-pattern check clear. Two control-season figures from an earlier
  price line dropped; the exit-after-qualifying share updated to today's 15.9%. MANIFEST rows; WORK_QUEUE 0a; session log
  2026-11-25.

### Change log, 2026-11-25e (the player document, his copy)

- DOCUMENT: Thomas's saved copy of "Valuing Players" committed as his (three edits, two comments); the edits carried into
  25_TESTS/player_doc.js, not rebuilt. A restructure to shorten it proposed, awaiting his answer. Session log 2026-11-25.

### Change log, 2026-11-25f (the player document, shorter)

- DOCUMENT (Thomas: "Yes, build it"): "Valuing Players" v1.1 (25_TESTS/player_doc.js v1.1), the structure proposed in
  2026-11-25e: the xNPV formula once, the glossary cut, the forecast's and the price line's test tables merged, control
  seasons in one pass, repeats said once, the terms rule in Appendix A; his two comments on the p-value answered. One
  unsupported claim dropped (comparable players alone, "most for players under 22"). MANIFEST rows; WORK_QUEUE 0a; session
  log 2026-11-25.

### Change log, 2026-11-26a (the player document, his copy and an outside review)

- DOCUMENT: Thomas's saved copy of "Valuing Players" v1.1 committed as his (25 edits, 8 comments); an outside review's notes
  checked against the code; a list of changes put to him, nothing built. Session log 2026-11-26.

### Change log, 2026-11-26b (the player document, v1.2)

- DOCUMENT (Thomas: "Yes, implement it"): "Valuing Players" v1.2 (25_TESTS/player_doc.js v1.2): his 25 edits with the
  corrections agreed in 2026-11-26a, his 8 comments, the outside review's fixes; the forecast's tests one table per step.
  model_doc_figures.py v4.4 (Figure 2's axis label). MANIFEST rows; WORK_QUEUE 0a; session log 2026-11-26.

### Change log, 2026-11-26c (the pick document)

- DOCUMENT (Thomas: "Agreed, re-run those two and build it"): "Valuing Draft Picks" v1.0 (40_DOCS/Valuing Draft Picks.docx;
  25_TESTS/pick_doc.js v1.0 and pick_doc_figures.py v1.0, new), the second write-up chunk, from v5.0's Section 6 and
  Appendix C with his comments 81-92. Re-measured on today's model: CBA Group 6 (pick_group6_check.py v1.1, -0.52%) and
  entry-level seasons at the term left (pick_elc_term_check.py v1.0, new: star value +29.9%). model_doc_figures.py v4.5
  (the pick figure's labels). No model change. MANIFEST rows; WORK_QUEUE 0a; session log 2026-11-26.

### Change log, 2026-11-27a (the pick and player documents, his copies)

- DOCUMENT (Thomas: "pick doc is mostly fine. Take a look"): his copies committed (552a8b7); "Valuing Draft Picks" v1.1
  (pick_doc.js v1.1: his edits; the term "arbitration WAR" dropped, its meaning kept) and "Valuing Players" v1.3
  (player_doc.js v1.3: Section 6 retitled). MANIFEST rows; session log 2026-11-27.

### Change log, 2026-11-27b (the prospect document)

- DOCUMENT (Thomas: "Agreed, build it"): "Valuing Prospects" v1.0 (40_DOCS/Valuing Prospects.docx; 25_TESTS/prospect_doc.js
  v1.0, new), the third write-up chunk, from v5.0's Sections 7 and 8 and Appendix B with his comments 93-100; the trade on
  one scale closes it. nhl_arrival_timing.py re-run (unchanged). No model change. MANIFEST rows; WORK_QUEUE 0a; session
  log 2026-11-27.

### Change log, 2026-11-27c (pick document tweaks; the Stata package)

- DOCUMENT (Thomas: "Agreed, do all of it"): "Valuing Draft Picks" v1.2 (an outside review's edits; the deceased's dates
  checked and cited from Elite Prospects and Hockey-Reference), "Valuing Players" v1.4 (his two edits; the p-value note),
  model_doc_figures.py v4.6 (a legend). STATA: 40_DOCS/Stata_Codebook.md (new, the four documents' regressions in their
  order) and 25_TESTS/stata_pack.py (new; 149 commands checked) write 30_OUTPUT/xNPV_Stata.zip for the supervisor. No model
  change. MANIFEST rows; session log 2026-11-27.

### Change log, 2026-11-27d (the prospect document, his notes)

- DOCUMENT (Thomas: "made a few notes and changes to the prospects"): his copy committed (64933c8); "Valuing Prospects"
  v1.1 (prospect_doc.js v1.1): his 12 edits, his 5 notes (the age equation moved up, the traded-prospects section cut).
  MANIFEST rows; session log 2026-11-27.

### Change log, 2026-11-27e (the prospect document, an outside review)

- DOCUMENT: "Valuing Prospects" v1.2 (prospect_doc.js v1.2): an outside review's wording and arithmetic notes, applied.
  Thomas's note: the trade on one scale becomes its own final section in the final draft. Session log 2026-11-27.

### Change log, 2026-11-27f (the findings document; the Stata Section 2 standard error)

- DOCUMENT (Thomas: "build the doc"): "Findings" v5.0 (findings_doc.js v5.0), the fourth write-up chunk: realized NPV's
  formula in full, Tables 4 and 6 cut, the non-mispriced types merged into Section 3, Table 7's and A3's standard-error
  notes corrected (the two-stage row is resampled), the banned patterns cleared. STATA: the findings Section 2 regressions
  clustered by trade in Stata_Codebook.md (stata_pack.py v1.1); the zip rebuilt. No model change. MANIFEST rows; WORK_QUEUE
  0a and 0d; session log 2026-11-27.

### Change log, 2026-11-27g (the findings document, his notes)

- DOCUMENT (Thomas: "notes are up for the findings"): his copy committed (33ab4b9); "Findings" v5.1 (findings_doc.js v5.1):
  his edits and eight notes (the variables as a table, "contract clause", "out of the regression sample", the pick result
  as a limitation, the counterfactual). No model change. MANIFEST rows; session log 2026-11-27.

### Change log, 2026-11-27h (the findings document, an outside review)

- DOCUMENT: "Findings" v5.2 (findings_doc.js v5.2): the cap-dump average reconciled with Table A1 (checked in the code),
  the two-stage first stage's cap cost named, Table A3's header and p-values, wording and colons. No model change. Session
  log 2026-11-27.

### Change log, 2026-11-27i (the flow diagram)

- DOCUMENT: `40_DOCS/Method_Flow.pdf` and `.png`, the method on one page (flow_diagram.py v1.0), replacing the September
  overview's chart. WORK_QUEUE 0b done. No model change. Session log 2026-11-27.

### Change log, 2026-11-27j (the figures and regression results document)

- DOCUMENT: `40_DOCS/Figures and Regression Results.docx` (companion_doc.js v1.0; companion_figures.py v1.0), the companion
  to the four chunks. The chunk builders gain a hook (player_doc v1.5, pick_doc v1.3, prospect_doc v1.3, findings_doc v5.3)
  that leaves each chunk byte-identical. WORK_QUEUE 0c done. No model change. Session log 2026-11-27.

### Change log, 2026-11-27k (the goaltender age slope in "Valuing Players")

- DOCUMENT: "Valuing Players" v1.6 (player_doc.js v1.6): the goaltender age slope quoted is the model's 2025-26 straight
  line (0.09 WAR a year), not a test regression's linear term (0.10). No model change. Session log 2026-11-27.

### Change log, 2026-11-27l (Findings Tables 4 and 5 in Stata; the bundle for Karl)

- EXPORT: stata_export_findings.py v1.3 (three new columns in findings_data.csv, two new checks); Stata_Codebook.md gains
  Tables 4 and 5; karl_bundle.py v1.0 writes `30_OUTPUT/xNPV_for_Karl.zip`. WORK_QUEUE 0d done. No model change. Session
  log 2026-11-27.

### Change log, 2026-11-29 (the combined thesis draft and the outline of the parts still to write)

- DOCUMENT: `40_DOCS/Thesis Draft.docx` (thesis_doc.js v1.0): the four chunks as Chapters 2 to 6, each from its builder's
  own content, renumbered by chapter (every rewrite logged); "The Trade on One Scale" moved from Valuing Prospects to its
  own Chapter 5 and the findings' discussion to Chapter 7, as Thomas set out; the appendices as A to D, the companion's six
  regressions in full as Appendix E; cover page, abstract, introduction, rest of the discussion and conclusion as
  placeholders. The chunk builders and the companion gain a hook (player_doc v1.7, pick_doc v1.4, prospect_doc v1.4,
  findings_doc v5.4, companion_doc v1.1) that leaves each document byte-identical. `40_DOCS/Thesis_Outline.md`: the
  proposed plan for the parts still to write. WORK_QUEUE 0k. No model change. Session log 2026-11-29.

### Change log, 2026-12-04 (clubs' different values of a win, parked)

- NOTE: Thomas raised that the model gives every club the same value of a win (contenders, rebuilders, owners after
  playoff revenue); parked until Karl's feedback is in. No model, state-file or outline change. Session log 2026-12-04.

### Change log, 2026-12-14 (the Stata pack for Karl's notes on "Valuing Players")

- EXPORT: `25_TESTS/stata_karl_comments.py` v1.0 with its template writes `40_DOCS/Stata_Karl_Comments.md` and
  `30_OUTPUT/stata_karl_comments/` (codebook, do-file, nine CSVs, three of them new): every regression or calculation in
  "Valuing Players" Karl asked to see, each figure checked against the document's numbers. New in sample: AIC and BIC for
  Table 12's forms (neither picks the adopted line) and each season's cap hit on that season's forecast. No model change.
  Session log 2026-12-14.

### Change log, 2026-12-14b (writing-style v2.1: the non-negotiable rules from Karl's papers)

- STYLE: writing-style v2.1 (`40_DOCS/writing-style/SKILL.md`) adds seven non-negotiable rules (N1 to N7) taken from seven
  of Karl's papers and his comments on "Valuing Players" v1.5 (Thomas: "make them NON-NEGOTIATABLE"); they rank second,
  after facts and code. The ban on signposting is replaced by a ban on deferred explanations. doc_check.py v1.1 (a hint
  only). CLAUDE.md points at v2.1 and gains a rule from Thomas's correction. WORK_QUEUE 0l (the section-by-section review
  after the 2026-12-15 meeting). No model change. Session log 2026-12-14.

### Change log, 2026-12-15 (the pick document reviewed against the non-negotiable rules)

- DOCS: `40_DOCS/Valuing_Draft_Picks_Rewrite_Review.md`, the review of "Valuing Draft Picks" as sent to Karl against N1 to
  N7 and the 2026-12-15 strategy note, with five decisions for Thomas. WORK_QUEUE 0m (the three documents Karl did not
  comment on). Three of Karl's comments found missing from writing-style v2.1 (out-of-sample comparison, citation form,
  limitations where they arise); not added. No model change. Session log 2026-12-15.

### Change log, 2026-12-15b (writing-style v2.2)

- STYLE: writing-style v2.2 adds three rules from Karl's comments on "Valuing Players" that v2.1 missed (Thomas: "Yes, add
  them"): specifications compared with the standard tests, out-of-sample RMSE only beside them with a reason (N3);
  limitations stated where the choice is made (N2, Pass 1 step 5); citations as Author (year) (1.3). CLAUDE.md points at
  v2.2. No model change. Session log 2026-12-15.

### Change log, 2026-12-15c (the pick document's decisions)

- DOCS: "Valuing Draft Picks" to be rewritten on Thomas's decisions (the review's "Decided" block): Table 3 compares the
  shapes on R-squared (one centred formula) and adjusted R-squared, with F-tests on the added terms, out-of-sample RMSE
  dropped; Table 2 removed (end of club control, one-season term and the deceased kept as sentences, the rest cut); the
  round average kept; a glossary appendix in each document. CLAUDE.md gains a rule from Thomas's correction. No model
  change. Session log 2026-12-15.

### Change log, 2026-12-15d (Valuing Draft Picks rewritten)

- DOCS: "Valuing Draft Picks" rebuilt through v1.27 in the session's section-by-section edit: pricing first, then the star
  probability and the regressions, then one star value per draft, then traded picks; one term for each kind of value (market
  price, cost, net value, NPV, value); Table 2 as six regressions on R-squared and adjusted R-squared (no AIC or BIC, Thomas);
  the estimated star-value regression shown; the regulars figure (pick_regulars_figure.py); Gemini's edited draft carried in
  with three fixes; no conclusion; the round average kept for its simplicity. pick_doc_figures.py v1.3 (the intercept's effect
  on the declared window; R-squared's sum of squares; goaltender and conditional counts); model_doc_figures.py v4.9 (axes and
  legends). pick_doc.js refuses to write over a file it did not last write. CLAUDE.md gains five rules. No model change.
  Session log 2026-12-15.

### Change log, 2026-12-16 (the writing standard's N1)

- DOCS: writing-style skill v2.3. N1 is now the structure Thomas built in his rewrite of "Valuing Draft Picks" v1.27 and
  identified as the one Karl asked for: a chain of questions, with the hand-off at each section's opening. CLAUDE.md
  updated. Record: 40_DOCS/Valuing_Draft_Picks_Feedback.md. Session log 2026-12-16.

### Change log, 2026-12-16b (Valuing Draft Picks finished)

- DOCS: "Valuing Draft Picks" v1.37 signed off section by section: "draft pick" for the asset and "Xth overall" throughout;
  Section 2 reordered (the data, the two kinds of specification, the comparison, the adopted formula); Figure 2 split into the
  data and the fitted specifications (pick_npv_figures.py); Figure 3 redrawn as Bacon's two probabilities (pick_regulars_figure.py
  v1.1); Table 3 without the column that repeated specification (6); the per-draft star values and their Wald test cut, the
  trend kept in Section 2. writing-style skill: Thomas's cleaned-up copy adopted; "we" and "our" banned (doc_check v1.2).
  No model change. Session log 2026-12-16.

### Change log, 2026-12-16c (writing-style v2.4, from Sydney Ambury's copy-edit)

- DOCS: writing-style skill v2.4 (Thomas: "add them"), the patterns of Sydney Ambury's tracked edits and comments on
  "Valuing Draft Picks" and the ones from an outside review of them that held: one fact per sentence, rarely over 30 words
  (doc_check v1.3 adds the LOOK rule long_sentence: 32, 49, 106 and 38 hits in Picks, Prospects, Players and Findings);
  context before a choice; a reason sentence in the paragraph whose choice it explains; both ends of every window; a
  cross-reference made once; outside facts cited where stated (CBA rules with their section); terms defined at first use,
  roadmap included, the glossary no excuse; each figure labelled data or model; each transformation explained by its effect;
  sections do not act in the roadmap; precise verbs, not longer ones; tense (present for method, past for history and
  sample building); scoped quantifiers; lists numbered as their tables; a reworded sentence's facts rechecked. Not taken
  from that review: a rule of "more than two commas" as a hard rule (kept as a hint), the CBA year 2020 (the code cites the
  2013 CBA; the year is to be confirmed before citing), and its plain-English discounting clause (it misstates what the
  division does). CLAUDE.md updated. No model change. Session log 2026-12-16.

### Change log, 2026-12-17 (Prospects v1.26, Picks v1.44)

- DOCS: "Valuing Prospects" v1.26: NHLe, Elite Prospects and their figure move to the production subsection (Thomas's comment);
  "Valuing Draft Picks" v1.44: his edits carried in. CLAUDE.md gains a rule on introducing a measure where its variable enters.
  No model change. Session log 2026-12-16 (its 2026-12-17 entries).

### Change log, 2026-12-17 (Prospects v1.27, the raw production pattern)

- DOCS: "Valuing Prospects" v1.27: Thomas's edits carried in; Figure 3 shows the raw pattern behind production (D+2 skaters by
  production quartile and round group: share reaching the NHL, mean remaining NPV), from the new
  25_TESTS/prospect_production_pattern.py (run on the laptop, guarded on the adopted regression). No model change. Session log
  2026-12-16 (its 2026-12-17 entries).

### Change log, 2026-12-17 (Prospects v1.28, regressions renumbered)

- DOCS: "Valuing Prospects" v1.28: Thomas's edits carried in; Tables 2-4's regressions renumbered (1)-(10) without gaps; regression
  (4) adopted on the highest D+2 R-squared with every term significant. No model change. Session log 2026-12-16.

### Change log, 2026-12-17 (Prospects v1.29, his edits and notes)

- DOCS: "Valuing Prospects" v1.29 builder: Thomas's edits on v1.28 carried in; Tables 2-4's note says what the bracketed and the text's
  p-values test; Figure 4 (the adopted model's curve) cut at his note. No model change. Session log 2026-12-16.
- DOCS: "Valuing Prospects" v1.30 built into 40_DOCS: four wording fixes Thomas approved. No model change.
- DOCS: "Valuing Prospects" v1.31: Tables 2-4 carry each regression's test across all seasons; the three remaining tests in
  table notes, so every p-value in the text is in a table. No model change.
- DOCS: "Valuing Prospects" v1.32: Thomas's edits on v1.31 carried in; the final writing sweep applied as triaged. No model change.

### Change log, 2026-12-17 (Findings v6.0 builder; Game Value out of the findings)

- DECISION (Thomas, with Karl): Game Value is removed from the findings document; the thesis does not present an expected-goals
  model. It decided no finding (the finding rule is trade-day xNPV and realized NPV on WAR). Valuing Players and the flow chart
  still describe it: Thomas to decide.
- DOCS: findings_doc.js v6.0 restructured to the flow chart (built 2026-12-17 on the laptop's numbers.json); findings_numbers.py
  v1.1 adds the WAR-only smallest group p-value. No model change.

### Change log, 2026-12-18 (Findings introduction: his notes, suggested edits 4)

- DOCS: Thomas's Findings copy with his introduction edits and five comments committed as his. "Findings - suggested edits 4.docx":
  tracked suggestions on the introduction (and the cap* sentence the cut paragraph's dollar figure moves to), roadmap written for
  Section 4 merged into Section 5. findings_doc.js not changed yet. No model change. Session log 2026-12-18.
- DOCS: Thomas accepted every edit of suggested edits 4; findings_doc.js v6.5 carries them (scratch build identical to his copy).
  Thomas: "Merge as proposed": Section 4 into Section 5 drafted as "Findings - suggested edits 5.docx" (tracked), with an optional
  heading change for the contract section. No model change.
- DECISION (Thomas): "the price line" is retired in Findings; "the market price" in its place. Workflow: tracked edits and
  replies go in Findings.docx itself, not in suggested copies. DOCS: Findings.docx carries this round's tracked edits on his notes.
  No model change.
- DECISION (Thomas): "the price line" retired in every document and in CLAUDE.md and the writing-style skill; "the market price
  regression" and "the market price" in its place (code names unchanged). Valuing Players and Valuing Draft Picks carry it as
  tracked changes; builders follow his acceptance. No model change.
- DECISION (Thomas): the window keeps its July 1, 2017 start, with its true reasons stated (contract records, retained salary,
  the pick curve's sample). CODE: traded_pick_values v1.3, traded_player_values v1.7, page_2017_values v1.10 value three of the
  four excluded trades; not yet run live. No model change to any valuation rule.
- CODE: the four left-out trades valued (traded_pick_values v1.3, traded_player_values v1.7, contracts_2017 v1.3 with every
  CapWages reader through contracts_for, page_2017_values v1.10, backtest v1.10, rights_values v1.7, clause_fill v1.1);
  findings_refresh.py (26 steps); backtest_cuts v1.7's reference check compares the extended run's declared window with the
  declared run instead of pinned figures. The window has 567 trades; the Findings figures move with the laptop run.
- DECISION (Thomas, 2026-12-18): the former top-10 pick replaces the former top-15 pick in the main regression under both rules and
  is reported as a regular finding, with no exploratory label and no sentence about the earlier cutoff. Backtest_Protocol amended.
- RESULT (laptop run, findings_numbers v1.4): with the former top-10 pick in the regression, the defenceman is a finding under
  the any player rule too (trade day p = 0.048, was 0.066; realized p = 0.003), and the games share is significant in realized
  NPV alone under the main player rule (p = 0.047, was 0.055). The other findings hold. DOCS: findings_doc.js v6.9 reports both
  (Section 4's finding list and any-rule paragraph; one games-share sentence under "Other characteristics"), and carries the
  hyphen in Section 1's three equations from Thomas's saved copy. Built; validation passed; doc_check BAN 0.
- DECISION (Thomas, 2026-12-18, "Add the row"): Table 4 carries the any-player-rule defenceman. CODE: one_regression_replication
  v1.3 (any_defence among the findings), findings_numbers v1.5 (its replication row). DOCS: findings_doc.js v6.10 (the row;
  "does not hold under either rule"; every after-2022 claim guarded). Tested on a stand-in row; waits on the laptop's rerun
  from step 16.
- DOCS: Findings v6.10 built on findings_numbers v1.5 (the any-rule defenceman after 2022 holds on neither measure).
- DECISION (Thomas, 2026-12-18): the any player rule leaves the findings document entirely, Table A2 included ("idgaf
  honestly"); the played-out trades become one paragraph (no Table 1 column); "No change over time" stays a subsection;
  Section 5 tightened as Gemini proposed ("gemini on 3"). DOCS: Findings tracked changes and replies for his 14 notes on
  v6.10 (not yet built; the builder carries the accepted copy). The 18-groups test proposed cut (its groups predate the
  regression's variables), Thomas to accept or reject.
- DOCS: Findings v6.11 built (findings_doc.js v6.11) on Thomas's accepted copy: the any player rule and the 18-groups test
  gone, the asset classes as Table 2, Section 5 tightened. Then the rules and style review he asked for, as tracked
  suggestions in the built file; the critical item is "Received any player" meeting the finding rule (net gains on both
  measures), not mentioned since the merge. Waits on his accept/reject.
- DOCS: Gemini's review added to the Findings review file (three edits taken, two not, with reasons); waits on Thomas with
  the rules and style review.
- DECISION (Thomas, 2026-12-19): "Received any player" reported as a control meeting the finding rule ("Go with a"). DOCS:
  his 23 notes on the Findings review answered as tracked edits and replies; "expected NPV" and "realized NPV" for the paired
  values; one reporting rule for coefficients, averages and standard errors. Waits on his accept/reject, then v6.12.
- DOCS: Findings v6.12 built (findings_doc.js v6.12) on Thomas's accepted rounds of 2026-12-19.
- CODE: stata_export_findings.py v1.5 (the any player rule removed; labels as in Findings v6.12). DOCS: the Stata findings
  guide updated to match (counts 559 and 888). Waits on the laptop's findings_refresh --from 23.

### Change log, 2026-12-21 (Valuing Draft Picks: Karl's comments, the introduction)

- DOCS: Karl's 15 comments on Valuing Draft Picks read against Thomas's current save; all stand. Thomas: "Go in order".
  pick_doc.js v1.45 carries Thomas's saved edits; the roadmap rewritten for Karl's two comments as tracked changes in the
  main file. Waits on Thomas's accept/reject and sign-off of the introduction.
- DECISION (Thomas, 2026-12-21): the roadmap's steps carry no section numbers ("Yes, keep them out"). DOCS: the roadmap
  accepted with six fixes; pick_doc.js v1.46 carries it.
- DECISION (Thomas, 2026-12-21): "market price" renamed "market value" in every reader-facing document ("rename the term to
  market value"); the regression is the market value regression. Tracked in the four main files; builders after acceptance.
- DECISION (Thomas, 2026-12-21): Karl's round is worked in Thomas's main copy as tracked changes; when the whole document is
  agreed, the changes and the replies go into Karl's commented copy and back to him. The circularity is answered in a reply
  with the Game Value check, not argued in the document.
- DECISION (Thomas, 2026-12-21): Valuing Draft Picks states no look-ahead sentence for the star value ("Leave it out"), as the
  Findings since 2026-12-19; the 18.3% figure stays in the record (findings_numbers.py v1.3).
- DOCS: Valuing Draft Picks sent to Karl (2026-12-21) as tracked changes, with an email on circularity. Findings next.
- DECISION (Thomas, 2026-12-21): circularity is not addressed in the Findings unless Karl asks for it. CODE: findings_doc.js
  v6.13 and prospect_doc.js v1.33 carry the "market value" rename.
- DECISION (Thomas, 2026-12-21): a traded player's season WAR stays divided by games played, not Game Value ("Keep games
  played"). Closes the Game Value split that had been on hold since 2026-10-04 (WORK_QUEUE 4a-ii).
- DECISION (Thomas, 2026-12-21): Findings, the "Clubs selling players" and "Cap dumps" passages cut (neither meets the finding
  rule); retained salary is not listed as an assumption. CODE: findings_doc.js v6.14 carries his round.
- DOCS (2026-12-21): Thomas's new draft of the Findings is the working chapter; findings_doc.js v6.14 holds the previous one
  until he has gone through the tracked fixes.
- DECISION (Thomas, 2026-12-21): the Findings chapter signed off ("Signed off"). DOCS/CODE: `40_DOCS/Findings.docx` clean;
  findings_doc.js v6.15 matches it.

### Change log, 2026-12-23 (Findings signed off; the regression on 560 trades)

- DECISION (Thomas, 2026-12-23): the Findings chapter signed off ("Signed off"), after a friend's comments and an outside
  review. DOCS/CODE: `40_DOCS/Findings.docx` clean; findings_doc.js v6.16 matches it in all 427 paragraphs with text.
- DATA (Thomas, 2026-12-23): Adam Chapie's birthdate, July 6, 1991, entered by hand (facts_fill.py v1.3; protocol amended before
  the rerun). The one two-club trade left out of the regression (1420, NYR-WSH, 2018-02-09) enters it: 559 trades to 560. The
  same four findings hold; aged 28 to 31 moves most (-1.19% to -1.17% of the cap on trade day, -1.76% to -1.73% realized).
- CORRECTION: the chapter said 8 three-club trades were left out; the window has 7. The builder had counted the missing two-club
  trade as one; it now stops unless exactly 7 are left out.
- DECISION (Thomas, 2026-12-23): no sentence on the imprecision of the 32-or-over estimate, and "the most robust" stays ("Yes, but
  not the age one"). The realized NPV worked example is not added ("Skip that").
- STATE: PROJECT_STATE (the Findings row and script versions), WORK_QUEUE (what is left), the Stata findings guide (560 trades).
  No locked decision touched: a birthdate and wording only. PROJECT_STATE's weekly refresh is overdue (due 2026-12-01).

### Change log, 2026-12-23b (PROJECT_STATE refresh, v3.8)

- REFRESH (Thomas: "Do a project state refresh"): PROJECT_STATE v3.8, next due 2026-12-30. Session logs 2026-11-24 to 2026-12-23
  read against the commits; the current state, figures in force and inventory rewritten; the write-up's status by chapter added;
  the 2026-11-24 sections in History unchanged. WORK_QUEUE's live list re-audited (nine items; the old list kept below it).
  STANDING_FLAGS: a status block. MANIFEST rows for the files changed since 2026-11-29. CLAUDE.md's and README's state lines.
  No model change; no locked decision touched.
- RESULT: the clause check with the cap hit, career WAR and best season all held constant (`clause_disguise.csv`): trade day
  -0.73% of the cap (p = 0.106), realized -2.27% (p = 0.010). The Findings chapter stands as signed off.
- DECISION (Thomas, 2026-12-23): `Thesis Draft.docx` is left alone until the chapters are signed off.

### Change log, 2026-12-23c (Valuing Players: structure and contents agreed)

- DECISION (Thomas, 2026-12-23): the chapter's five-section structure ("yes use that structure") and its contents ("Yes, go ahead"):
  out-of-sample RMSE replaced by in-sample regressions; Game Value out; the departures rule and the market value regression kept as
  they are; Adam Boqvist added as an example; five take-aways. Record: `40_DOCS/Valuing_Players_Rewrite_Plan.md`.
- CODE (tests only): `25_TESTS/forecast_standard_regressions.py`, `25_TESTS/lockout_season_sizing.py`. No model change.
- FLAG: 2012-13 is counted as 82 games in the player forecast (STANDING_FLAGS, new section). Touches D20 if corrected; not corrected.
- STATE: PROJECT_STATE (the chapter's row), WORK_QUEUE (items 4, 4a, 0l), STANDING_FLAGS, the inspection ledger, MANIFEST.

### Change log, 2026-12-23d (Valuing Players: no restricted free agent example; the opening written in)

Thomas: "I've decided against Boqvist's inclusion"; "we can just safely ignore RFA examples". The chapter's one example is
Pacioretty and Tatar. The new opening is in `Valuing Players.docx` as tracked changes; Valuing Prospects' trade citation is now
CapFriendly (2024). No model code or figure changed.

### Change log, 2026-12-23e (the lockout correction tested on the Findings; no decision yet)

Thomas: "Yes, test it". The four findings hold with 2012-13 on 48 games; the star value falls 6%. Figures in STANDING_FLAGS, "The
lockout season". The model is unchanged: the switch `XNPV_LOCKOUT_SCHEDULE` is off unless set to 48, and then writes only to a
`_lockout` folder. D20 stands until Thomas decides between correcting it and disclosing it.

### Change log, 2026-12-23f (the lockout season corrected in the player model)

Thomas: "just use the correct model we're in the middle of writing the paper ... just use the correct numbers".
- DECIDED: D20 (short seasons rescaled) covers 2012-13 in the player forecast as it already did in the draft model. The goaltender pull
  (D19) follows its own rule, the lowest cross-validated error, to 60% (65% before). Both market value regressions re-locked
  (`XNPV1_RATE`, `GOALIE_RATE`; same contracts and fingerprints). The skaters' 65% own-record share was re-tested and stays.
- FOUND, FIXED: a goaltender's prior-season games share was divided by 82 in every shortened season (Thomas: "everywhere?").
- RESULT: the four findings hold; the star value is 17.90% of the cap (19.15%). STANDING_FLAGS, "The lockout season".
- DOCUMENTS: every changed figure and chart entered in Picks, Prospects and Findings as tracked changes. Two sentences changed in
  meaning: Findings, "six" characteristics significant on one value only (four before); Picks, the star value trend (Thomas to accept).
- CODE: `XNPV_LOCKOUT_SCHEDULE` removed (its off/on runs reproduce from ffe3c34); new `25_TESTS/chapter_figures_run.py`,
  `lockout_own_share_check.py`.

### Change log, 2026-12-27 (the star value trend's paragraph)

- DECIDED (Thomas: "Keep it"): Valuing Draft Picks, end of Section 2, keeps the new paragraph. One star value is used for every draft
  because the traded picks belong to later drafts than the sample's, so a trend would assume the rise continued.

### Change log, 2026-12-27 (Karl's comments on Valuing Prospects read)

- WORK_QUEUE item 3 replaced: the chapter is back from Karl. No decision made and no model change; an intercept in the prospect
  regressions was measured for his comment (`25_TESTS/prospect_intercept_check.py`) and is put to Thomas.

### Change log, 2026-12-27 (no intercept in the prospect regressions, kept)

- DECIDED (Thomas: "keep, report test"): the prospect regressions stay without an intercept (as decided 2026-10-16), and Valuing
  Prospects reports the test: the adopted model's five season intercepts together p = 0.652.

### Change log, 2026-12-27 (Valuing Prospects: Section 1 signed off, Section 2 on Karl's comments)

- DECIDED (Thomas: "Signed off"): the introduction and Section 1 of Valuing Prospects. The draft season is written D, not D0; the
  writing-style skill (both copies) and LESSONS follow.
- PROPOSED, as tracked changes for Thomas: the prospect regressions' coefficients written as numbered betas, one per term, each with
  its season group n (Karl's comment). Notation only; no model change and no figure changed.

### Change log, 2026-12-28 (Valuing Prospects: Section 2 signed off)

- DECIDED (Thomas: "Signed off"): Section 2 of Valuing Prospects, with the prospect regressions' coefficients written as numbered
  betas, one per term, each with its season group. Notation only; no model change.

### Change log, 2026-12-28 (Valuing Prospects: the chapter signed off)

- DECIDED (Thomas: "signing off"): the whole of Valuing Prospects, on Karl's comments. No model change.
- DECIDED (Thomas): what goes to Karl is a new document with this round's changes tracked from Thomas's copy before the round, not a
  port into Karl's commented copy; Thomas writes the comments himself.

### Change log, 2026-12-28 (Valuing Players: the opening signed off)

- DECIDED (Thomas: "Start Section 1"): the opening of Valuing Players. No model change.
- DECIDED (Thomas, by cutting it from the text): the forecast's error for skaters under 28 (0.106 WAR per 82 games too low) is not in the
  chapter. No model change.

### Change log, 2026-12-28 (Valuing Players: Section 1 signed off to the end of aging)

- DECIDED (Thomas: "Signed off"): Section 1 of Valuing Players from its opening to the end of Aging. No model change.
- PROPOSED, as tracked changes for Thomas: games share and chance of playing. No model change. Open for him: whether seasons since debut stays in
  the games-share regression (tested the same day; WORK_QUEUE 4b).

### Change log, 2026-12-29 (a defenceman priced a flat amount above a forward; one re-lock)

- DECISION (Thomas, 2026-12-29: "Switch it"): the defenceman term of the skater market value regression is a flat amount, not a price per
  win. Reason: the regression's own tests (`25_TESTS/defence_price_test.py`; AIC and BIC 56.6 lower with the same number of terms; with both
  terms in, the price per win has p = 0.33). Known when decided: the defenceman finding no longer meets the rule. Protocol amended.
- DECISION (Thomas, 2026-12-28: "Drop it"): seasons since debut leaves the games-share regression.
- RE-LOCKED with both: alpha -0.0064272556, beta 0.0192843406, defenceman +0.0060907128 a season, gamma_term 0.0086895453, sigma
  0.01539985, n 2,336 (term-free 0.0033196334 / 0.0348372732 / +0.0125063982). Replaces the committed lock of 2026-12-23. The lock with seasons
  since debut dropped and the old defenceman term (2026-12-28) was run but never committed: alpha -0.0042750925, beta 0.0174502478,
  beta_d_add 0.0040454371, gamma_term 0.0088982329.
- TOUCHES: directive 4 (its form amended, in MODEL_DIRECTIVES). The goaltender line, the caps, the discount rate, the league-minimum floor and
  the pick and prospect models' forms are unchanged. The prospect model's defenceman x production term was checked on the new prices: larger and still
  significant from D+1 on (t = 3.2, 3.0, 3.5 and 3.2 at D+1, D+2, D+3 and D+4 or later; not at the draft, t = 1.1, as before).
- CODE: `skater_forward_projection.py`, `rfa_terminal_value.py`, `pick_curve.py` v1.13, `backtest.py` v1.11, `xnpv1_price_line.py` v2.4
  (its re-run gives the lock back, gap 1.6e-10).

### Change log, 2026-12-29 (the three written chapters on the defenceman re-lock)

- Draft Picks, Prospects and Findings carry the figures of the re-locked model (`30_OUTPUT/_model_2026-12-29`). Findings has three findings:
  a defenceman's trade-day loss is no longer significant (p = 0.066). No rule of the finding test changed.
- Added to two signed-off chapters on Thomas's "Yes, same pass": R-squared and club sides in Findings Table 6, prospect-seasons in Prospects
  Tables A4 to A6. PROJECT_STATE's findings table updated.

### Change log, 2026-12-29 (no restricted free agent term in the market value regression)

- DECISION (Thomas: "Yes, explain it"): a restricted free agent dummy is significant (-0.24% of the cap, p = 0.002) and is not adopted,
  because the discount reflects the player's bargaining position and not the worth of his performance. Stated in "Valuing Players"
  Section 2 with its cost (about 0.07% of the cap). No model code or figure changes.
- 2026-12-29: Valuing Players Section 2 signed off for now (Thomas). Section 3 rewritten as tracked changes on the current model's figures, awaiting his read. No model change.
- 2026-12-29: "Valuing Players" rest of document rewritten as tracked changes (control seasons condensed, goaltenders
  rewritten with standard regressions, limitations moved to where each choice is made, goaltender table and glossary added).
  No model change. Open for Thomas: eligibility from a games count instead of PuckPedia's mark (STANDING_FLAGS), and a squared
  age term in the goaltender forecast (significant, p = 0.030; not in the model).
- 2026-12-29: arbitration eligibility from a count of professional games measured against PuckPedia's mark (STANDING_FLAGS). The three
  findings hold; 27 of 646 trade-day player values change. No model change; adopting it is open for Thomas.
- 2026-12-29: "Valuing Players" final edit in the file as tracked changes (Thomas: "Yes, all of them"). No model change. Tatar at the trade is
  -5.41% of the cap, not -5.42% (his retained share was rounded). Contract length × forecasted WAR stays out: it moves the average contract by 0.07%.
- 2026-12-29: 25 finished files moved from `40_DOCS/` to `90_ARCHIVE/2026-12-29/40_DOCS/` (Thomas: "delete or archive anything that's redundent or no
  longer needed"). No model change; no script reads any of them.

### Change log, 2026-12-29 (arbitration eligibility counted from professional games)

- DECISION (Thomas: "Yes, switch it"): a player's eligibility is counted from his NHL, AHL and ECHL seasons known at the valuation (CBA 12.1(a)),
  not read from PuckPedia's mark, which appears to follow what the club did with him when the contract ended. This revisits his 2026-10-13 choice of the mark
  ("I say use PuckPedia's flag"), made when no AHL games were in the project. The mark stands only for a player who cannot be counted.
- TOUCHES: the control-season cost of directives 4 and 6 (players only). The arbitration price, the control weights, D13 and D14(c), the market value
  regressions, the pick curve and the prospect model are unchanged; the rebuild's pick and prospect values equal the model before it.
- CODE: `arb_count.py` v1.0; `rfa_terminal_value.py` v2.10, `contract_npv.py` v3.5, `rights_values.py` v1.8, `backtest.py` v1.12.
- RESULT (`30_OUTPUT/_model_2026-12-29b`, 24 steps passed in 74 minutes, equal to the trial in every value): 97 of 3,196 contract values change; the three findings hold,
  each slightly smaller. "Received any player", a control, no longer meets the finding rule (trade-day p = 0.0501, 0.037 before).

### 2026-12-29 (later): drafted players' arbitration eligibility counted from professional games

- DECISION (Thomas: "I believe this was an omission on your part. The pics should have been adjusted."): the pick model, and the back-test's seasons of drafted players,
  count AHL and ECHL games towards salary arbitration as the player model has since earlier that day. NHL games count at 18 and 19; NHL, AHL and ECHL games from the season he is 20.
- TOUCHES: the control-season cost of directive 6, so the star value, every pick and prospect value, and realized value. Contract values are unchanged.
- CODE: `arb_count.py` v1.1 (`drafted_seasons`), `pick_curve.py` v1.14, `backtest.py` v1.13. `25_TESTS/prospect_age_discount_look.py`: the search range of a rejected
  alternative widened (its best value reached the edge); the adopted model does not read it.
- RESULT (`30_OUTPUT/_model_2026-12-29c`): 550 more seasons after the entry-level contract eligible (2,034 of 2,656; 1,484 before), none lost; star value 19.12 to 18.44% of the
  salary cap; draft picks' shortfall -0.16 to -0.24% a pick (p = 0.041 to 0.001), most of it in control seasons still ahead, which now cost close to their market value;
  favoured club 58.8 to 57.5%; slope 0.751 to 0.725. The three findings hold: contract clause -1.73 / -2.63, aged 28 to 31 -1.14 / -1.69, former top-10 pick -1.96 / -2.12
  (% of the salary cap, trade-day / realized). "Received any player", the control, meets the rule again (p = 0.036 and 0.024), and does not recur after March 2022 (0.830, 0.965).
- DECISION (Thomas: "Keep them separate"): the games-share and chance-of-playing regressions stay estimated separately for each valuation season.
- DECISION (Thomas: "keep goalie prospects as is"): goaltender prospects keep the shared star value. Evidence at the decision: D+1 goaltenders' remaining NPV averaged 1.59% of the salary cap
  compared with 0.47% implied (goaltender x star probability p = 0.0012); 15 traded goaltenders are worth 2.14% in total, 9.27% with their own star value.
- KEPT (Thomas, twice, for the simpler form): no age discount on squared production (joint p = 0.004; mean change 0.04% of the salary cap for a traded prospect, largest 0.68%).

### 2026-12-30: Findings revised to Karl's comments

- Thomas: "Just add what needs to be added to respond to his comments." Section 5 (how fully clubs price a contract) and the chapter's conclusion are out of Findings, on Karl's
  comments; the favoured-club result is shown by thirds of the predicted gap, with no protocol amendment and no exploratory label (Thomas). No model code, rule or finding changed.
- The same day, Thomas: the regression with the main player's cap hit added is no longer reported in Findings or used to judge a finding. The cap hit is part of xNPV's cost, so it is not a separate
  explanation. The finding rule and the three findings are unchanged.
- The same day, Thomas ("Make the swap"): Findings' regression carries the main player's WAR in his most recent season in place of trailing WAR and trailing WAR above the forecast (22 variables).
  The three findings and the finding rule are unchanged; amendment in `40_DOCS/Backtest_Protocol.md`.
- The same day, Thomas signed Findings off. The scripts and the Stata export now carry the 22-variable regression (`one_regression.py` v2.6, `stata_export_findings.py` v2.0, which holds only what the
  chapter reports). No finding or figure in the chapter changed.

### 2026-12-30 (later): the market value regression includes every signing status

- DECISION (Thomas: "I would rather include the contracts"): players not given a qualifying offer (204), Group 6 free agents (35) and 2 contracts with no label enter the sample. No reason for
  leaving them out was ever recorded.
- LOCK (`skater_forward_projection.XNPV1_RATE`, `xnpv1_price_line.py` v2.5): alpha -0.0076870406, beta 0.0190907153, alpha_d_add 0.0059653605, gamma_term 0.0089663956, sigma 0.01525335, n 2,577,
  rows 8d80df4545f9; term-free 0.0015667728 / 0.0352009581 / +0.0126047213. Replaces the 2026-12-29 lock (in git at bb546a0).
- RESULT (`30_OUTPUT/_model_2026-12-30`, the trial's folder renamed; now the model in force): the three findings hold; star value $17.61M to $16.66M; favoured club ahead 57.5 to 57.3%; slope 0.725 to 0.719.
- DECISION (Thomas: it "would just adding a variable to the regression for the sake of it"): no defenceman x contract length term, although significant (+0.110% of the cap a year, p = 0.019).
- The same day: Draft Picks, Prospects, Findings and Karl's copy of Findings carry this model. The restricted free agent dummy stays out of the market value regression because any discount reflects
  the player's bargaining position (Thomas's wording in Valuing Players).

### Change log, 2026-12-30b (PROJECT_STATE refresh, v3.9; session close)

- REFRESH (Thomas: "you should do a projects state and session closing procedures too"): PROJECT_STATE v3.9, next due 2027-01-06. Session logs 2026-12-23 to 2026-12-30 read.
  Current state, model as built, figures in force and inventory rewritten; the 2026-12-23 sections in History unchanged.
- WORK_QUEUE: live list re-audited to ten items, the 2026-12-23 list kept as written below it. Closed: old item 1's question on a "second source" for the picks' shortfall (not in the
  signed-off Findings), old items 0, 4b, 4c and 5 (done on the model in force).
- STANDING_FLAGS: restricted free agents in the market value regression, with the tested figures.
- CLAUDE.md: its current-state paragraph brought to this refresh.
- No model code, rule or figure changed.

### 2026-12-31: the four chapters checked line by line

- No model change and no decision touched. Every printed figure matched to a rerun or a refit on `_model_2026-12-30`; wording, terms and format fixes are tracked in the four Word files.
- State files: PROJECT_STATE (the chapter table), WORK_QUEUE item 1, `sessions/2026-12-31.md`.
- Later the same day, at session close: Thomas's answers are in and every tracked change is accepted; `Valuing Players.docx` and `Findings.docx` are the only copies of those chapters (the potential draft and
  the "for Karl" copy are deleted, both in git).
- WORK_QUEUE items 4a to 4d added from Karl's emails of 2026-12-29: the literature review (other academic work that values trades in any major sport), the introduction, the conclusion, aligned figure names.
  PROJECT_STATE's current state and CLAUDE.md's current-state paragraph brought up to date. No model code, rule or figure changed.
- Later: the literature review is five pages at most (Thomas); its sources are in `40_DOCS/Literature_Review_Sources.md`; WORK_QUEUE 4a and 4b updated. Only peer-reviewed work is cited in it unless Karl says otherwise.

### 2027-01-01: the literature review started

- Two papers found and the closest study corrected in `40_DOCS/Literature_Review_Sources.md`; the claim and two take-aways narrowed, for Thomas to agree. WORK_QUEUE 4a updated. No model code, rule or figure changed.
- Later the same day: ProQuest searched through Lakehead and three papers read (Hobbs, Schaupp and Singh 2026; Chandrakumaran, dated 2022; Chan, Cho and Novati 2012, new). The claim stands as worded. EconLit not available at Lakehead. No decision changed.
- Later: Thomas agreed the review's structure; a first draft from another session reviewed and its sources merged into `40_DOCS/Literature_Review_Sources.md`; WORK_QUEUE 4a updated.
- Later the same day: the review revised in the style of the finished chapters and saved as `40_DOCS/Literature Review.docx`. The WAR reason in the draft is cut (Thomas: not his).
