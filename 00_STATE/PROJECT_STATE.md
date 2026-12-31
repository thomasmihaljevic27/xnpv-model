# PROJECT STATE — NHL Trade Market Efficiency

<!-- Canonical default-context anchor. Source of truth is this file plus its three siblings in
     00_STATE/ (WORK_QUEUE.md, DECISIONS.md, STANDING_FLAGS.md) and the per-session log in
     00_STATE/sessions/, all version-controlled in git. Craft is retired as a canonical surface.
     This file holds: objective, model spec, current build state, the data/scripts inventory,
     locked regression results, per-pillar status, and the file-management protocol. -->

**Generated:** 2026-12-30
**Refresh due:** 2027-01-06 (7-day cadence)
**Maintained by:** Claude, at session close (see the DECISIONS.md change log)
**File version:** 3.9 (v3.9 refresh 2026-12-30: the current state, the changes to the model as built, the figures in force and the inventory rewritten from the code and `_model_2026-12-30`; the 2026-12-23 sections moved to History unchanged; session logs 2026-12-23 to 2026-12-30 read; see DECISIONS 2026-12-30b. v3.8 refresh 2026-12-23: the current state, the changes to the model as built, the figures in force and the inventory rewritten from the code, `numbers.json` (560 trades) and `clause_disguise.csv`; the write-up's status by chapter added; the 2026-11-24 sections moved to History unchanged; session logs 2026-11-24 to 2026-12-23 read; see DECISIONS 2026-12-23b. v3.7 refresh 2026-11-24: the current state, the model as built, the figures in force and the inventory rewritten from the code and the runs of 2026-11-17 to 2026-11-24; the findings, the write-up plan and the checks added; the 2026-11-15 sections moved to History unchanged; session logs 2026-11-17 to 2026-11-24 read; see DECISIONS 2026-11-24. v3.6 refresh 2026-11-15: the current state, the model as built, the figures in force and the inventory rewritten from the code and the runs of 2026-11-11 to 2026-11-15; the back-test's findings added; the 2026-10-22 sections moved to History unchanged; session logs 2026-10-23 to 2026-11-15 read; see DECISIONS 2026-11-15e. v3.5 refresh 2026-10-22: the current state, the model as built, the figures in force and the inventory rewritten from the code and the 2026-10-21 runs; the 2026-10-14 sections moved to History unchanged; session logs 2026-10-14 to 2026-10-21 read; see DECISIONS 2026-10-22. v3.4 refresh 2026-10-14: the current state, the model as built and the figures in force rewritten from the code; the inventory replaced; the dated entries, the old model spec, the old inventory, the retired-rebuild section and the old regression record moved to History unchanged. Session logs 2026-09-28 to 2026-10-14 checked against the dated entries: each has one. See the DECISIONS.md 2026-10-14b entry. v3.3: v3.3 refresh 2026-09-28: every session log since 2026-09-08 checked as referenced in the state files; inventory and pending list reconciled; see the DECISIONS.md 2026-09-28k entry. v3.2 restructure 2026-09-09: PROJECT_STATE.md split into four state files + a per-session log; see DECISIONS.md change log. Not a weekly refresh — Generated / Refresh-due unchanged.)

> **Refresh note (2026-09-08).** The previous snapshot was v2.9, generated 2026-07-29 and due
> 2026-08-05. It ran six weeks stale. Two sessions in that window went unrecorded on every
> surface: the 2026-08-28 supervisor meeting and the 2026-09-08 repository migration. Both are
> written up in the new section below and applied to Craft in the same pass. **Every model
> figure in this file still dates from the 2026-07-28 runs and has not been reproduced since
> the migration.** See the compounded verification flag before citing any of them.

---

## STALENESS TRIGGER — READ THIS FIRST (instruction to Claude)

Before doing substantive work in any chat, check today's date against **Refresh due** above.

- **If today is on or after the Refresh due date:** this snapshot is stale. Do **not** silently rely on it. First tell Thomas: *"The PROJECT_STATE snapshot was generated on [Generated date] and is now past its weekly refresh. Want me to run the refresh before we proceed?"* Then, on his go-ahead, run the **Refresh protocol** below.
- **If today is before the Refresh due date:** treat this file as current. Where it conflicts with older project-instruction text or dated project files, this file wins — it is the more recent snapshot.

This is a soft trigger: it works only because this file sits in context each chat and the above is a standing instruction. Honour it. The same staleness caveat covers the sibling files (WORK_QUEUE.md, DECISIONS.md, STANDING_FLAGS.md) — they share this file's Generated / Refresh-due dates.

---
## Refresh protocol (run when stale, or whenever Thomas asks)

1. **Confirm the date** and state how stale the snapshot is.
2. **Read the session log** — every `00_STATE/sessions/*.md` written since the Generated date. That is the primary record of what changed: decisions made, work done, artifacts touched, threads left open.
3. **Cross-check against `git log --stat 00_STATE/ 20_CODE/`** for the same window — commits are the mechanical second copy; anything in a commit but not in a session file is a gap to close.
4. **Reconcile.** Edit whichever of the four state files each change touches: PROJECT_STATE.md (build state, inventory, regression results, pillar status), WORK_QUEUE.md, DECISIONS.md (locked decisions + change log), STANDING_FLAGS.md.
5. **Compile conflicts and questions** — anything where the session files, the commits, or the state files disagree, or where a decision is ambiguous.
6. **Bring the conflicts to Thomas** and let him resolve them. Do not guess on load-bearing items.
7. **Re-stamp** the Generated date, advance the Refresh due date by 7 days, bump the File version, and append an entry to the **DECISIONS.md change log**.

---
## Precedence & layers

- **Order of authority:** the four `00_STATE/` files (PROJECT_STATE.md, WORK_QUEUE.md, DECISIONS.md, STANDING_FLAGS.md), `MODEL_DIRECTIVES.md` (Thomas's directives; the model must match it) + the `sessions/` log, all in git — these ARE the source of truth; then the model overview / scoping doc; then the Research Brief. **There is no paper manuscript** — writing begins only after the model is built.
- **Craft is retired as a canonical surface (2026-09-09).** It may survive as a personal reading/scratch space, but Claude does not read, reconcile against, or sync to it. "How it works" explainers now live in `40_DOCS/`. Historical note kept for the lesson (2026-07-28): Craft received a full content overhaul at 17:09 on 2026-07-28, AFTER the v2.6 snapshot of this file was taken at 11:26. For roughly six hours Craft was the more current surface and this file was the stale one. v2.7 reconciles them. The lesson is recorded because it recurred twice in one session: read the live hub before asserting anything about its contents, rather than trusting a snapshot that sits in context.
- **SQLite + local files** are the heavy data store (source of truth for data). Only summaries, schemas, diagnostics, and small aggregates travel into chats.
- **This file** is the lightweight current-state anchor that seeds default context.

---
## Objective

Put all three trade-asset classes — rostered players, draft picks, non-roster prospects — on one common scale: projected surplus value in dollars over a defined horizon, risk- and time-adjusted. Then back-test historical trades against realized outcomes to find categories of systematic mispricing. The cross-asset integration is the central contribution. Audience: economics faculty (supervisor **Karl**, econometrics) and sports-analytics practitioners. Karl weighs identification (circularity, look-ahead, selection) most heavily.

---
## Current state (refresh 2026-12-30)

Written from the code that runs, the outputs in `30_OUTPUT/_model_2026-12-30` and the session logs 2026-12-23 to 2026-12-30. The
sections as they stood at the 2026-12-23 refresh are in History, as written.
The model is built. **The model in force is `30_OUTPUT/_model_2026-12-30`** (its extended trades in `_extended_run/`), on this desktop only.
The work is the write-up for Karl. As of 2026-12-31 every tracked change in the four chapters is accepted and they are ready for Thomas to send; Valuing Players is due that day.
Next, at Karl's request (emails of 2026-12-29): one document with an introduction, a literature review, an overall conclusion and aligned figure names (WORK_QUEUE 4 to 4d).

| Pillar | State | Code |
|---|---|---|
| Skater contracts | Changed since 2026-12-23: a defenceman is priced a flat amount above a forward, not more per win; seasons since debut out of the games share (2026-12-29); arbitration eligibility counted from professional games (2026-12-29); every signing status in the market value regression, n 2,577 (2026-12-30) | `skater_forecast.py` v2.5, `participation_model.py` v2.0, `xnpv1_price_line.py` v2.5, `arb_count.py` v1.1, `rfa_terminal_value.py` v2.10, `contract_npv.py` v3.5 |
| Goalie contracts | Unchanged since 2026-12-23 | `contract_npv.py` v3.5, `goalie_value_engine.py` |
| Draft picks | Drafted players' arbitration eligibility counted from professional games (2026-12-29); the star value moves with the market value regression | `pick_curve.py` v1.14, `traded_pick_values.py` v1.3 |
| Prospects | The specification is unchanged since 2026-10-24; no intercept kept, the test reported in the chapter (2026-12-27) | `prospect_values.py` v1.13, `prospect_intercept_check.py` v1.1 |
| Trades | All 567 trades of the declared window valued | `traded_player_values.py` v1.7, `contracts_2017.py` v1.3, `page_2017_values.py` v1.10, `rights_values.py` v1.8, `clause_fill.py` v1.1, `trade_ledger_extend.py` v1.0, `trade_refresh.py` v1.1 |
| Back-test | Run on this model, on WAR and both Game Value measures (2026-12-30) | `backtest.py` v1.13, `trade_sides.py` v1.0, `findings_refresh.py` v1.2 |
| Findings | One regression, 22 variables (2026-12-30: the most recent season's WAR in place of the two trailing WAR variables; the cap hit is no longer added as a check), 560 two-club trades; three findings | `one_regression.py` v2.6, `facts_fill.py` v1.4, `favoured_by_gap.py` v1.1, `findings_numbers.py` |
| Stata | Every export and both do-files on this model, their checks passed (2026-12-30); not run in Stata. The four-document codebook (`40_DOCS/Stata_Codebook.md`) still describes the November chapters | `stata_refresh.py` v1.3, `stata_export_findings.py` v2.0 |

**The write-up, by chapter.** All four carry the model in force. The Word files are the chapters; the builders are behind them.

| Chapter | Where it stands | Next |
|---|---|---|
| Valuing Players | Rewritten in five sections; the opening and Section 1 as far as the comparable players cut by Thomas 2026-12-30 (4695b17); his shorter version moved into `Valuing Players.docx` 2026-12-31, checked line by line, every change accepted | Thomas sends it, due 2026-12-31 |
| Valuing Draft Picks | Karl's 15 comments answered; every change accepted 2026-12-30. The copy Karl has (2026-12-21) carries older figures. Checked line by line 2026-12-31, every change accepted | Thomas sends it |
| Valuing Prospects | Signed off on Karl's 13 comments 2026-12-28; every change accepted 2026-12-30. Checked line by line 2026-12-31, every change accepted | Thomas sends it |
| Findings | Signed off 2026-12-30 on Karl's comments; the new figures accepted the same day. Checked line by line 2026-12-31, every change accepted | Thomas sends `40_DOCS/Findings.docx`, which carries his six comments to Karl |
| Thesis Draft, the companion, the flow chart | Built 2026-11-26 to 2026-11-29, before the rewrites | Nothing until the merge (WORK_QUEUE 4 to 4d) |

**The findings (the chapter; % of the 2025-26 cap a club, trade-day xNPV then realized NPV).** A finding is significant at 5%
with the same sign in both regressions.

| Received, as the main player | Trade-day xNPV | Realized NPV | After March 2022 (357 trades) |
|---|---|---|---|
| A contract clause | -1.79% (p = 0.001) | -2.66% (p = 0.001) | trade day only: -2.14% (0.002), -0.58% (0.400) |
| Aged 28 to 31 | -1.12% (p = 0.006) | -1.62% (p = 0.013) | both: -0.92% (0.014), -0.96% (0.020) |
| A former top-10 pick | -1.92% (p = 0.025) | -2.09% (p = 0.035) | realized only: -1.23% (0.083), -1.71% (0.031) |
| (A defenceman, not a finding since 2026-12-29) | -0.52% (p = 0.125) | -1.42% (p = 0.002) | neither: +0.40% (0.200), -0.26% (0.476) |

- Nine other variables are significant in one of the two regressions only; two seasons left on the contract is the closest to the line (trade day, p = 0.0498).
- Trade-day value against outcome, leaving out the 52 trades with a gap of exactly zero (515 left): the favoured club gained in 62.3%; by thirds of the
  predicted gap 52.9%, 57.3% and 76.7%; slope 0.721.
- Picks delivered 0.26% of the cap less than forecast each [-0.39, -0.12]; players and prospects did not differ significantly.
- Measured in Game Value, the back-test's results: 11 hold, 1 is not confirmed. In the regression the former top-10 pick's realized loss is -1.20% (p = 0.191). The chapter does not report Game Value (Thomas, 2026-12-17).
- Decided on what the chapters say: circularity and the star value's look-ahead not raised unless Karl asks (2026-12-21); the cap-hit test cut (2026-12-30);
  Findings' Section 5 and conclusion out (2026-12-30); restricted free agents may be priced differently, but are not, because the discount reflects bargaining power (2026-12-30).

## Model as built (2026-12-30)

As in the 2026-12-23 section (History), with these valuation rules changed since, each Thomas's decision (DECISIONS 2026-12-29 and 2026-12-30):
- **Defencemen:** a flat amount a season above a forward ("Switch it"), in every place that prices a skater season (`defence_intercept`).
- **Games share:** seasons since debut dropped ("Drop it").
- **Arbitration eligibility:** counted from the professional games known at the valuation, for contracts and drafted players ("Yes, switch it"), not PuckPedia's mark.
- **Market value regression:** every signing status ("I would rather include the contracts"); no defenceman x contract length term and no restricted free agent term.
- **Kept after a look:** the league minimum adjustment; the games share and chance of playing estimated separately for each season; goaltender prospects on the
  shared star value; no intercept in the prospect regressions.

## Figures in force (2026-12-30; from the code and `_model_2026-12-30`)

| What | Value | Where |
|---|---|---|
| Skater line, term-in (`XNPV1_RATE`, re-locked 2026-12-30) | alpha -0.0076870406; beta 0.0190907153; defence, flat +0.0059653605; gamma_term 0.0089663956; n 2,577 | `skater_forward_projection.py` |
| At the 2025-26 cap | $1.823M per forecast win; a defenceman +$0.570M a season; +$0.856M a season per year of term | same |
| Goaltender line (`GOALIE_RATE`, 2026-12-23, pull 60%) | alpha -0.0259379714; beta 0.0188725795; gamma_term 0.0079997357; n 333 | `contract_npv.py` |
| Star value | $16.66M (se 1.82), 17.44% of the 2025-26 cap | `pick_curve.py` v1.14 |
| Back-test, declared window | 567 trades; slope 0.719 [0.515, 0.870], R-squared 0.298; favoured club ahead 57.3% [53.1, 61.3], p = 0.002; picks -$0.247M an asset [-0.375, -0.112] | `backtest_results.csv` |
| Back-test, all trades | 931 trades; slope 0.616 [0.460, 0.759]; favoured club ahead 60.1% [57.1, 63.3] | `_extended_run/backtest_results.csv` |
| Traded assets' total value | 1,648 at -$372.20M; 3,238 at -$669.32M (2025-26 cap) | `trade_asset_values.csv`, both ledgers |
| The regression | 560 trades; R-squared 0.417 trade day, 0.152 realized, 0.157 on seasons played | `numbers.json` |
| Contract price regression (no longer in the chapter) | value 0.390 [-0.008, 0.729], p = 0.058; cap cost -0.372, p = 0.025; first stage 0.476, t = 21.8; 888 club sides | same |
| Discount and cap growth | 3% each | D11, D17 |

## Data and scripts (2026-12-30)

**Source data (`10_SOURCE/`).** As 2026-12-23.

**Live code (`20_CODE/`, 63 scripts).** New since 2026-12-23: `arb_count.py`. Changed: the versions in the table above.

**New checks (`25_TESTS/`).** Findings: `favoured_by_gap.py`, `last_season_war.py`. Chapter figures: `chapter_figures_run.py`, `player_section1_figures.py`,
`player_games_playing_figures.py`, `player_pricing_figures.py`, `player_example_table.py`, `player_chapter_checks.py`, `goalie_chapter_figures.py`,
`goalie_weight_table.py`. Model questions tested: `defence_price_test.py`, `price_line_all_statuses.py` (its guard holds only on bb546a0), `arb_count_run.py`,
`arb_count_compare.py`, `arb_eligibility_check.py`, `games_share_debut_test.py`, `games_one_step_check.py`, `forecast_later_seasons.py`,
`forecast_weights_before_window.py`, `prospect_intercept_check.py`, `lockout_own_share_check.py`.

**The documents.** Edit the Word files; the four builders and `numbers.json`'s extra figures are behind them (WORK_QUEUE 4). `doc_check.py` runs on any Word file.

**Which machine has what.** This desktop (`Thomas`) has the model in force in `30_OUTPUT/_model_2026-12-30`; its live `30_OUTPUT` is the old model, so set
`OUTPUT_DIR` to that folder. It lacks five CapWages pages the laptop has, so a rebuild here fills two clauses by hand (`--restore-clauses`), and the back-tests must
be rerun after that step, before `stata_refresh.py`. The laptop (`thoma`) has older outputs until the folder is copied or the chain is re-run (WORK_QUEUE 5).

## Pointers

- Live work: `00_STATE/WORK_QUEUE.md` (top section).
- Thomas's model directives, investigations and open decisions: `00_STATE/MODEL_DIRECTIVES.md`.
- Locked decisions and the change log: `00_STATE/DECISIONS.md`.
- Identification flags and open questions: `00_STATE/STANDING_FLAGS.md`.
- Session-by-session record: `00_STATE/sessions/`.
- How-it-works explainers and audits: `40_DOCS/`; supervisor snapshots: `40_DOCS/Supervisor_Drafts/`.

---


## Player pillar — goaltender wiring CLOSED for observed seasons (P2, 2026-06-30)

Full chain wired: trailing weight (50/30/20 cascade) → shrinkage (lambda=0.65) → dollar conversion (rate above) → Value_t, joined to existing Cost_t (`cs_cap_hit`/`pp_cap_hit`) → Surplus_t. Output: `goalie_value_spine.csv`, 1,730 of 1,752 goalie contract-seasons valued (2015-2025 observed range). 22 pre-2015 rows excluded (outside the regression sample window); 71 rows use an extrapolated cap ceiling beyond 2027-28 (flat 3%/yr placeholder).

**Bug caught and fixed mid-build:** a naive exact-name join initially mislabeled 54% of rows as "rookie." Verified root cause: 748 genuinely have no NHL WAR record (true rookies + never-played-meaningfully depth goalies — correct fallback to league average), and 181 are FUTURE contract years (2026-2032) beyond any actual WAR data — now separately flagged as `future_season_static_placeholder`, not conflated with rookies. Name normalization only recovered 2 additional matches (180→182); spot-checked 12 known starters (Shesterkin, Hellebuyck, Vasilevskiy, etc.), all matched cleanly.

**Known limitation, not fixed:** the 181 future-season rows use a static league-average placeholder, not a real forward projection — no aging-curve-based decay model exists for goalies (or skaters — same project-wide gap, see Phase 1). Low priority since the back-test window (2018-present) sits entirely within observed WAR data.

---
## Power analysis (Phase 2, first run 2026-06-30)

946 trade groups (2018-2026, multi-team collapsed via `linked_trade_id`). 69.1% involve a draft pick (unpriceable until Phase 3). Cleanest current category (player-only, no pick, no prospect-proxy) = **205 trades (21.7%)**. Of those: only **14 all-goalie** (fully priceable today), **154 all-skater** (blocked on Phase 1), 153 need Phase 4a (mid-season allocation), 53 carry an NTC/NMC clause-holder flag (upper bound, not a confirmed forced trade). Era split (flat-cap 91 / post-flat 88 / pre-flat 26) confirms the regime indicator is load-bearing. Fixed a boolean-comparison bug mid-run that had silently zeroed out the monopsony count (`== 'True'` string compare against actual Python bools). Output: `power_analysis_trade_groups.csv`.

**Key finding:** the real bottleneck is Phase 1 (skater NPV engine + discount rate), not the back-test items the old queue prioritized — triggered the full re-sequencing above.

**Framing caveat, raised directly by Thomas:** running this against an almost-entirely-unbuilt model meant near-total blockage was the expected floor, not a genuine discovery — should have stated that expectation before running, not after. The category-size breakdown and the bottleneck-identification are the real value; the raw pass/fail count itself wasn't news. **Must re-run after Phase 3 closes.**

---
## Game-level model — Phase 4a-i CLOSED (2026-07-03)

The non-Bacon, goal-denominated per-skater-per-game metric is built and validated end-to-end on 11,870 games (2017-18 -> 2025-26). Four-script chain (see Scripts inventory). Purposes: (a) mid-season trade allocation via the per-game `team` column; (b) the designated non-Bacon outcome yardstick for the circularity fix. **Zero Bacon inputs anywhere in the chain** — weights come from a fixed accounting identity (equal split among skaters actually on ice) plus league-estimated factors, never fitted to Bacon.

**Validation (both machines, matching to 3+ decimals):** accounting identity exact (+0.000000); orphan tripwire 0; **season-level regression: metric explains 58.3% of team-season goal differential (R²=0.583, slope 1.085), fitted to nothing**; game-level R²=0.034 — honestly benchmarked against MoneyPuck's public model (R²≈0.07 per game with richer features; single games are mostly luck for every model); goals-per-win = 5.90; penalty value v = 0.2097; eyeball test passes (2023-24 leaders: McDavid, MacKinnon, Tkachuk...).

**Documented limitations:** equal split cannot separate a player from his linemates (teammate confound — why the metric is scoped to allocation + validation, not standalone player valuation); xG top-decile overpredicts (~21.8% vs 17.0%, partly era drift; log-distance and slot-indicator fixes tested and rejected on evidence); 2,629 bench/team penalties credited to no individual (correct per feed).

**NHL feed corruption found and neutralized (exactly 3 games league-wide):** 2025020565 (another game's shifts misfiled under its id), 2021020513 (every shift triplicated, one copy with corrupted team label), 2024030116 (shift-chart player absent from the official box score). Fix: the roster-truth rule (Script 1 v1.3) + scraper v2.4's foreign-team filter. Also: the 2019-20 COVID round-robin contains the only two playoff-type shootout games in nine seasons (2019030002, 2019030016) — shootout detection now keys on the game's recorded final period, not game type.

**Provider-discipline note:** MoneyPuck's public shot file was downloaded once, solely to benchmark validation *expectations* (what game-level R² a richer public model achieves). It is not an input to any model component and does not touch the single-provider rule.

**GV-adj + architecture decision (2026-07-04).** A WAR-like adjusted version — GV-adj — was built (RAPM teammate/competition separation, shrunken finishing talent, deployment controls). A pre-registered battery testing GV as a full replacement for Bacon skater WAR was run and closed: Bacon is retained for skater value; the defensive-value gap is structural, not a tuning problem (see Resolved Decisions). GV now has three scoped roles — mid-season allocation (GV-raw), and the paired Phase 4b circularity validators (GV-adj + GV-raw). Backward scraping of the game-log store to 2006-07 was confirmed available via live URL tests (not yet run) — relevant to the left-truncation open question.

**Phase 4b primary validator — RUN 2026-07-14.** Tier 1 player-level: `trailing_war(t)` (the exact ex-ante quantity priced into Value_t) vs same-season GV-adj in win units. Headline: r=0.576 / Spearman 0.460 / OLS R²=0.331 on 6,027 player-seasons; per-season r=0.55–0.61 across all nine seasons (no season carries the result, no era break); t+1 horizon r=0.538. Forward/defence split mirrors the known GV defensive gap (F 0.648 vs D 0.302) — same wall from the replacement battery, seen from the outcome side. Framing: descriptive convergent validity, no pass/fail bar (none was pre-registered; retrofitting one post-hoc was explicitly rejected). Run mechanics worth preserving: the join is spine `nhl_id` ↔ GV `player_id` (the GV tables carry NHL ids, NOT PuckPedia ids — a zero-match tripwire now guards this); 47 duplicate player-seasons in the skater spine turned out to be retention-split contract legs (mid-season trade + salary retention, identical projection across legs) — collapsed with a projection-agreement guard, and independently a small structural confirmation of the retention mechanism. **Canonical game-log DB declared: the `Desktop\test` copy** (`C:\Users\thoma\OneDrive\Desktop\test\nhl_gamelogs.sqlite`) — the only copy holding `gv_adjusted` + `player_game_value_repl`; the old `new_scrape` path is superseded. **Robustness leg RUN 2026-07-14 — 4b closed in full.** GV-raw aggregated to player-seasons (regular season only, both the zero-sum `game_value` and replacement-rebased `gv_repl` columns): rebased r=0.609, zero-sum r=0.564 vs the GV-adj primary 0.576 — a tight three-validator band, stable in every season, gentle t+1 decay in all three. Two interpretive notes: (a) GV-raw matching/exceeding GV-adj is consistent with the earlier persistence finding (raw 0.809 vs adj 0.779) — the RAPM adjustment strips team-context signal that Bacon WAR also carries; a finding about metric content, not a reason to reopen the locked primary designation. (b) Rebased-D (0.442) is not cited as the defence headline — the rebase's known offensive-D inflation plus shared deployment correlation likely contributes; the honest defence range is 0.28-0.30 across the other two validators.

---
## Player-model review — STAGE 1 CLOSED (2026-07-27)

An external review of the player pillar (`player_model_review.md`) listed ten Stage 1 items:
corrections that bring the code into line with rules the project had already adopted. All ten are
now closed. Every fix was built, run locally by Thomas, and cross-checked against an independent
run before being accepted. Seven scripts changed.

**What each item was, and what it did**

| item | file(s) | outcome |
|---|---|---|
| 1.1 goalie out-year projections | `goalie_value_engine.py` v1.1 | 98 rows / 38 goalies now carry the goalie's own projection instead of the league average; 83 never-played rows retagged only. Net +$36.9M on the goalie panel. Parity gate still passes. |
| 1.2 retirement-risk lookup | `contract_npv.py` v1.2 | Both lookup axes (age AND quality) were read one season too late. Corrected to k−1. 922 contracts move, +$137.1M. |
| 1.3 projection multiplier floor | `skater_forward_projection.py` v1.2 | `RATIO_FLOOR = 0.0` added. 67 rows across 39 contracts had wanted a NEGATIVE multiplier (worst −2.86). 41 contracts move, all upward, +$8.4M. |
| 1.4 thin cells in the risk table | `exit_hazard.py` v1.2 | Cell means replaced by a fitted additive model (quality + age, main effects). Two skater cells and FOUR goalie cells had read exactly 0.0% — i.e. asserted certainty. 1,450 contracts move, +$16.6M. |
| 1.5 traded player's lost half-season | `skater_value_engine.py`, `skater_forward_projection.py` | Team-halves are now summed, not discarded. One live case (Nick Paul 2022), +$2.30M — he had been routed onto the wrong projection branch entirely. |
| 1.6 name cleaning in the aging curve | `aging_curve.py`, `skater_forward_projection.py` | Careers keyed on the cleaned name; five split careers reunited; the two Elias Petterssons kept apart by explicit rule. |
| 1.7 non-consecutive season windows | `aging_curve.py` | 338 windows had paired non-consecutive seasons (worst: ages 21 and 30 treated as consecutive). Dropped from the comparables pool; level falls back to the single season; trend divides by the real age gap. |
| 1.8 identifier / name join guard | `age_join.py` | `join_on_id_and_name()` added, with a self-test that fires on a known conflict every run. No behavioural change; forward-looking guard. |
| 1.9 goalie column type | `goalie_value_engine.py` | `trailing_war` is numeric again (748 rows had carried text, re-typing the column). Was a regression against the locked v1 file, not the original design. |
| 1.10 qualifying-offer salary substitute | `rfa_terminal_value.py` | **RECLASSIFIED: limitation, not correction.** See below. |

**1.6 + 1.7 combined effect on the curve and the valuations**
Careers 1,479 → 1,478; comparables pool 7,869 → 7,531; bandwidth 2.555 → 2.526. Downstream:
1,011 contracts move (34.8%), +$30.5M in total, but the median move is $5k and 90% are under
$167k; largest single move $1.33M. Nine contracts switch projection track, eight of them off the
flat fallback and onto the curve because their careers are now whole. **λ = 0.55 was re-tested,
not assumed** — sampled-career error 1.0226 / 1.0110 / **1.0068** / 1.0095 / 1.0192 at λ = 0.35 /
0.45 / 0.55 / 0.65 / 0.75. 0.55 still wins; the locked value stands and is now re-earned on
corrected inputs.

**1.10 is a limitation, not a fix.** The review proposed falling back to the contract's highest
observed salary when the final year's salary is missing. Of the 1,689 affected contracts, only
**11** have a salary recorded on any season — the salary feed covers a whole contract or none of
it — and the PuckPedia export holds a contract total, not a per-season breakdown, so there is no
alternative source in the current data. Implemented: max-salary fallback where it exists, explicit
tagging (`qo_salary_source`) everywhere else, a guard against substituting while a real salary is
on file, and reporting in the run log (**1,083 real salaries vs 356 substitutes, 25%**; priced
population 411 vs 133). Downstream effect: zero contracts. **Paper statement:** roughly a quarter
of qualifying offers rest on a figure that switches off the CBA's 120%-of-cap-hit ceiling; the
bias runs one way (offer understated → control-year cost understated → surplus overstated); about
2.8% of contracts would have had the ceiling bind, judged from the contracts where the real salary
IS visible. Closing it needs per-season salary coverage extended — the cap-space.com feed is the
natural place to look.

**The review's own reliability — record this before Stages 2-5.** It identified a real problem in
all ten items, but was wrong on mechanism or magnitude in five: 1.1 (row count and population
split), 1.2 (35.8% figure requires five transitions, not the four its worked example implies;
7.5% on that path), 1.3 (attributed the cause to small curve bases — only 18 of 75 rows;
its proposed threshold change would have left 57 pathological rows and re-routed 197 healthy
ones), 1.8 (23 IDs / 217 rows / 47 players, not 33 / 322 / 69), and 1.10 (proposed remedy not
implementable). Treat every Stage 2-5 claim as a hypothesis to verify, not a finding to act on.

**Direction-of-effect pattern (belongs in the robustness section).** Items 1.1, 1.2, 1.3, and 1.5
all moved values UPWARD, and 1.6/1.7 net upward as well. Each is independently defensible, but the
common direction is what a skeptical reader will notice, so it should be presented as a set with
the total effect stated, not as six unrelated corrections.

**No accuracy gain claimed.** The projection's own backcast barely moved (+1.5% over hold-flat at
k=1 before and after; +8.3% vs +8.4% at k=3). Stage 1 bought defensibility, not predictive
performance. One small honest note: for negative anchors at k=1 the curve now trails hold-flat by
1.4% where it previously led by 0.2% (n=233); it still wins clearly at k=2 and k=3.

---
## Sessions log → 00_STATE/sessions/

Moved 2026-09-09 (v3.2). Each working session writes a dated file to **`00_STATE/sessions/`** (`YYYY-MM-DD[letter].md`) summarising that session beat-by-beat: what was discussed, what was decided or done, which artifacts were touched, and — mandatory — any thread left without a follow-up. The two pre-split write-ups (2026-08-28 supervisor meeting, 2026-09-08 repository migration) were migrated there verbatim. The curated arc lives in the DECISIONS.md change log; the session files are the granular substrate you grep.

---

## Standing flags & open questions → STANDING_FLAGS.md

Moved 2026-09-09 (v3.2). Karl's identification axes, the triaged open questions, and the original-conflicts resolution record now live in **`00_STATE/STANDING_FLAGS.md`**.

---

## File management protocol (adopted 2026-07-30)

### Amendment (2026-09-08): git is now the code channel

The tree below is unchanged and still governs. What changed is how code and state move between
machines. `20_CODE`, `00_STATE`, `40_DOCS`, and the four small vendor CSVs travel through the
GitHub repo. `10_SOURCE` heavy data and all of `30_OUTPUT` do not, because GitHub caps files at
100 MB and the game-log database alone is 2.3 GB. **Dropbox is therefore no longer the working
channel for code, but remains the only channel for data.** Local stays authoritative throughout.
The practical trap: generate a spine on one machine and the other goes stale silently, because git
will not tell you. Either re-run the chain or sync `30_OUTPUT` through Dropbox, and treat the most
recent run as canonical.

### Amendment (2026-09-11): the sync is scripted, and it refuses to run on a broken repo

Two machines now sync through one script, `sync.ps1` at the repo root, launched by
`Sync-Desktop.cmd` or `Sync-Laptop.cmd`. The script commits every local change, pulls whatever is
on GitHub and not local, and pushes, in that order. It takes the repo location from its own folder
rather than a hardcoded user path, because the two Windows accounts differ (`Thomas` on the
desktop, `thoma` on the laptop); the two `.cmd` launchers carry the machine-specific path so they
can be pinned outside the folder, and fall back to their own directory if that path is wrong.

Two design points are load-bearing, both of them consequences of a real stall on 2026-09-11 that
left the desktop in detached HEAD with an interactive rebase half-applied. **The pull is
`--no-rebase`, deliberately.** Rebase rewrites local commits onto the remote's and strands you off
the branch when it stops partway, which is what happened; a merge pull leaves you on the branch
whatever else goes wrong, and a merge commit costs nothing on a single-author repo. **The script
refuses to run at all** when `rebase-merge`, `rebase-apply`, `MERGE_HEAD`, or `CHERRY_PICK_HEAD`
exists, or when HEAD is detached: in those states an `add`/`commit`/`pull` sequence compounds the
problem rather than fixing it, so it prints the resolving commands and exits without touching
anything.

The sync moves tracked files only. `30_OUTPUT` is gitignored and does not travel, so the stale-spine
trap above is unchanged: a spine generated on one machine still goes silently stale on the other.

### Where things live, and which copy is authoritative

The local working folder on Thomas's machine is the source of truth. OneDrive backs it up continuously at no effort. Dropbox is the working channel, which is the only cloud surface Claude can read and write. Google Drive is retired. When Dropbox and local disagree, local wins and Dropbox is refreshed from it; a stale Dropbox never means work was lost.

### The tree

- `00_STATE/`, holding the four state files (`PROJECT_STATE.md`, `WORK_QUEUE.md`, `DECISIONS.md`, `STANDING_FLAGS.md`), the `sessions/` per-session log, the four sequence documents, and `MANIFEST.csv`.
- `10_SOURCE/`, vendor and scraped source data. Our code reads it and never writes it.
- `20_CODE/`, flat. Every script, current version only.
- `30_OUTPUT/`, flat. Every spine, panel, curve, diagnostic, and run log.
- `40_DOCS/`, reports, reviews, briefs, and assets.
- `90_ARCHIVE/YYYY-MM-DD/`, superseded material under its original name.

`20_CODE` and `30_OUTPUT` are flat deliberately. The previous per-pillar folders sat empty for a month, then filled with duplicates and Dropbox conflict copies while the real work happened in one flat directory. A structure that contradicts how the code actually runs will keep losing.

### Naming

Filenames in Dropbox are byte-identical to filenames locally. There is no version suffix on a live file; the file in `20_CODE` is current, and superseded copies move to `90_ARCHIVE/YYYY-MM-DD/` under their original name, with the date carried by the folder.

A `<pillar>_<name>` convention was considered and **rejected for code and outputs**. Six scripts are imported as modules by others, so renaming them is a code change requiring an import rewrite and a local re-run; output filenames are equally exposed because scripts read and write them by hardcoded name. More importantly, a file named one thing locally and another in Dropbox breaks the manifest check and licenses the two surfaces to disagree, which is the failure this system exists to prevent. Browsability is recovered through the manifest's `pillar` column instead.

### MANIFEST.csv

One row per file, in `00_STATE/`. Columns: `path`, `filename`, `pillar`, `class`, `session_id`, `dbx_content_hash`, `size_bytes`, `handoff_date`, `verified_locally`, `channel`, `note`. **Reconciled 2026-09-09 (v3.2) into a complete inventory** — 77 rows: every git-tracked file under `20_CODE` / `00_STATE` / `10_SOURCE` / `40_DOCS`, plus the load-bearing `30_OUTPUT` working set and the game-log DB. Before then it listed only the 2026-07-30 handoff set (~13 scripts + spines) and was never complete.

`channel` (new 2026-09-09) says how the file moves and therefore how it is audited:
- **`git`** — the `dbx_content_hash` column holds the **git blob SHA** (from `git ls-files -s`), not a Dropbox hash. The audit for these files is `git status` (clean tree = every row verified) and `git log`. `verified_locally` is `yes` whenever the working tree is clean. **`size_bytes` is the git blob size (2026-09-14 convention), reproducible anywhere with `git cat-file -s <blob>` and equal to the file's LF byte count.** It was previously whatever the writing machine's `stat` reported, which made the column disagree with itself: rows written on the Windows desktop carried CRLF sizes and rows written from a Linux container carried LF sizes, so the same unchanged file read 42,810 bytes in one row and 42,026 in another. Recording the blob size ties `size_bytes` to the same object the hash column identifies and removes the platform from the picture. Size is still not an integrity check on its own (see the audit section), so a size-only mismatch means the row is stale, never that the file is corrupt.
- **`dropbox`** — `30_OUTPUT` outputs and the 2.3 GB `nhl_gamelogs.sqlite`, which do not travel through git. `dbx_content_hash` is `LOCAL_RUN` (they regenerate; the most recent local run is canonical) or an actual Dropbox content hash after a handoff. These are the only rows the Dropbox-hash audit still applies to.

`class` governs how a file is compared when it IS hash-audited. `hashable` covers csv, md, txt, py, and xlsx. `rendition` covers pdf and docx, which the Claude project stores as page-image/markdown extractions, not as files — comparing a rendition to its source produces a guaranteed false mismatch (this caused two spurious conflicts in the 2026-07-30 audit). `binary` covers png and sqlite.

`session_id` is `YYYY-MM-DD` plus a letter where a date carries more than one session.

**Re-audited 2026-09-25c.** Scope now also covers `50_REBUILD/` (it reached main that day). For a
row whose blob changed, or a row added by the audit, `session_id` and `handoff_date` are the date
of the last commit that touched the file (`git log -1 --format=%cs`), since the session letter
cannot be recovered from git; unchanged rows keep what they had. `class` follows the rule above by
extension (html, json, cmd and ps1 count as hashable). Repo-root files other than the existing
`AGENTS.md` row stay out of scope.

### The audit, on the trigger phrase "audit files"

Scope is now `channel = dropbox` rows only — `channel = git` files are audited by `git status` / `git log`, not by hash comparison against a listing.

Direction one asks whether a handoff landed: compare the Dropbox content hash, which any listing returns at no cost, against the manifest row. Match means fine, differ means Thomas edited or reran it and Claude asks which, absent means the handoff never arrived.

Direction two asks whether the Claude project is serving stale files: the same comparison against the project copies, restricted to `class = hashable`. (Largely moot since 2026-07-30 — the Claude project no longer holds scripts or outputs.)

Both report exceptions only. Two operational notes from the migration. Dropbox move jobs can report `internal_error` on every entry while having actually succeeded, so completion is confirmed by listing the destination rather than by trusting the job result. And file size alone is not an integrity check: the pre-rebuild and post-rebuild `draft_yield_curve.csv` are both exactly 845 bytes with different contents.

### What the Claude project holds

Only files that change on a decision cadence: `PROJECT_STATE.md`, the four sequence documents, the two review documents, the Research Brief, the WAR/AAV regression report, and the frozen vendor sources. No scripts, no spines, no panels, no curves, no run logs. Outputs change every run while project files change only when Thomas clicks, so any output kept there drifts by construction. Scripts and outputs are attached per message when being worked on, or read from Dropbox.

**Supervisor review applied (2026-09-10d):** Doc 2 and Doc 5 in `40_DOCS/Supervisor_Drafts/` incorporate the agreed factual and prose corrections. Doc 5 now distinguishes the completed raw within-player era comparison from the unimplemented fitted-profile leg described in the source docstring. Doc 2 retains full explanations and adds the yardstick test. ZIP/XML and core WML checks pass; visual pagination remains unverified. See `sessions/2026-09-10d.md`.

- **2026-09-10e Doc 2 formatting:** User-edited Downloads copy incorporated into Supervisor_Drafts with consistent fonts, heading hierarchy, and spacing. Text preserved exactly; core checks pass; visual pagination remains unverified. See `sessions/2026-09-10e.md`.

- **2026-09-10f:** Supervisor Docs 3-5 reviewed against code and run logs. Clarified tests and calculations; restored the forward term-test result and separate draft intervals, and documented terminal qualification survival starting a new chain. Production unchanged. Report: `40_DOCS/Docs_3_4_5_Review_Notes.md`.

- **2026-09-11b formatting:** Applied Data, Production, and Aging's formatting to the four other user-named explainers in place. Text preserved exactly; XML checks pass. Visual pagination remains unverified because the packaged renderer lacks LibreOffice. See sessions/2026-09-11b.md.

**2026-09-11c document update:** Current user-supplied pricing draft is 40_DOCS/Doc_3_Player_Pillar_II_2.docx, edited for flow and consistent formatting. Numerical results and model settings unchanged. Visual pagination unverified because the bundled renderer lacks LibreOffice.

**2026-09-11d document update:** 40_DOCS/Doc_4_Drafting_Prospects_Unbuilt.docx rewritten for comprehension and matched to the preceding explainer's formatting. Built/proposed distinctions and numerical findings retained. Structural checks pass; visual pagination remains unverified.

**SUPERSEDED by the entry appended at the end of this file on 2026-09-15 after the repair verification: the improvement figures below are measured against a faulty adapter and are corrected there.** **2026-09-15b rebuild status, and what may be quoted from it.** The experimental player rebuild
in `50_REBUILD/` was independently reviewed, answered, and has had its first repair pass. What
is established today: the experimental forecast beats a flat-carry benchmark reproducibly. What
is not established: that it beats the live chain, that the chain is clean of look-ahead through
the market stage, or that any of its dollar figures can be used. **Each dollar figure in the
candidate reports is withdrawn** until the participation event, the market dating and the cap
path with discounting are repaired and the chain is refit. The comparator those reports call
the production chain is a flat trailing anchor with no aging path and no survival weighting, so
each improvement quoted against production is an improvement against a simpler rule; the
attribution appears in report prose, model labels and log output, and is corrected in none of
them yet. Two defects are repaired and asserted: the shortened-season units, and four silent
defaults that returned fabricated numbers rather than refusing. The market holdout is spent
(see STANDING_FLAGS and `40_DOCS/model_evidence/Holdout_Inventory.md`); the forecast holdout is
believed intact and is now recorded rather than reconstructed. Nothing in production changed
and no locked decision was reopened. Repair sequence and the two decisions owed are in
WORK_QUEUE.

**2026-09-15b rebuild status, CORRECTED after the repair verification.** The comparator used in
the earlier entry was a production adapter that reimplemented two of production's rules and got
both wrong. Corrected, on rows production can price: **the rebuilt chain beats the live chain by
14.4% in the valuation season and by 8% to 9% from one season out.** The gain is an old-player
gain and should be described as one: 43.1% at 34 and over, 20.2% at 31 to 33, 11.0% at 27 to 30,
2.9% at 23 to 26, and a 0.4% loss at 22 and under. **The previously reported 28.6% improvement on
below-replacement players is withdrawn; correctly measured it is 2.6%.** The star residual is
inverted rather than repaired, at -0.57 wins against production's +0.67. Each dollar figure
remains withdrawn pending reconciliation against production's contract NPVs. Repair items 1 to 7
and all six verification findings are complete; the check suite is at 14 of 14. No production
file changed and no locked decision was reopened.


---

## History (kept as written)

### The sections as of the 2026-12-23 refresh (updated to 2026-12-30), superseded 2026-12-30

#### Current state (refresh 2026-12-23)

Written from the code that runs (versions as each script prints them), the laptop's runs of 2026-12-18 to 2026-12-23 and the
session logs 2026-11-24 to 2026-12-23. The sections as they stood at the 2026-11-24 refresh are in History, as written.
The model is built. Its one change since 2026-11-24: on 2026-12-23 the 2012-13 lockout season went on its 48-game schedule in the player
forecast, and the goaltender pull to 60% with it (STANDING_FLAGS, "The lockout season"). Figures below marked "corrected" are from that run. The work is the write-up for Karl (deadline end of December).

**Update 2026-12-29 (Thomas: "Switch it").** The skater market value regression prices a defenceman a flat amount above a forward, not a price per
win, and was re-locked. The findings below, and the Findings, Draft Picks and Prospects chapters, carry the figures of that model, from
`30_OUTPUT/_model_2026-12-29` and its `_extended_run/` on this desktop. Findings has three findings, not four. The chapter rows below are as of
2026-12-23; the session log of 2026-12-29 has what has happened since.

**Second update 2026-12-29 (Thomas: "Yes, switch it").** Arbitration eligibility is counted from a player's professional games known at the
valuation (`arb_count.py` v1.0; `rfa_terminal_value.py` v2.10, `contract_npv.py` v3.5, `rights_values.py` v1.8, `backtest.py` v1.12), not read
from PuckPedia's mark. Drafted players are counted the same way since later that day
(`arb_count.py` v1.1, `pick_curve.py` v1.14, `backtest.py` v1.13; Thomas: "The pics should have been adjusted"). **Since 2026-12-30 the model in force is `30_OUTPUT/_model_2026-12-30`** (the market value regression includes every signing status, n 2,577; DECISIONS 2026-12-30, later). All four chapters, Karl's copy of Findings (tracked changes, except in Karl's copy) and the Stata files carry it. The findings below carry its figures; Findings and Valuing
Players carry them as tracked changes. Draft Picks and Prospects are unchanged: the pick curve keeps its own count, on NHL games alone.

| Pillar | State | Code |
|---|---|---|
| Skater contracts | 2012-13 on 48 games and the rate re-locked 2026-12-23; otherwise as the 2026-10-21 re-lock (xNPV 1, D33; the term left at the valuation date) | `skater_forecast.py` v2.4, `participation_model.py` v2.0, `skater_forward_projection.py`, `rfa_terminal_value.py` v2.9, `contract_npv.py` v3.4 |
| Goalie contracts | Pull 60% (65% before), rate re-locked, games share on each season's schedule (2026-12-23); priced on their own chance of playing | `contract_npv.py` v3.4, `goalie_value_engine.py` |
| Draft picks | The curve unchanged since 2026-11-11. One traded pick whose selection the ledger did not have now takes it from the NHL's draft records (2026-12-18) | `pick_curve.py` v1.12, `traded_pick_values.py` v1.3 |
| Prospects | Unchanged since 2026-10-24 | `prospect_values.py` v1.13 |
| Trades | All 567 trades of the declared window are valued (2026-12-18; 563 before): the four left out had a missing pick selection, player id, position or contract | `traded_player_values.py` v1.7, `contracts_2017.py` v1.3, `page_2017_values.py` v1.10, `rights_values.py` v1.7, `clause_fill.py` v1.1, `trade_ledger_extend.py` v1.0, `trade_refresh.py` v1.1 |
| Back-test | Re-run on the laptop 2026-12-18 on the 567 trades | `backtest.py` v1.10, `trade_sides.py` v1.0, `findings_refresh.py` v1.2 |
| Findings | Signed off 2026-12-23: one regression, 23 variables, 560 two-club trades (the 7 three-club trades left out), the main player rule, robust standard errors; four findings | `one_regression.py` v2.5, `facts_fill.py` v1.3, `clause_disguise.py` v1.2, `findings_numbers.py` v1.5, `findings_doc.js` v6.17 |
| Stata | The findings export and its guide match the chapter (560 trades). The four-document codebook and the pillar exports date from 2026-11-27 or earlier and do not carry the rewritten chapters | `stata_export_findings.py` v1.5, `stata_refresh.py` v1.3 |

**The write-up, by chapter.**

| Chapter | Where it stands | Next |
|---|---|---|
| Findings (`40_DOCS/Findings.docx`) | Signed off 2026-12-23; edited by Thomas since (his copy of 11:47, committed); the corrected figures in as tracked changes. `findings_doc.js` v6.18 is behind it in 4 paragraphs | 2026-12-30: Karl's comments answered as tracked changes (Section 5 and the conclusion out); the regression has 22 variables, with the most recent season's WAR in place of the two trailing WAR variables (`one_regression.py` v2.6); signed off by Thomas 2026-12-30; the copy for Karl is in `40_DOCS/Supervisor_Drafts/` (WORK_QUEUE 00) |
| Valuing Draft Picks | Signed off and sent to Karl 2026-12-21, his 15 comments answered as tracked changes; the corrected figures in as tracked changes since, which Karl does not have; `pick_doc.js` v1.53 | The star value trend's new paragraph agreed (Thomas, 2026-12-27); Thomas sends Karl the corrected copy |
| Valuing Prospects | Signed off 2026-12-16 and edited since; the corrected figures accepted. Back from Karl 2026-12-26 with 13 comments, on the 2026-12-17 copy. The whole chapter signed off on his comments 2026-12-28 (`prospect_doc.js` v1.38 matches); the Changes document for Karl was archived 2026-12-29, because its figures predate that day's rebuilt model | Thomas sends the chapter to Karl (WORK_QUEUE 3); no new Changes document (Thomas, 2026-12-29: "not needed") |
| Valuing Players | Being rewritten to Karl's 49 comments on v1.5: structure, keep-and-cut list and take-aways agreed 2026-12-23 (`40_DOCS/Valuing_Players_Rewrite_Plan.md`); the opening signed off 2026-12-28; Section 1 signed off to the end of Aging (2026-12-28); Section 1 and Section 2 (market value) since signed off, Section 2 "for now" (2026-12-29); every section since rewritten and Thomas's copy saved with all changes accepted (49df37f). The final edit (his review list and an outside review's, merged) is in the file as tracked changes, 2026-12-29 | Thomas accepts or rejects the final edit; the arbitration eligibility paragraph in Section 3 follows the rebuild |
| Thesis Draft, the companion, the flow chart | Built 2026-11-26 to 2026-11-29, before the rewrites | Nothing until the chapters are signed off (Thomas, 2026-12-23) |

**The findings (the chapter; % of the 2025-26 cap a club, trade-day xNPV then realized NPV).** A finding is significant at 5%
with the same sign in both regressions.

| Received, as the main player | Trade-day xNPV | Realized NPV | After March 2022 (357 trades) |
|---|---|---|---|
| A contract clause | -1.74% (p = 0.001) | -2.75% (p = 0.001) | trade day only: -2.10% (0.003), -0.48% (0.515) |
| Aged 28 to 31 | -1.16% (p = 0.005) | -1.78% (p = 0.008) | both: -0.85% (0.026), -0.96% (0.029) |
| (A defenceman, no longer a finding) | -0.67% (p = 0.052) | -1.48% (p = 0.003) | neither: +0.40% (0.206), -0.22% (0.565) |
| A former top-10 pick | -1.99% (p = 0.024) | -2.36% (p = 0.024) | realized only: -1.36% (0.062), -1.93% (0.022) |

- **The clause and the cap hit.** With the cap hit held constant the clause's trade-day loss is no longer significant (-0.75%,
  p = 0.108) and its realized loss remains (-2.24%, p = 0.015).
- The whole window: slope of realized on trade-day value 0.751 [0.547, 0.904]; the favoured club ahead in 58.8% of trades
  [54.6, 62.9]; picks delivered 0.16% of the cap less than forecast each [-0.30, -0.01].
- The contract price: clubs pay 0.40 per $1 of contract value (two-stage, p = 0.058, [-0.01, 0.76], 888 club sides), well below 1.
- Decided on what the chapter says: Game Value out (2026-12-17); the any player rule out (2026-12-18); the former top-10 pick a
  regular finding (2026-12-18); circularity and the star value's look-ahead not raised unless Karl asks (2026-12-21); the
  "Clubs selling players" and "Cap dumps" passages cut (2026-12-21).

#### Model as built (2026-12-23)

As in the 2026-11-24 and 2026-11-15 sections (History). No valuation rule has changed since; what has:
- **Missing records filled by hand or from the league, not by rule (2026-12-18 and 2026-12-23).** A pick's selection from the
  NHL's draft records; a player's NHL id by full name where only one matches; Adam Chapie's position and birthdate; Greg
  McKegg's 2017-18 contract. Each is logged, and the protocol amended before its run.
- **The regression's draft variable** is the former top-10 pick in place of the former top-15 (Backtest_Protocol, 2026-12-18).
- **A traded player's season** stays split by games played, not Game Value (Thomas, 2026-12-21: "Keep games played").

#### Figures in force (the corrected model, 2026-12-23; from the code and `_lockout_corrected`)

| What | Value | Where |
|---|---|---|
| Skater line, term-in (`XNPV1_RATE`, re-locked 2026-12-23) | alpha -0.0042814257; beta 0.0174410994; defence +0.0040337623; gamma_term 0.0089007667; n 2,336 | `skater_forward_projection.py` |
| At the 2025-26 cap | $1.666M per forecast win (forwards), $2.051M (defence), +$0.850M a season per year of term | same |
| Goaltender line (`GOALIE_RATE`, re-locked 2026-12-23, pull 60%) | alpha -0.0259379714; beta 0.0188725795; gamma_term 0.0079997357 | `contract_npv.py` |
| Star value | $17.10M (17.0955), 17.90% of the 2025-26 cap | `pick_curve.py` v1.12 |
| Back-test, declared window | 567 trades; slope 0.750 [0.550, 0.900], R-squared 0.313; favoured club ahead 56.9% [52.8, 61.0], p = 0.003; picks -$0.155M an asset [-0.295, -0.010] | `numbers.json` |
| Fully realized trades | 200; slope 0.531 [-0.020, 1.016] | same |
| The regression (2026-12-23) | 560 trades; R-squared 0.420 trade day, 0.161 realized, 0.159 on seasons played | same |
| Contract price regression | value 0.393 [-0.007, 0.747], p = 0.053; cap cost -0.369, p = 0.025; first stage 0.477, t = 21.6; 888 club sides | same |
| Discount and cap growth | 3% each | D11, D17 |
| NOT READ since the 2026-12-18 re-run | the traded assets' totals (were 1,645 at -$264.74M; 3,234 at -$472.09M) and the all-trades back-test (was 927 trades, slope 0.633, favoured 60.7%): on the laptop only | `trade_asset_values.csv`, `_extended_run/` |

#### Data and scripts (2026-12-23)

**Source data (`10_SOURCE/`).** As 2026-11-24, plus the NHL's draft records for the picks selected after the ledger's archive.

**Live code (`20_CODE/`, 62 scripts).** New since 2026-11-24: `findings_refresh.py` v1.2, the 24 steps behind the Findings
figures in one command (`--from N` resumes, `--list` prints them). Changed: `backtest.py` v1.10, `traded_pick_values.py` v1.3,
`traded_player_values.py` v1.7, `contracts_2017.py` v1.3, `page_2017_values.py` v1.10, `rights_values.py` v1.7,
`clause_fill.py` v1.1, `stata_export_findings.py` v1.5.

**Findings and checks (`25_TESTS/`).** `one_regression.py` v2.5, `one_regression_replication.py` v1.3, `facts_fill.py` v1.3,
`clause_disguise.py` v1.2, `groups_any.py` v1.6, `trend_both.py` v1.2, `backtest_cuts.py` v1.7, `who_overpaid.py` v1.1,
`who_overpaid_checks.py` v1.3, `played_out_trades.py` v1.0, `defence_checks.py` v1.1, `findings_numbers.py` v1.5. Sizing only,
no model change: `arb_ahl_sizing.py` v1.0.

**The documents.** Builders `findings_doc.js` v6.18, `pick_doc.js` v1.53, `prospect_doc.js` v1.35, `player_doc.js` v1.7,
`companion_doc.js` v1.1, `thesis_doc.js` v1.0; `doc_check.py` v1.3 runs on the builds; `reviewer_copy_port.py` carries agreed
changes into a commented copy. Karl's number questions on Valuing Players: `40_DOCS/Stata_Karl_Comments.md`.

**Which machine has what.** The laptop (`thoma`) has `_extended_run/` and every current run, so regressions are re-run there.
Its live outputs are the old model until it pulls and re-runs (WORK_QUEUE 4a).
This desktop has the corrected model's outputs in `30_OUTPUT/_lockout_corrected`; its live `30_OUTPUT` is the old model and older, and `findings_doc.js` cannot build here until the
`fflate` module is added to `C:/Users/Thomas/node_docx`.

### The sections as of the 2026-11-24 refresh (Findings row and script versions updated to 2026-12-23), superseded 2026-12-23

#### Current state (refresh 2026-11-24)

Written from the code that runs (versions as each script prints them), the runs of 2026-11-17 to 2026-11-24 and the
session logs 2026-11-17 to 2026-11-24. The sections as they stood at the 2026-11-15 refresh are in History, as written.
The model is built; the work now is the write-up for Karl (deadline end of December; WORK_QUEUE's top block).

| Pillar | State | Code |
|---|---|---|
| Skater contracts | Unchanged since the 2026-10-21 re-lock (xNPV 1, D33; the term left at the valuation date) | `skater_forecast.py` v2.4, `participation_model.py` v2.0, `skater_forward_projection.py`, `rfa_terminal_value.py` v2.9, `contract_npv.py` v3.4 |
| Goalie contracts | Unchanged since 2026-10-21. Priced on their own chance of playing, fitted on seasons before each valuation; the goalie exit-risk table (2018-2024) is built but prices nothing (checked 2026-11-25), so the look-ahead recorded on 2026-11-24 does not exist | `contract_npv.py` v3.4, `goalie_value_engine.py` |
| Draft picks | Unchanged since 2026-11-11 | `pick_curve.py` v1.12, `traded_pick_values.py` v1.2 |
| Prospects | Unchanged since 2026-10-24. Its defenceman guard runs again (2026-11-24): the finished tests it reads were rebuilt on today's model | `prospect_values.py` v1.13 |
| Trades | Unchanged since 2026-11-11 (two ledgers); clause records filled from CapWages where PuckPedia has none (2026-11-19) | `trade_ledger_extend.py` v1.0, `trade_refresh.py` v1.1, `clause_fill.py` v1.0 |
| Back-test | Re-run 2026-11-19 (v1.8: the clause fill; sellers for just picks and prospects); headline figures unchanged. A stop-at-flip switch added 2026-11-24 (v1.9, a sensitivity) | `backtest.py` v1.9, `trade_sides.py` v1.0 |
| Findings | `40_DOCS/Findings.docx`, signed off by Thomas 2026-12-23, `findings_doc.js` v6.16: one regression on the 560 two-club trades of the declared window (567 with the 7 three-club trades), the main player rule, robust standard errors; four findings (a contract clause, aged 28 to 31, a defenceman, a former top-10 pick); the trades after March 2022; the contract price regression | `25_TESTS/one_regression.py` v2.5, `facts_fill.py` v1.3, `findings_numbers.py` v1.5 |
| Stata | Pillar exports rebuilt 2026-11-24 with all 24 checks against the documents' recorded figures passing; the findings export (2026-11-21) separate. Thomas has run some of the commands, not all | `stata_refresh.py` v1.2, `stata_export_findings.py` v1.2 |

**The findings (the document; sessions 2026-11-17 to 2026-11-21).**
- Section 2 (declared window, 563 trades): the slope of outcome on the models' verdict 0.749 [0.553, 0.901]; favoured club
  ahead 57.1%; picks delivered $0.188M less than forecast each [-0.330, -0.041]. All trades to 2026-03-13: slope 0.633.
- Section 3 (the 556 two-team trades of 2017-22, 23 variables, both rules; a finding = trade-day grade and realized WAR
  both p < 0.05, the same sign; `one_regression.csv`), $M a club, trade-day then realized: a player with a no-trade or
  no-move clause (main player rule -1.62, -2.58; any player rule -1.74, -2.72); aged 28 to 31 (main player rule -1.12,
  -1.68); a defenceman (main player rule -0.66, -1.42). Not findings: the former top-15 pick, goalies, 32 and over, and the
  rest. Karl at the 2026-11-23 meeting: no change asked.
- Section 4 (all trades, trade-day price): the price follows about 40 cents per $1 of contract value (two-stage, seasons
  played as the instrument, 0.39 [0.00, 0.75]); cap dumps attach $0.083M of futures per $1M cleared.
- Checks beside it, report only: Game Value and played-out trades (in the document); the cap hit held and adjusted
  p-values (`findings_checks.py`); after 2022 (`one_regression_replication.py`: age 28 to 31 in full, the clause on trade
  day, the defenceman not); realized value stopped at a second trade (`flip_stop_check.py`, 2026-11-24: every finding
  holds; not in the write-up, Thomas); 21.9% of players in two or more of the 556 trades (`repeat_traded_players.py`).
- Exploratory, to go in the findings as such (Thomas, 2026-11-24: "As exploratory"): the former top-10 pick in place of the
  top-15 (`top10_swap.py`): main player rule trade-day -2.03 (p = 0.018), realized -2.43 (0.013); any player rule -2.04
  (0.013), -2.30 (0.017); Game Value not met (0.070, 0.075). After 2022 (`top10_replication.py`): realized value only
  (-1.67, p = 0.033; -1.53, 0.043; trade-day p 0.100, 0.119).

**The write-up (decided 2026-11-24).** Four chunks for Karl, each about half an hour's reading: the player model, the pick
model, the prospect model (from "Valuing Players, Draft Picks, and Prospects", finished and split), then the findings
(`Findings.docx`, split); a new flow diagram; a figures and regressions document beside each; a sparse codebook for each
document, the CSVs checked; dollar figures as a share of the cap. The limitations for the final paper are collected in
WORK_QUEUE item 8.

#### Model as built (2026-11-24)

As in the 2026-11-15 section (History), with these changes since:
- **Clause records.** A main player with no PuckPedia clause record is filled from his CapWages page (`clause_fill.py`
  v1.0, 2026-11-19); 6 NHL players remain unknown (clause_fill_log.txt) and count as no clause.
- **The back-test's groups.** The seller group is a club that sold a player for just picks and prospects (v1.8).
- **Stop at the flip (sensitivity).** With `XNPV_STOP_AT_FLIP=1`, `backtest.py` v1.9 holds an asset its acquirer traded on
  later only to that trade and credits the model's trade-day value of it there; outputs `_flipstop`. Unset, nothing
  changes. Protocol, "Realized value stopped when the club trades the asset on".
- **The findings regression.** One regression of the first club's value on the two clubs' differences in 23
  characteristics and types of trade, no constant, one row a trade, robust (HC1) standard errors (`one_regression.py`
  v2.4); missing player facts filled by declared rules (`facts_fill.py` v1.2).
- **One WAR row moved to its player (2026-11-24, Thomas: "Fix it").** `war_rows.py` gives the b.1988 Erik Gustafsson's
  2013-14 PHI season back to him in every WAR reader that keeps the two apart. The price line refits within its lock's
  tolerance (2.4e-06), so the lock is kept (Thomas: "Keep the lock"); the star value 18.288394 -> 18.288385; no finding
  moves (Section 3: largest estimate change $0.0011M, no p-value crosses 0.05).

#### Figures in force (read from the code and the runs of 2026-11-19 to 2026-11-24)

| What | Value | Where |
|---|---|---|
| Skater line, term-in (`XNPV1_RATE`, locked 2026-10-21) | alpha -0.0043092485; beta 0.0175092736; defence +0.0040764912; gamma_term 0.0089103033; n 2,336 | `skater_forward_projection.py` |
| At the 2025-26 cap | $1.672M per forecast win (forwards), $2.061M (defence), +$0.851M a season per year of term | same |
| Goaltender line (`GOALIE_RATE`, locked 2026-10-21) | alpha -0.0317074413; beta 0.0213830910; gamma_term 0.0081170278 | `contract_npv.py` |
| Star value | $18.29M (18.2884, robust se 1.74) | `pick_curve.py` v1.12 |
| Traded assets, declared window | 1,645 valued: $-264.74M at the 2025-26 cap | `trade_asset_values.py` |
| Traded assets, all trades to 2026-03-13 | 3,234 valued: $-472.09M | `_extended_run/trade_asset_values.csv` |
| Back-test, declared window (v1.8, 2026-11-19) | 563 complete trades of 567; slope 0.749 [0.553, 0.901]; correlation 0.556; favoured club ahead 57.1% [53.3, 61.1]; picks -$0.188M an asset [-0.330, -0.041] | `backtest_log.txt` |
| Back-test, all trades (v1.8) | 927 complete trades of 1,085; slope 0.633 [0.463, 0.782]; favoured club 60.7% | `_extended_run/backtest_log.txt` |
| Section 3's findings | as in Current state; 556 trades | `one_regression.csv` |
| Price response (Section 4) | 0.39 [0.00, 0.75] per $1 (two-stage, seasons played); first stage +0.47 per $1, t = 21.3 | `who_overpaid_checks_log.txt` |
| Discount and cap growth | 3% each | D11, D17 |

#### Data and scripts (2026-11-24)

**Source data (`10_SOURCE/`).** As 2026-11-15, plus CapWages contract pages read for clause records (`clause_fill.py`).
The retention rule's change took effect September 16, 2026 (Thomas), after the ledger's last trade.

**Live code (`20_CODE/`, 60 scripts).** As 2026-11-15, with: `backtest.py` v1.9 (the clause fill, the seller group, the
stop-at-flip switch); `clause_fill.py` v1.0 (new); `stata_export_findings.py` v1.2 (new 2026-11-19: `findings_data.csv`,
`findings_walkthrough.do`, guide `40_DOCS/Stata_Findings_Codebook.md`).

**Findings and checks (`25_TESTS/`).** `one_regression.py` v2.5, `facts_fill.py` v1.3, `clause_disguise.py` v1.2,
`findings_checks.py` v1.1, `one_regression_replication.py` v1.1, `one_row_pcheck.py`, `who_overpaid_checks.py` v1.3,
`defence_gap_split.py` v1.0, `findings_doc.js` v6.16 (writes `40_DOCS/Findings.docx`); 2026-11-23/24:
`repeat_traded_players.py` v1.0, `flip_stop_check.py` v1.0, `top10_swap.py` v1.0, `top10_replication.py` v1.0. Rebuilt on
today's model (2026-11-24): `prospect_age_form_look.py` v1.2, `prospect_pooled_terms_look.py` v1.1, `defence_terms_look.py`
v1.1, `prospect_age_discount_look.py` v1.2; the documents' `numbers.json` (`model_doc_figures.py`, `prospect_doc_figures.py`).

**Run folders (`30_OUTPUT/`).** `_extended_run/` (with the `_flipstop` files) and `_original_term_run/`; `_before_switch/`, the
set-aside number files and the week's console logs moved to `90_ARCHIVE/2026-11-24/30_OUTPUT_scratch/` (2026-11-24). The documents' number files
now hold today's figures, a fourth digit off the documents Karl was sent.

**Pending data items.** None for the write-up; the PuckPedia export refresh is closed (the model is frozen for the
write-up, 2026-11-24).

### The sections as of the 2026-11-15 refresh, superseded 2026-11-24

#### Current state (refresh 2026-11-15)

Written from the code that runs (versions as each script prints them) and the session logs 2026-10-23 to 2026-11-15.
The sections as they stood at the 2026-10-22 refresh are in History, as written.

| Pillar | State | Code |
|---|---|---|
| Skater contracts | xNPV 1 (D33); unchanged since the 2026-10-21 re-lock. A contract season is priced on the term LEFT at the valuation date (directive 4; kept, Thomas 2026-11-15, after the term-as-quality test); an original-term switch exists for the sensitivity only | `skater_forecast.py` v2.4, `participation_model.py` v2.0, `skater_forward_projection.py` (`TERM_BASIS`, off), `rfa_terminal_value.py` v2.9, `contract_npv.py` v3.4 |
| Goalie contracts | Unchanged since 2026-10-21 | `contract_npv.py` v3.4, `goalie_value_engine.py`, `goalie_birthdates.py` v1.0 |
| Draft picks | The rights rule reads the trade ledger carried to 2026 (2026-11-11, Thomas: "Yes, switch"): one fitted player moved, the star value $18.288594M -> $18.288394M | `pick_curve.py` v1.12, `traded_pick_values.py` v1.2 |
| Prospects | Unchanged since 2026-10-24 (defenceman x production). The guard against the defenceman test's coefficients does not run (its reference predates pick_curve v1.12; left for now, Thomas 2026-11-11) | `prospect_values.py` v1.13 |
| Trades | Two ledgers. `trades.db` (CapFriendly, to 2022-03-28) for the declared window; `trades_extended.db` (that plus 518 PuckPedia trades to 2026-03-13, validated on 2019-22: 844 of 855 matched assets equal to $1,000) for the extended run | `trade_ledger_extend.py` v1.0, `trade_page.ledger_path()`, `trade_refresh.py` v1.1 (18 steps) |
| Back-test | Run on the protocol, the declared window 2017-07-01 to 2022-03-28 (confirmatory) and all trades to 2026-03-13 (extended); the exploratory cuts, the joint regression, the original-term and seasons-played sensitivities, all declared before they were computed | `backtest.py` v1.7, `trade_sides.py` v1.0; `25_TESTS/backtest_cuts.py` v1.5, `backtest_cuts_more.py` v1.3, `joint_regression.py` v1.2, `contract_value_by_age.py` v1.1, `term_quality_test.py` v1.1 |
| Stata | Refreshed 2026-11-11 on the switched pick curve; its check against the documents' recorded figures does not run (their `numbers.json` set aside); commands untested in Stata | `stata_refresh.py` v1.2 |

**The back-test's findings (2026-11-11 to 2026-11-15; sessions 2026-11-11, 2026-11-12, 2026-11-15).**
- Headline (declared window, after pick_curve v1.12): slope of outcome on the models' verdict 0.749 [0.553, 0.901];
  favoured club ahead 57.1%; picks delivered $0.188M less than forecast each [-0.330, -0.041]; players and prospects not
  distinguishable from their forecast. All trades: slope 0.633 [0.463, 0.782], favoured club 60.7%.
- Outcome findings that survive the other characteristics (`joint_regression.py`, 913 two-team trades) AND the seasons
  played alone, on WAR and Game Value: the club acquiring a main player aged 28 to 31 (-$1.12M a side on WAR; -$1.03M on
  the seasons played), one with a no-trade or no-move clause (-$1.48M; -$1.41M), a defenceman (-$0.82M; -$0.70M; Game
  Value is weak for defencemen; `defence_checks.py`, 2026-11-15: traded defencemen delivered their forecast by games, ice
  time and every part of WAR, so the result is the price, not the measure). Typical deal: a clause veteran aged 28 to 31 for
  picks, the buyer -$3.07M on WAR. With the price held (`groups_clustered.py`), no group comes out beyond what its price
  predicts in the declared window: the outcomes bear out the models' prices.
- Pricing findings (the price differs from the models' value; the outcome difference does not survive the others):
  picks and prospects for players (+$0.89M a side priced), taking a contract to clear cap (-$3.50M; cap space costs
  $0.096M of futures per $1M cleared), one asset for two or more (-$0.66M), a new general manager selling his
  predecessor's contracts (+$1.05M, all trades only).
- Absorbed by the others: the deadline buyer and the retaining club (the player taken and the picks given carry them).
- The findings document (2026-11-19, `findings_doc.js` v3.3; one regression in place of two, Thomas: "Yes, rewrite"):
  every result on the declared window, both rules (main player, any player received); player characteristics and types
  of trade in one regression on all 556 two-team trades (`one_regression.py` v2.0, v3.4 of the document). Findings: a
  player with a no-trade or no-move clause under both rules; aged 28 to 31 and a defenceman under the main player rule
  (v2.2, a goalie indicator beside the defenceman one). The clause's trade-day overpay is mostly its cap hit
  (clause_disguise.py); its realized loss is not. The former top-15 pick and goalies are not findings. The price follows about 40 cents
  per $1 of contract value (all trades, corrected on the seasons played, 0.39 [0.00, 0.75]).
  v3.8 (2026-11-19): clauses filled from CapWages (clause_fill.py), sellers for just picks and prospects, the
  regression two rows a trade clustered by trade; the same three findings, the clause now significant in every test
  under both rules.
  v3.14 (2026-11-21, Thomas: "Yes, switch"): the regression back to one row a trade with robust standard errors
  (one_regression.py v2.4); coefficients unchanged, standard errors 1.0% to 1.6% larger, no finding changes
  (one_row_pcheck.py); the goalie's realized-WAR p 0.049 to 0.052. Thomas's saved edits of the same day carried.
  DONE 2026-11-19 (Thomas, after speaking with Karl: "He agreed with the model and findings methods as is currently
  written in the documents ... He said not to worry about adjustments"; "the model findings are done as is per the
  documents methods"): the findings document v3.5 is the findings; no adjusted p-values. Every figure in it checked
  against the outputs the same day (sessions/2026-11-19.md). Report-only checks beside it, not in the document:
  findings_checks.py (the cap hit held; adjusted p-values), one_regression_replication.py (after 2022: age 28 to 31
  replicates, the clause on trade day, the defenceman not).
- Not findings: rentals as such, RFA control years, learning over time (-$0.02M a season), late picks (they return
  nothing, priced at nothing), offer sheets (a what-if: positive mostly below the compensation line; 18 of 146 where a
  first-round pick is owed).
- The level of traded players' values is set by the remaining-term rule (STANDING_FLAGS, closed 2026-11-15): the
  original-term run moves traded players' forecast from -$1,028.5M to -$108.1M and leaves 5 of 30 outcome rows
  significant on WAR; longer contracts out-perform their forecast by 9% to 20% of the term premium only.

#### Model as built (2026-11-15)

As in the 2026-10-22 section (History), with these changes since:
- **Term.** Every contract season is priced on the term left at the valuation date (unchanged, now decided). With
  `XNPV_TERM_BASIS=original` each is priced on its contract's signed length (`skater_forward_projection.signed_term`), in
  the skater and goaltender valuations, the 2017 page and the back-test's outcome; a sensitivity only, never set for a
  run into `30_OUTPUT` or `_extended_run`. Unset, every value is reproduced exactly (checked on 3,238 assets).
- **Pick curve.** The rule for rights that lapsed reads `30_OUTPUT/trades_extended.db` (`pick_curve.py` v1.12), so
  `trade_refresh.py` builds that ledger first.
- **Trade ledger.** `trade_ledger_extend.py`'s ten rules (its docstring): non-trades and voided trades left out; the
  cap hit net of retention; retained salary from the export's cumulative figure less earlier rows; a minor-leaguer is a
  player with no NHL game in the 365 days before the trade; signing rights a $0 cap hit; selection numbers only for drafts
  held by May 2026.

#### Figures in force (read from the code and the runs of 2026-11-11 to 2026-11-15)

| What | Value | Where |
|---|---|---|
| Skater line, term-in (`XNPV1_RATE`, locked 2026-10-21) | alpha -0.0043092485; beta 0.0175092736; defence +0.0040764912; gamma_term 0.0089103033; n 2,336 | `skater_forward_projection.py` |
| At the 2025-26 cap | $1.672M per forecast win (forwards), $2.061M (defence), +$0.851M a season per year of term | same |
| Goaltender line (`GOALIE_RATE`, locked 2026-10-21) | alpha -0.0317074413; beta 0.0213830910; gamma_term 0.0081170278 | `contract_npv.py` |
| Star value | $18.29M (18.288394, se 1.74); without 2015-2016 $15.99M (2026-11-11) | `pick_curve.py` v1.12 |
| Traded picks (634, declared window) | $407.11M; sensitivity $355.89M | `traded_pick_values.py` |
| Traded prospects (declared window) | 271 valued, $83.34M at the 2025-26 cap | `prospect_values.py` |
| Traded assets, declared window | 1,645 valued: $-264.74M at the 2025-26 cap | `trade_asset_values.py` |
| Traded assets, all trades to 2026-03-13 | 3,234 valued: $-472.09M | `_extended_run/trade_asset_values.csv` |
| Back-test, declared window (2026-11-11) | slope 0.749 [0.553, 0.901]; correlation 0.556; favoured club ahead 57.1%; picks -$0.188M an asset [-0.330, -0.041]; Game Value verdicts 11 / 7 / 2 / 1 | `backtest.py` v1.7 |
| Back-test, all trades (2026-11-11) | 927 complete trades of 1,085; slope 0.633 [0.463, 0.782]; favoured club 60.7%; picks -$0.233M | `_extended_run/backtest_log.txt` |
| Term premium explained by out-performance | 9% to 20% (+$0.076M to +$0.174M a season per year of term) | `term_quality_test.py` v1.1 |
| Offer-sheet thresholds 2018-2025 | as printed (Thomas's table, 2026-11-12) | `backtest_cuts_more.OFFER_BOUNDS` |
| Discount and cap growth | 3% each | D11, D17 |

#### Data and scripts (2026-11-15)

**Source data (`10_SOURCE/`, never written by code).** As 2026-10-22, plus: the PuckPedia trades export is now read
(`trade_ledger_extend.py`; it was identity-only before). Hand tables held in code with their sources: general managers'
tenures (each club's Wikipedia list, read 2026-11-12, `backtest_cuts_more.GM_TENURES`); offer-sheet thresholds
(`OFFER_BOUNDS`).

**Live code (`20_CODE/`, 58 scripts).** As 2026-10-22, with: `trade_ledger_extend.py` v1.0 (new); `trade_refresh.py`
v1.1 (18 steps; the ledger before the pick curve; `goalie_birthdates.csv` copied into a test folder); `pick_curve.py`
v1.12; `trade_page.py` (`ledger_path()`); `trade_sides.py`, `trade_asset_values.py`, `prospect_values.py`,
`traded_pick_values.py` read the ledger `XNPV_TRADES_DB` names; `skater_forward_projection.py`, `contract_npv.py`,
`page_2017_values.py`, `backtest.py` carry the term switch; `prospect_values.py` (eleven reviewed spellings; the
defenceman guard says when it does not run); the Stata chain (`stata_refresh.py` v1.2, `stata_export*.py`,
`stata_expected.py`, `stata_walkthrough_template.do`, 2026-11-08/09).

**Back-test analyses (`25_TESTS/`).** `backtest_cuts.py` v1.5 (`XNPV_CUTS_SCOPE`, `XNPV_OUTCOME_PART`),
`backtest_cuts_more.py` v1.3 (top picks held, cap pressure, offer sheets, general managers), `joint_regression.py` v1.2,
`contract_value_by_age.py` v1.1, `term_quality_test.py` v1.1, `trade_ledger_reconcile.py` v1.1.

**Run folders (`30_OUTPUT/`).** The live files (declared window); `_extended_run/` (all trades); `_original_term_run/`
(the term sensitivity); `_before_switch/` (the 2026-10-24 results and three set-aside reference files).

**Pending data items.** The PuckPedia export refresh (May 2026); the mid-season allocation application (Phase 4a-ii,
dated 2026-07: ask whether it still applies).

### The sections as of the 2026-10-22 refresh, superseded 2026-11-15

#### Current state (refresh 2026-10-22)

Written from the code that runs (versions as each script prints them) and the session logs 2026-10-14 to 2026-10-21.
The sections as they stood at the 2026-10-14 refresh (figures of 2026-10-20) are in History, as written.

| Pillar | State | Code |
|---|---|---|
| Skater contracts | Priced on xNPV 1 (D33); the forecast audit's decisions built 2026-10-21 (Thomas's round-2 notes); the price line re-locked on that forecast 2026-10-21 | `skater_forecast.py` v2.4, `participation_model.py` v2.0, `skater_forward_projection.py` v2.2, `rfa_terminal_value.py` v2.9, `contract_npv.py` v3.4 |
| Goalie contracts | Rebuilt 2026-10-21 (goalie review): an age term in the forecast, a chance of playing by season ahead, the goaltender's own locked price line with term; the two Matt Murrays kept apart | `contract_npv.py` v3.4 (GoalieProjector, GOALIE_RATE), `goalie_value_engine.py` v2.0, `goalie_birthdates.py` v1.0 |
| Draft picks | Pick curve on the skater and goaltender lines at one year of term; no intercept, no draft-year terms (2026-10-16) | `draft_pick_linkage.py` v1.3, `elc_signing_dates.py` v1.4, `pick_curve.py` v1.11, `traded_pick_values.py` v1.2 |
| Prospects | Draft position (D+1 to D+3), linear and squared production, the age discount on production (D+1 to D+4), defenceman x production (every season, 2026-10-24); the no-record indicator dropped 2026-10-21; fits inside club control only (v1.11) | `prospect_values.py` v1.13; data `ep_extract.py` v3.5, `ep_nhl_bridge.py` v1.1 |
| Traded assets | Every traded asset valued once, 2017-07-01 to 2022-03-28: players at the trade (contract signed on the trade date left out of value and chance of playing), rights, buried contracts, the 2017 page, retained salary, the season left, LTIR relief | `traded_player_values.py` v1.6, `rights_values.py` v1.6, `buried_contract_values.py` v1.8, `page_2017_values.py` v1.9, `trade_asset_values.py` v1.2, `ltir.py` v1.0 |
| Back-test | Rerun 2026-10-24 on the protocol (`40_DOCS/Backtest_Protocol.md`), after the prospect model's defenceman term: slope of outcome on forecast 0.748 [0.552, 0.901] (0.743 on 2026-10-21); Game Value check 11 hold, 7 not WAR findings, 2 too few trades, 1 not confirmed | `trade_sides.py` v1.0, `backtest.py` v1.7, `25_TESTS/backtest_gv_compare.py` |
| Game-level metric (Game Value) | Built 2026-07-03; the circularity checks and the back-test's Game Value check | game-level chain |

- **Thomas's round-2 notes on "Valuing Players, Draft Picks, and Prospects" (2026-10-21)** drove the week's model work,
  each item decided by him before it was built (MODEL_DIRECTIVES, from "Thomas's second round of notes"): the rule for
  dropping a term not statistically significant (agreed before any result), the forecast audit, the whole-term pricing
  test (not adopted; to be stated as tested), goaltender birthdates from the NHL, the prospect check, the goaltender
  review. The back-test was not consulted for any of them (DECISIONS 2026-10-21d).
- **Dashboard.** `dashboard_refresh.py` v1.3: 12 steps, about 19 minutes. Last full run 2026-10-21 (12 of 12).
- **Trade chain.** `trade_refresh.py` v1.0: 17 steps, about 6 minutes. Last full run 2026-10-21 (17 of 17).
- **Panel.** `contract_npv_panel.py` v1.5: 7,890 contract-pages written, seasons 2018-19 to 2026-27 (2026-10-21).
- **Documents.** Both rebuilt 2026-10-22 on the model as it runs: "Valuing Players, Draft Picks, and Prospects" v4
  (`model_doc.js` v4.1, from his round-2 notes) and "Valuing Prospects" (`prospect_model_doc.js` v3.0), which Thomas
  sends to Karl after the meeting of 2026-10-23.

#### Model as built (2026-10-22)

**Core.** A contract's value is the sum over its seasons k = 0, 1, ... of (chance he plays x value of the season -
cap hit) / 1.03^k, plus the terminal value of his restricted free agent control seasons after it. Value and cost are
in each season's dollars at a cap growing 3% a year, so in cap shares the growth and the discount cancel (D11, D17).

**Skater forecast (xNPV 1, `skater_forecast.py` v2.4).** For each season ahead: WAR per 82 if he plays, the share of
games he plays if he plays, and the chance he plays at all.
1. Start: 65% his own rate per 82 (the three seasons before, weighted 50/30/20, each weight times that season's games,
   10+ game seasons, rescaled over the seasons he has) plus 35% his comparable players' level at the age of his most
   recent counted season (blended with the league level at weight ten), plus the comparables' change to the valuation
   season.
2. Aging: the comparable-player curve (`aging_curve.py`), fitted on seasons before the page; its changes in WAR per 82
   are added to the start. Departed players enter the curve at replacement level for the season they missed.
3. Games share: a straight line per season ahead on the trailing share, seasons since debut, age and age squared
   (centred at `forecast_config.AGE_CENTRE` = 27.22) and the 50/30/20 trailing WAR total; capped at 1, floored at 0. The
   defenceman term was dropped 2026-10-21.
4. Chance of playing (`participation_model.py` v2.0): a logistic regression per season ahead on age (centred at
   27.22), the trailing WAR total, the trailing games share, defenceman, contract status and the before-2018 marker;
   age squared and seasons since debut dropped 2026-10-21. Contract status is read at July 1 for a page, at the
   signing for a contract's own valuation, and before the trade date for a traded player (a contract signed on the
   trade date is left out, `ContractForecaster.signed_between`).
5. Seasons beyond the fitted range continue the league-wide decline measured between the last two fitted seasons.

**Skater price line (`skater_forward_projection.price_constants()`).** A season is worth max(alpha + beta x WAR (+ the
defence addition) + gamma_term x the term left, league minimum) x that season's cap, the floor taken as an expected
value over a spread of WAR_IF_PLAYS_MAE x 1.2533. Fitted on the forecast of the contract's first season dated at its
signing (directives 4 and 5; `xnpv1_price_line.py` v2.3), censored at the league minimum. Pricing on the forecast over
the contract's whole term was tested 2026-10-21 and predicts cap hits worse (`25_TESTS/term_average_price_line.py`).

**Control seasons (`rfa_terminal_value.py` v2.9).** From the contract's end to the UFA year. Each season weighted
P(qualified) x P(plays, given qualified) for his forecast bucket, the chain starting from his chance of playing the
contract's final season. Priced at one year of term. Cost: the qualifying offer until arbitration-eligible (PuckPedia's
flag), then the higher of the qualifying offer and the line's price of his arbitration WAR (the forecast's own start
rebuilt at that season). The walk-away rule ends the terminal value at the first season with negative surplus.

**Goaltenders (`contract_npv.py` v3.4).** Forecast: the 50/30/20 trailing WAR (62.5/37.5 with two seasons, the most
recent alone with one; no games filter), kept 35% and pulled 65% toward 2.19 WAR, plus a straight-line age term (fitted
per page on the forecast's errors, goaltender-seasons of 20+ games before the page) at his age in each season. Chance
of playing: a logistic regression per season ahead on age, the pulled forecast and last season's games share, fitted
per page. Price: `GOALIE_RATE`, fitted on the track-record forecast (without the age term) dated at the signing,
censored, with term (`goalie_value_engine.py` Stage G guards the lock), applied to the forecast with its age term
(Thomas, option 1). Control seasons: one pooled weight a year (0.893 x 0.859 = 0.767). Goaltender birthdates from the
NHL's records (`goalie_birthdates.py`), PuckPedia's after. The goalie exit hazard (`exit_hazard.py`) no longer prices
anything; it is reported.

**Draft picks (`pick_curve.py` v1.11).** A pick is worth the star value times Bacon's probability that its draft
position produces a star. The star value is the slope of each drafted player's surplus (2007-2017 drafts, six deceased
draftees out) on that probability, through zero, no draft-year terms. Each player's surplus runs from the draft to the
end of club control (CBA Group 3): delivered WAR priced on his position's line at one year of term; entry-level
maximum, then the qualifying offer, then the arbitration price once eligible; a season without an NHL game worth and
costing zero; lapsed rights zeroed.

**Traded picks (`traded_pick_values.py` v1.2).** The next draft's pick traded in season: the draft position from the
original team's standings on the trade date; before that season's first game, or a later draft: the round average;
during the draft: the actual position. Conditional picks valued as unconditional.

**Prospects (`prospect_values.py` v1.13).** A prospect is a drafted player the player model does not take yet (skaters:
no 10+ game NHL season in the three before; goaltenders: no NHL game in the six before). One regression with the full
set of interaction terms on the 2007-2017 draftees' prospect-seasons inside club control, outcome the remaining
surplus: draft position's star probability (D+1 to D+3), NHLe production per 82 (50/30/20) and its square (every
season), production x (age - 18) (D+1 to D+4), production x defenceman (every season; added 2026-10-24, Thomas;
Elite Prospects' draft-page position, PuckPedia's for undrafted players). Goaltenders on draft position alone. Undrafted players on NHL contracts
on the same model with the star probability at zero.

#### Figures in force (read from the code and the 2026-10-21 runs)

| What | Value | Where |
|---|---|---|
| Skater line, term-in (`XNPV1_RATE`, re-locked 2026-10-21 on skater_forecast v2.4) | alpha -0.0043092485; beta 0.0175092736 per forecast win; defence +0.0040764912; gamma_term 0.0089103033 a season per year of term; n 2,336 (d9d1d82777bf) | `skater_forward_projection.py` |
| At the 2025-26 cap | $1.672M per forecast win (forwards), $2.061M (defence), +$0.851M a season per year of term | xnpv1_price_line.py v2.3 |
| Skater line, term-free (sensitivity) | 0.0081682729 / 0.0311829464 / +0.0143706284 | same |
| Goaltender line (`GOALIE_RATE`, locked 2026-10-21) | alpha -0.0317074413; beta 0.0213830910 per track-record forecast win; gamma_term 0.0081170278; n 333 (079356e187fe): -$3.03M + $2.042M per WAR + $0.775M per year of term at the 2025-26 cap; term-free -0.0418477388 / 0.0362527068 | `contract_npv.py` |
| Floor spread, WAR_IF_PLAYS_MAE | 0.6766, 0.7545, 0.8023, 0.8494, 0.8765, 0.8975 (seasons 0-5; 2026-10-21) | `skater_forecast.py` |
| Skater qualifying rates by bucket | star 1.000 (10), regular 0.960 (176), fringe 0.780 (904), negative 0.654 (1,180) | xnpv1_price_line.py v2.3 run, 2026-10-21 |
| Goaltender control weight | 0.893 x 0.859 = 0.767 a year (103 decisions) | `contract_npv.py`, each run |
| Star value | $18.29M (se 1.74); without 2015-2016 $15.99M (2026-10-21; was $18.18M on 2026-10-20) | `pick_curve.py` |
| Traded picks (634) | $407.11M; sensitivity $355.9M (2026-10-21) | `traded_pick_values.py` |
| Prospect star value by season | 18.29 / 18.16 / 16.53 / 9.65 / 2.68 (D+1, D+2, D+3, D+4, D+5 on; $M at the 2025-26 cap) | `prospect_values.py` |
| Traded prospects | 196 drafted $71.3M; drafted and undrafted (249) $77.44M (2026-10-21) | `prospect_values.py` |
| Traded assets joined (2017-07-01 to 2022-03-28) | 1,648 assets (927 players, 634 picks) plus retained-salary entries; 1,645 valued; at the 2025-26 cap $-270.64M: players $-755.18M (retained salary $-92.63M among them), picks $407.11M, prospects $77.44M (2026-10-21; was $-216.87M on 2026-10-20) | `trade_asset_values.py` |
| Back-test (2026-10-21) | slope 0.743 [0.542, 0.898]; correlation 0.552; favoured club ahead 57.2%; picks -$0.199M an asset [-0.338, -0.051]; futures-for-players -$0.632M [-1.045, -0.204] | `backtest.py` v1.6 |
| Discount and cap growth | 3% each | D11, D17 |

#### Data and scripts (2026-10-22)

**Source data (`10_SOURCE/`, never written by code).** `WAR.csv` and `Goalies_WAR.csv` (Bacon); the PuckPedia contract
and trades exports (confidential, 2026-05-22); `trades.db` (ends 2022-03-28); `games.csv`; `draft_slot_baseline.csv`;
`nhle_temporal.csv`; `ep_birthdates.csv`; the game-level tables and `nhl_gamelogs.sqlite`; the CapWages cache; the clause
scrape; Spotrac's injured-reserve pages (`ltir/`). Cached pulls in `30_OUTPUT/`: the NHL draft records (`draft_raw/`)
and goaltender bios (`goalie_bios_raw/`, 2026-10-21).

**Live code (`20_CODE/`, 52 scripts).**
- Player chain (`dashboard_refresh.py` v1.3 runs it): `join_clauses_to_spine.py` v2.1, `war_name_crosswalk.py` v1.1,
  `age_join.py`, `elc_signing_dates.py` v1.4, `goalie_birthdates.py` v1.0, `goalie_value_engine.py` v2.0,
  `skater_forward_projection.py` v2.2, `rfa_terminal_value.py` v2.9, `exit_hazard.py` v1.3, `contract_npv.py` v3.4,
  `contract_npv_panel.py` v1.5, then `player_dashboard.py` v1.4.
- xNPV 1 modules: `skater_forecast.py` v2.4, `aging_curve.py`, `participation_model.py` v2.0, `player_season_table.py`
  v1.5, `information_set.py` v1.1, `contract_source.py` v1.4 (one contract-dating rule; `read_goalie_war`),
  `forecast_config.py` v1.0, `forecast_harness.py` v1.4; `xnpv1_price_line.py` v2.3; `skater_value_engine.py` v2.0
  (library).
- Draft, prospect and trade chain (`trade_refresh.py` v1.0 runs it): `draft_pick_linkage.py` v1.3, `pick_curve.py`
  v1.11, `traded_pick_values.py` v1.2, `deceased_draftees.py` v1.0, `prospect_values.py` v1.12, `trade_page.py`,
  `traded_player_values.py` v1.6, `rights_values.py` v1.6, `buried_contract_values.py` v1.8, `contracts_2017.py` v1.1,
  `page_2017_values.py` v1.9, `trade_asset_values.py` v1.2, `ltir.py` v1.0. Prospect data: `ep_extract.py` v3.5,
  `ep_nhl_bridge.py` v1.1.
- Back-test, by hand after the chain: `trade_sides.py` v1.0, `backtest.py` v1.6.
- Game level: `nhl_gamelog_scraper.py` v2.4, `on_ice_reconstruction.py` v1.3, `xg_model.py` v1.0, `score_state.py`
  v1.0, `metric_assembly.py` v1.0, `gv_adjusted_build.py` v1.0.
- Other: `replacement_rebase.py`, `npv_spine_compare.py` v1.0, `capspace_scraper.py`, `capspace_capwages_compare.py`,
  `check.py`.

**Pending data items.** The mid-season allocation application (Phase 4a-ii); `trades.db` ends 2022-03-28; the PuckPedia
export refresh. Goaltender birthdates are complete (2026-10-21).


### The sections as of the 2026-10-14 refresh (figures of 2026-10-20), superseded 2026-10-22

#### Current state (refresh 2026-10-14)

Written from the code that runs (versions as printed by each script) and the session logs 2026-09-28 to
2026-10-14. Dated entries before this refresh are in the History section at the end, as written.

| Pillar | State | Code |
|---|---|---|
| Skater contracts | Built and priced on xNPV 1 (D33); the five player directives built and validated 2026-10-05 | `skater_forecast.py` v2.3, `skater_forward_projection.py` v2.1, `rfa_terminal_value.py` v2.5, `contract_npv.py` v2.7 |
| Goalie contracts | Built; flat projection pulled 65% to the league | `contract_npv.py` goalie branch, `goalie_value_engine.py` v1.3, `exit_hazard.py` v1.3 |
| Draft picks | Pick curve built 2026-10-09; arbitration cost adopted 2026-10-13; CBA signing age and the forecast-consistent arbitration price 2026-10-14 | `draft_pick_linkage.py` v1.1, `elc_signing_dates.py` v1.0, `pick_curve.py` v1.5, `traded_pick_values.py` v1.2 |
| Prospects | Built 2026-10-14: slot, production adjusted to NHL terms (NHLe) and age, with the slot-only version beside (the no-age version dropped 2026-10-15); undrafted players on NHL contracts on the same model with the slot at zero; traded prospects valued; deceased draftees out of every fit | `prospect_values.py` v1.7; data `ep_extract.py` v3.5, `ep_nhl_bridge.py` v1.1 |
| Game-level metric (Game Value) | Built 2026-07-03; used for the circularity checks | game-level chain (below) |
| Back-test | Run 2026-10-20 on the protocol `40_DOCS/Backtest_Protocol.md` (Thomas: outcome realised to 2025-26 plus the 2026-27 page; rule cost; dollar gap per club). Forecast predicts outcome (slope 0.741 with LTIR relief, 2026-10-20e; 0.726 on Game Value); players on target once LTIR is relieved; Game Value check run 2026-10-20f: 9 results hold, 1 not confirmed | `trade_sides.py` v1.0, `backtest.py` v1.5, `ltir.py` v1.0, `25_TESTS/backtest_gv_compare.py` |

- **Validation of the skater forecast.** The 2022-2025 confirmation (2026-10-02) and the revalidation of the built
  forecast (2026-10-05): season-WAR RMSE 0.8932 against xNPV 0's 0.9724, lower squared error in 2,000 of 2,000 player
  resamples. Those seasons were examined by about thirty earlier variants; they are not a sealed holdout.
- **Dashboard.** `Update-Dashboard.cmd` / `dashboard_refresh.py` v1.1: 10 steps, about 11 minutes; the dashboard
  re-prices each page within $1 of the panel or refuses. Last full refresh: 2026-10-18 (the season table's calendar ages; 11 of 11 steps).
- **Panel.** `contract_npv_panel.py` v1.5: 7,817 contract-pages, seasons 2018-19 to 2026-27; headline `npv_total`
  (arbitration cost), `npv_total_qo` (qualifying-offer chain) and the term-free values beside.
- **Built 2026-10-14 (Thomas's decisions):** the 60/40 checks retired (no value moved); drafted players' CBA ages
  read in the year they signed (1,092 of 1,157 who played have a date); the arbitration price consistent with the
  forecast (reading (a)); every performance age on September 15 of the season's starting year (was February 1 of the
  ending year), with the price line and floor spread re-locked on it (Thomas: "lock it").
- **Supervisor documents** in `40_DOCS/Supervisor_Drafts/` are point-in-time snapshots of progress; they are not
  updated as the model changes (Thomas, 2026-10-14).

#### Model as built (2026-10-14)

**Core.** A contract's value is the sum over its seasons k = 0, 1, ... of (chance he plays x value of the season -
cap hit) / 1.03^k, plus the value of his restricted free agent control seasons after it. Value and cost are shares
of each season's cap, which grows 3% a year (D11, D17: one constant for cap growth and discounting).

**Skater forecast (xNPV 1, `skater_forecast.py` v2.2).** For each season ahead it forecasts the WAR per 82 if he
plays, the share of games he plays if he plays, and the chance he plays at all.
1. Start: 65% his own rate per 82 (the three seasons before, weighted 50/30/20, each weight times that season's
   games, 10+ game seasons, rescaled over the seasons he has) plus 35% his comparable players' level at the age of
   his last counted season (blended with the league level at weight ten), plus the curve's change to the valuation
   season.
2. Aging: the comparable-player curve (`aging_curve.py`; level 50/30/20 by age, games-weighted; one yardstick per
   position; ages on September 15 of the season's starting year since 2026-10-14), fitted on seasons before the page; its changes are added to the start. Players who left the league
   enter the curve at replacement level for the seasons they missed.
3. Games share: a fitted line per season ahead on the trailing share, position, experience, age, age squared and
   the 50/30/20 trailing WAR total; capped at 1.0, floored at 0.05.
4. Chance of playing (`participation_model.py` v1.8): reads contract status, with a before/after-2018 marker; read
   at July 1 for a page and at the signing for a contract's own valuation (open decision 2).
5. Seasons beyond the fitted range continue the league-wide decline measured between the last two fitted seasons.

**Skater price line (`skater_forward_projection.price_constants()`).** A season is worth max(alpha + beta x WAR
(+ the defence addition) + gamma_term x remaining term, league minimum) x that season's cap, the floor taken as an
expected value over a spread of WAR_IF_PLAYS_MAE x 1.2533. The line was fitted on xNPV 1's forecast dated at each
contract's signing, with a linear term for contract length (directives 4 and 5; `xnpv1_price_line.py` v2.0).

**Control seasons (`rfa_terminal_value.py` v2.4).** From the contract's end to PuckPedia's UFA year. Each season is
weighted P(qualified) x P(plays, given qualified) for his forecast bucket (the July method, open decision 1), the
chain starting from his chance of playing the contract's final season. Value is priced at one year of term. Cost is
the qualifying offer until he is arbitration-eligible (PuckPedia's flag: 1 = from the first control season, 0 =
from the second); once eligible, the higher of the qualifying offer and the line's price of his arbitration WAR
(adopted 2026-10-13). Since 2026-10-14 that WAR is consistent with the forecast
(`ContractForecaster.arbitration_war`): xNPV 1's own start rebuilt at the control season (games-weighted 50/30/20
rate per 82, 65/35 toward comparable players, plus the curve's change), observed seasons before the page and the
page's forecast after it, times the forecast's games share. The qualifying-offer chain alone is reported beside.

**Goalies (`contract_npv.py`).** A flat projection: the 50/30/20 trailing WAR (62.5/37.5 with two seasons, the
last alone with one), pulled 65% toward the league average, priced on the goalie line recovered from the goalie
spine; survival from the goalie exit hazard (fitted on 2018-2024); control seasons weighted 0.902 x 0.859 = 0.775 a
year; the arbitration rule on the goalie line, its WAR the goalie forecast's construction rebuilt at the season.

**Draft picks (`pick_curve.py` v1.4).** A pick is worth the star value times Bacon's probability that its slot
produces a star (career WAR/82 of 1.8+ forwards, 1.23+ defencemen). The star value is the slope of each drafted
player's surplus (2007-2017 drafts, 2,322 players) on his slot's star probability, through zero, with draft-year
indicators that sum to zero. Each player's surplus runs from the draft to the end of club control under CBA Group 3
(27 by June 30, or seven Accrued Seasons): delivered WAR priced on the contract line at one year of term; entry-level
maximum, then the qualifying offer, then the arbitration price once eligible (CBA 12.1, counted from seasons of 10+
NHL games; the arbitration WAR is the forecast's start at that season, from seasons before it); entry-level length and
arbitration need from his age on September 15 of the year he signed (`elc_signing_dates.csv`; 1,092 of 1,157 who
played; the first NHL season stands in for 65); a season without an NHL game worth and costing zero; lapsed rights zeroed;
goalies pooled.

**Traded picks (`traded_pick_values.py` v1.2).** The next draft's pick traded in season: the slot of the original
team's standings on the trade date. Before that season's first game, or any later draft: the round average. During
the draft: the actual slot. Conditional picks valued as unconditional (back-test work).

**Prospects, step one (`prospect_values.py` v1.0, 2026-10-14; MODEL_DIRECTIVES directive 6).** A prospect is a drafted
player the player model does not take yet (skaters: no 10+ game NHL season in the three before; goalies: no NHL game
in the six before). Value = Bacon's star chance for his slot x a star value for the seasons since his draft, fitted
with the pick curve's regression (through zero) on the 2007-2017 draftees still prospects then, outcome their
remaining surplus; 4+ seasons pooled; zero past club control. His value with his own draft left out is beside it.
**Undrafted (v1.3):** only those on an NHL contract (a cap hit without the AHL flag, or a PuckPedia contract running
on the trade date), valued by the same model with the slot term at zero, seasons counted from the first draft-eligible
year. **Step two and age (v1.2):** skaters' value adds production (Elite Prospects
points x NHLe, per 82 games, 50/30/20 over the three seasons before; curved) and, in seasons 0-3, production discounted
by years past first eligibility (age in the autumn after the draft minus 18, v1.7); the slot only in seasons 0-2;
goalies keep the slot alone. The slot-only value is beside it (the no-age version was dropped 2026-10-15, v1.7). **Deceased draftees (v1.6, 2026-10-15):** the six 2007-2017 draftees who died before reaching the
NHL are left out of every fit (pick curve, star values, production fits; `deceased_draftees.py`). Traded players are matched to drafted players by NHL id from PuckPedia
(trade rows, or a contract with the same cap hit running on the trade date; 684 of 927), else by name (short forms,
initials, Elite Prospects' spelling, a namesake guard); every id-name disagreement is listed and guarded (v1.1).

#### Figures in force (read from the code, 2026-10-20)

| What | Value | Where |
|---|---|---|
| Skater line, term-in (`XNPV1_RATE`, re-locked 2026-10-20 on the contracts dated by `contract_source.contract_terms`) | alpha -0.0043026112; beta 0.0175297693 per forecast win; defence +0.0039447231; gamma_term 0.0089105379 a season per year of term; n 2,336 | `skater_forward_projection.py` |
| At the 2025-26 cap | $1.674M per forecast win (forwards), $2.051M (defence), +$0.851M a season per year of term | xnpv1_price_line.py v2.3 |
| Skater line, term-free (sensitivity) | 0.0081818739 / 0.0312216498 / +0.0140759564 | same |
| Goalie line (re-fitted every run) | 1.371% of the cap + 1.074% per win, 356 contracts (2026-10-20) | `goalie_value_engine.py` |
| Cap hit charged | PuckPedia's; the clause figure on a late signing's later seasons (`model_cap_hit`, 8 contracts; 2026-10-20) | `join_clauses_to_spine.py` |
| Stage 3 line (guards only) | 0.0132478230 / 0.0212322891 / +0.0028702824 | `skater_value_engine.py` |
| Floor spread, WAR_IF_PLAYS_MAE | 0.6767, 0.7545, 0.8026, 0.8499, 0.8770, 0.8981 (seasons 0-5, flat after; 2026-10-14) | `skater_forecast.py` |
| Skater control weights | 100% / 100% / 88.2% / 67.8% by forecast bucket | refresh 2026-10-05 |
| Goalie control weight | 0.893 x 0.859 = 0.767 a year (103 decisions; measured 2026-10-16 on the laptop's inputs, session 2026-10-16c; was 0.902 x 0.859 = 0.775 at the 2026-10-05 refresh, not traced) | `contract_npv.py`, measured each run |
| Star value | $18.18M (se 1.74); without 2015-2016 $15.87M; qualifying-offer chain $32.14M / $28.08M (2026-10-20: contracts dated one way, the price line re-locked; was 18.0975 on 2026-10-19) | `pick_curve.py` |
| Traded picks (634, 2017-07-01 to 2022-03-21) | $404.71M; sensitivity $353.3M (2026-10-20; was $402.86M on 2026-10-19) | `traded_pick_values.py` |
| Prospect star value by seasons since the draft | 18.18/17.94/16.16/9.44/2.59 (2026-10-20; D+1, D+2, D+3, D+4, D+5 on; $M at the 2025-26 cap) | `prospect_values.py` |
| Traded prospects (196 assets, 169 players, 2017-07-01 to 2022-03-28) | $71.2M (draft position, production and age); draft position alone $61.78M (2026-10-20; was $70.57M / $61.19M on 2026-10-19) | `prospect_values.py` |
| Traded prospects, drafted and undrafted (249 assets) | $77.32M (2026-10-20; was $76.58M) | `prospect_values.py` |
| Traded assets joined (`trade_asset_values.csv`, 2017-07-01 to 2022-03-28) | 1,561 assets (927 players, 634 picks) and 87 retained-salary entries; 1,645 valued; at the 2025-26 cap $-216.87M: players $-698.90M (retained salary $-92.63M among them), picks $404.71M, prospects $77.32M (2026-10-20e: LTIR relief for players on LTIR when traded, +$47.28M; 2026-10-20d: "UFA no QO" read only once known, +$10.12M; 2026-10-20c: contracts signed on the trade date left out; was $-357.29M; 3 not valued: Sislo, McKegg, Chapie). Club sides: `trade_sides.csv`, 567 trades, each zero-sum | `trade_asset_values.py`, `trade_sides.py` |
| Discount and cap growth | 3% each | D11, D17 |

#### Data and scripts (2026-10-14)

**Source data (`10_SOURCE/`, never written by code).** `WAR.csv` and `Goalies_WAR.csv` (Bacon); the PuckPedia
player-contract and trades exports (confidential, 2026-05-22; 6,851 contract rows, from 2018-19, with signing dates,
UFA year, arbitration and Group 6 flags); `trades.db`; `games.csv`; `draft_slot_baseline.csv` (Bacon's slot
probabilities); `nhle_temporal.csv`; `ep_birthdates.csv`; the game-level tables and `nhl_gamelogs.sqlite`; the
CapWages cache (1,551 player pages); the clause scrape.

**Live code (`20_CODE/`, 36 scripts).**
- Player chain, in run order: `join_clauses_to_spine.py`, `age_join.py`, `elc_signing_dates.py` v1.0,
  `goalie_value_engine.py` v1.3, `skater_forward_projection.py` v2.1, `rfa_terminal_value.py` v2.5,
  `exit_hazard.py` v1.3, `contract_npv.py` v2.7, `contract_npv_panel.py` v1.5; `dashboard_refresh.py` v1.2 runs them
  and builds `player_dashboard.py` v1.3. `skater_value_engine.py` v2.0 is a library (helpers and the Stage 3
  constants) since the 60/40 checks were retired.
- xNPV 1 modules: `skater_forecast.py` v2.3, `aging_curve.py`, `participation_model.py` v1.8,
  `player_season_table.py` v1.5, `information_set.py` v1.1, `contract_source.py` v1.0, `forecast_config.py` v1.0,
  `forecast_harness.py` v1.4; `xnpv1_price_line.py` v2.1 (the line and its reproduction guard).
- Draft: `draft_pick_linkage.py` v1.2, `elc_signing_dates.py` v1.3, `pick_curve.py` v1.9, `traded_pick_values.py` v1.2.
- Prospects: `prospect_values.py` v1.11 (slot, production, age; undrafted). Prospect data: `ep_extract.py` v3.5, `ep_nhl_bridge.py` v1.1.
- Traded assets (2026-10-14 to 2026-10-18): `trade_page.py`, `traded_player_values.py` v1.1, `rights_values.py` v1.2,
  `buried_contract_values.py` v1.3, `contracts_2017.py` v1.1, `page_2017_values.py` v1.2, and the join
  `trade_asset_values.py` v1.0 (every traded asset once, both caps). The back-test (2026-10-20): `trade_sides.py` v1.0 (each
  club's side of each trade) and `backtest.py` v1.2 (outcomes and the declared tests), run by hand after the chain. `trade_refresh.py` v1.0 (2026-10-18) runs the
  draft, prospect and trade chain in order, from `draft_pick_linkage.py` to the join, with the five `25_TESTS/`
  checks the scripts guard against; a step passes only on exit 0, no guard-failure line, its version line, and its
  outputs rewritten. Run `dashboard_refresh.py` first when the contract side changed.
- Game level: `nhl_gamelog_scraper.py` v2.4, `on_ice_reconstruction.py` v1.3, `xg_model.py` v1.0,
  `score_state.py` v1.0, `metric_assembly.py` v1.0, `gv_adjusted_build.py` v1.0.
- Other: `replacement_rebase.py`, `npv_spine_compare.py`, `capspace_scraper.py`, `capspace_capwages_compare.py`,
  `check.py`.

**Pending data items.** Goalie birthdates for pre-2018 retirees (96 of 98 found in the NHL stats API, not wired);
the mid-season allocation application (Phase 4a-ii); `trades.db` ends 2022-03-21; the PuckPedia export refresh.


### Superseded by the sections above on 2026-10-14

### Dated entries, newest first (to 2026-10-14)


**Work queue audited; checks before the prospect model, 2026-10-14.** The live list is the top section of
`WORK_QUEUE.md`. Done: the draft-class overlap check (no traded pick is for a draft in the star value's fit),
the Elite Prospects bridge's two id exceptions (`ep_nhl_bridge.py` v1.1), the age and season-weighting audits
(`40_DOCS/Age_and_Weighting_Audit.md`), and a short note for the 2026-10-15 meeting. Next: the prospect model,
simplest version first. This file was refreshed the same day (v3.4).

**Arbitration cost adopted for RFA control years, picks and players, 2026-10-13.** After the supervisor meeting
(build and compare) Thomas adopted it: once a player is eligible for salary arbitration, a control season costs the
higher of the qualifying offer and the xNPV 1 line's price of his 50/30/20 trailing WAR (`MODEL_DIRECTIVES.md`
directive 6, meeting 2026-10-13). Players' eligibility from PuckPedia's flag; drafted players' from the CBA 12.1(a)
count. The pick star value is 13.42 (11.13 without 2015-2016; the chain's 31.66 beside it); traded picks $298.8M.
Contract values carry the chain beside the headline (`npv_total_qo`). `Valuing Draft Picks.docx` predates it.

**Draft and prospect restart begun, 2026-10-09.** Agreed with the supervisor and decided by Thomas the same
day (`MODEL_DIRECTIVES.md` directive 6): one regression of each drafted player's priced dollars on draft
slot, with draft-year indicators; a window to the end of the qualifying-offer chain; entry-level seasons
priced as one-year deals; picks a year or more ahead at the round's average; top picks examined
separately. The old draft models and plans are archived in `90_ARCHIVE/2026-10-09/`. Later the same day the curve
was settled (a pick = a scale x Bacon's star chance; the scale knowable at each trade season, pooled as the
sensitivity) and built: `20_CODE/pick_curve.py`, `20_CODE/traded_pick_values.py`. Prospects not started.
On review the same day Thomas replaced the trade-season scale with one star value for every draft (31.66; 27.58
without 2015-2016 as the sensitivity). Documented in `40_DOCS/Supervisor_Drafts/Valuing Draft Picks.docx` (Thomas's
final). Next: the prospect model, with its own document.

**Plan of record steps 1-6 done on `claude/amazing-einstein-tk4b08`, 2026-10-05.** Directives 1-5 and
open decisions 1-2 are built and validated on the laptop (the dashboard refresh passed at `dca0831`):
the directed forecast (`skater_forecast.py` v2.2), the term-in price line re-locked on signing-dated
forecasts, control years weighted by P(qualified) x P(plays | qualified), first seasons dated at the
signing. The production and pricing documents in `40_DOCS/Supervisor_Drafts/` describe it. Not yet on
`main`. See `MODEL_DIRECTIVES.md`.

**Step 7 done, 2026-10-05.** Investigation F closed; the price-line specification tests kept the locked
line (straight line, stable, one line for RFA and UFA, flat length premium), so the values stand. The
built forecast, scored once on 2022-2025 (a second use of those seasons), is confirmed against xNPV 0
(RMSE 0.8932 against 0.9724, 2,000 of 2,000).

**Step 8 done, 2026-10-05: the plan of record is complete.** A delivered win is priced on the contract
line (`XNPV1_RATE`), for players and drafted picks on both sides of every trade. Next: the draft and
prospect restart with the supervisor (directive 6).

**Model directives ledger; draft and prospect restart, 2026-10-04.** `00_STATE/MODEL_DIRECTIVES.md` holds
Thomas's five player-model directives (not yet in code) and six investigate items. All draft and prospect
modelling decisions are retired (D22-D27, D29-D32); those models restart from scratch with the supervisor,
keeping the data. The ledger's plan of record sets the order: forecast directives on a branch, then
investigations A-E and two open decisions, then one price-line re-fit, then checks.

**Supervisor documents rewritten for xNPV 1, 2026-10-04.**
- The four documents in `40_DOCS/Supervisor_Drafts/` describe xNPV 1 from its code, with the 2024
  page's fitted tables and a worked contract (Marchessault 2024). xNPV 0 versions archived.
- Found while writing (STANDING_FLAGS 2026-10-04): late-signed contracts read their chance of playing
  without themselves (+$622M if signing-dated, a decision owed); D33's start description corrected;
  the 55/45 aging blend has no effect on xNPV 1.

**xNPV 0 removal verified on the real spine; migration closed, 2026-10-03.**
- The laptop check passed: all 3,149 contracts are identical to the dollar before and after.
- Archive copies are written and the rebuild outputs moved.
- The dashboard refresh ran clean on the new code (Thomas, 2026-10-03), the projection and
  terminal-value batteries included. The xNPV 1 migration is complete.
- The scripts inventory below is reconciled to the v2.0 files.

**xNPV 0 archived; xNPV 1 is the only skater model, 2026-10-02k.**
- **Accepted:** Thomas accepted the switch comparison; the defence questions wait.
- **Code:**
  - `skater_forward_projection.py`, `rfa_terminal_value.py` and `contract_npv.py` are each v2.0,
    on xNPV 1 only. The skater exit-hazard path and the switch are gone; goalies are untouched.
  - `XNPV_SKATER_MODEL` set to anything but xNPV 1 stops the run.
  - The projection and terminal-value validation batteries now test xNPV 1.
- **Removed from the tree:** `valuation_walkthrough.py` and `50_REBUILD/`. The last commit holding
  them is `7f91f0e`, and the folder name is gitignored.
- **Checked:** cloud, synthetic spine, 3,312 numbers identical before and after.
- **Owed on the laptop:** the real-spine check (`25_TESTS/xnpv0_removal_check.py`), the archive
  copies, then the dashboard refresh.

**Switch comparison on xNPV 1's own line, 2026-10-02j.**
- **Goalies:** unchanged.
- **Skaters:** net +$2,199.8M against xNPV 0 on 2,591 contracts (contract part +$2,129.0M,
  terminal +$70.8M). The first run, on the current line, was −$706.9M.
- **Long deals now rise:** +$5.04M on average for 6+ seasons.
- **Who moves:** 12 of the 15 largest rises are defencemen. The largest falls are mostly aging
  stars and forwards signed off a big season.
- **Waiting on Thomas:** acceptance, which unlocks the archive of xNPV 0, and the dashboard
  refresh.

**xNPV 1's price per win locked, 2026-10-02h.**
- **Line in force:** `XNPV1_RATE`, from the laptop run on 2,347 of the Stage 3 contracts. At
  $95.5M: $0.735M + $2.950M per forecast win for forwards, $4.350M for defencemen.
- **Fit:** it explains clubs' pay better than the trailing total (log-likelihood +146.1, same
  rows).
- **Defence:** the slope rises most because xNPV 1, like real outcomes, pulls defencemen harder
  toward the league. The resulting 47% defence premium per expected win is flagged as an
  identification point.
- **Owed:** the switch comparison and the dashboard refresh on the laptop.

**Price per win re-fitted on xNPV 1's forecast: code ready, constants owed, 2026-10-02g.**
- **Approved:** a deliberate revisit of the Stage 3 rate, for xNPV 1 only.
- **The fit:** `20_CODE/xnpv1_price_line.py` fits the same specification on the same contracts,
  with xNPV 1's valuation-season forecast of WAR if he plays as the input.
- **Wiring:** `price_constants()` and the `XNPV1_RATE` slot in `skater_forward_projection.py` v1.6.
  `rfa_terminal_value.py` v1.5 prices control years on the same line and buckets the qualify rates
  on the forecast.
- **Unchanged:** xNPV 0 and the draft curve stay on Stage 3.
- **Owed on the laptop:** the run, then the lock, then the switch comparison and the dashboard.
  xNPV 1 dollars stay provisional until then.

**Switch comparison in; xNPV 1 dollars provisional, 2026-10-02f.**
- **The switch:** goalies unchanged; skaters net −$706.9M on 2,591 contracts, with stars on long
  deals falling up to $18M; 168 more fringe contracts priced.
- **Found:**
  - The Stage 3 price per win was fitted on the trailing 60/40 total. xNPV 1 feeds it a forecast
    (0.18 + 0.674 × trailing), so it under-prices every win above the intercept, about $2M a season
    for a star.
  - The D14(c) qualify rates are calibrated on the same trailing buckets.
- **Recommended:** re-fit the Stage 3 specification and the qualify rates on xNPV 1's forecast.
  This revisits a lock; Thomas to decide.
- **Launchers:** `Update-Dashboard.cmd` rebuilds; `Open-Dashboard.cmd` only reopens.

**Skater contracts now price on xNPV 1 in code, 2026-10-02e.**
- `contract_npv.py` fits xNPV 1 per page. Survival is its chance of playing, the valuation season
  included, and the floor spread is its own misses. The terminal value takes its control-year WAR.
- Goalies, the price per win, the cap path, the floor rule, the extension chain and the
  qualify-rate chain are unchanged.
- Code paths are verified in the cloud on a synthetic spine. The real-spine switch comparison
  (`25_TESTS/xnpv1_switch_check.py`) and the dashboard refresh are owed on the laptop.
- `XNPV_SKATER_MODEL=xNPV 0` keeps the old projection for that comparison until it is archived.
- The documents are in `40_DOCS/model_evidence/`, the ledger in `00_STATE/`.

**xNPV 1 promoted into 20_CODE; evidence re-run on the rebuilt age table, 2026-10-02c.**
- **Contract status now passes its declared bar** (1,985 of 2,000; it was 1,925 on the faulty
  table).
- **Confirmation of record:** 0.9001 against xNPV 0's 0.9724, 2,000 of 2,000.
- **Promoted:** `20_CODE/skater_forecast.py` (xNPV 1), `forecast_config.py` and copies of five
  supporting modules. They reproduce the adopted class exactly in a cloud check with synthetic
  contracts. The laptop check with the real export is owed.
- **Not yet wired:** `contract_npv.py` still prices on xNPV 0.
- **Next prerequisite:** the 2025-26 season's last day for `information_set.SEASON_END`.

**xNPV 1 confirmed on 2022-2025; laptop age table found faulty, 2026-10-02.**
- **Confirmation** (laptop, one-time run): season-WAR RMSE 0.9003 against xNPV 0's 0.9788, lower in
  2,000 of 2,000 resamples. Without contract status: 0.9022, beaten in 1,999.
- **Qualifications:** the pages were partly seen by a cloud test, and the run used the faulty table
  (DECISIONS, D33 confirmation).
- **The laptop's `30_OUTPUT/WAR_with_age.csv` had 70.9% birthdates; it was never rebuilt there after 2026-07-28. Rebuilt 2026-10-02 (99.94%)** (the pre-2026-09-28
  coverage; the cloud copy has 99.94%). This explains xNPV 0's laptop Brier of 0.249 against 0.192.
  - Laptop runs on the faulty table: the contract-status test certainly, this confirmation, and
    probably the dollar re-score. Any dashboard refresh since the reversion used it too.
  - Fix and re-run before the migration.
- **Goalie exit-risk table:** unchanged by the separation fix (laptop check).
- **Migration:** plan v2 in `40_DOCS/model_evidence/xNPV1_Migration_Plan.md`. Two choices owed: the floor
  spread, and where the documents and ledger live.

**Repository tidied and xNPV 1 follow-ups prepared, 2026-09-30k.**
- **Layout.**
  - `20_CODE/` holds the 32 pipeline and tool files; the 29 finished tests are in `25_TESTS/`.
  - Review scripts and reports are in `50_REBUILD/code/reviews/` and `40_DOCS/model_evidence/reviews/`.
  - `AGENTS.md` points to `CLAUDE.md`.
  - The Doc 2-5 copies and `README_RUN_ORDER.md` are deleted.
- **D33 corrected.** xNPV 1 revises D3 (the aging changes are added to a fitted start), D12 v3 (no
  replacement floor for negative anchors) and D18 (the chance of playing replaces the exit hazard).
- **Laptop runs owed:**
  - `run_xnpv1_holdout.py`, the one-time confirmation on 2022-2025;
  - `run_brier_gap_check.py`;
  - `25_TESTS/goalie_hazard_firth_check.py`.
- **Confirmation pages partly seen.** A cloud code test scored xNPV 0 (RMSE 0.9722) and the
  no-contract twin (0.9025) for real on 2022-2025. The laptop run is still the confirmation of
  record, but it is not the first look.
- **Migration plan:** `40_DOCS/model_evidence/xNPV1_Migration_Plan.md`, with three decisions owed.

**The player model going forward is xNPV 1 (D33, decided by Thomas 2026-09-30).**
- **xNPV 0** is the model running today in `20_CODE/` ("Model 1" in the 2026-09-30 reports).
  **xNPV 1** is `50_REBUILD/code/star_candidates.XNPV1` ("Model 6").
- xNPV 1 is xNPV 0 with the fitted three-season start, the rebuilt games share (which reads the
  player's level), and the rebuilt chance of playing (which reads contract status). Its aging is
  xNPV 0's comparable curve, fitted on earlier seasons only, applied additively, with departures
  entered at replacement.
- **Scores** (laptop run, 35,878 rows): season-WAR RMSE 0.8614 against 0.9302; contract-dollar RMSE
  $3.543M against $3.681M.
- **Chosen deliberately.** Against the same model without contract status it fell short of the
  declared season bar (1,925 of 2,000, against a bar of 1,950).
- **Limitations stated:**
  - five generational stars under-forecast;
  - good players' late chance of playing too low;
  - long deals under-valued.
- **Status: adopted in the rebuild tree only.** Production, the dashboard and the simulation leader
  still run the earlier models; the migration is queued. It also still goes to the supervisor change
  by change.

**What causes the star under-forecast, checked item by item, 2026-09-30i.**
- **Five players:** without McDavid, Draisaitl, MacKinnon, Matthews and Crosby, Model 3's 3+ tier is
  unbiased at every horizon (mean miss 0.000 over seasons 1-5, against -0.30 with them). Only 44% of
  the 88 stars are under-forecast on average.
- **Chance of playing:** good players stay in the league longer than in the training seasons (29-31,
  still playing three seasons on: 0.90 valued 2009-2014, 0.98 valued 2015-2021).
- **Participation on the last nine seasons** (`run_participation_drift_test.py`): season-WAR squared
  error lower than Model 3's in 2,000/2000, Brier in only 1,445. The declared rule needed both, so it
  does not pass.
- **A season trend** made participation worse.
- **Ruled out:** thin history, comparables, measurement survivorship, double reversion and departures.

Report `40_DOCS/model_evidence/Star_Miss_Checks.md`. Nothing adopted.

**Contract status in Model 3, 2026-09-30h (laptop run).** Model 6 is Model 3 with contract status in
its chance of playing.
- **Season forecasts:** squared error lower than Model 3's in 1,925/2000, short of the declared
  1,950; Brier lower.
- **Dollars:** squared error lower in 1,931-1,975/2000 across the four tables; absolute error level.
- **Stars:** it does not move good players' late chance of playing (3+ aged 29-31: 0.85 against
  0.98 observed).
- **Model 6 against Model 7** (the adopted rebuilt model with the games-share change; only the
  aging differs): season squared error leans to Model 7 (1,563/2000) and absolute error clearly
  does; dollar squared error leans to Model 6 (1,316-1,407). Model 6's star bias is half Model 7's.
- **Open:** the laptop harness reads the merged birthdate file, the cloud runs production's join.
  Model 1's Brier is 0.249 against 0.192 between the two, unexplained.

Report `40_DOCS/model_evidence/Contract_Status_Test.md`. Nothing adopted.

**Late star miss in Model 3, 2026-09-30f.** Model 3 is the fixed current model with the games-share
change, which Thomas favours. Split by age:
- Good players past about 29 are given too low a chance of playing.
- Young stars (27 players aged 24 or under) improve far beyond forecast: 3.28 against 4.36 per 82
  three to five seasons out.

Two one-term candidates were scored under a rule declared in advance: level x age in participation,
and level x age in the fitted start. Neither improves Model 3 (lower in 120 and 1,628 of 2,000).

The comparables diagnostic: stars' comparables average 1.7 wins per 82 against the star's 4.1, and
among them the better players decline more, so no simple matching correction helps.

Next candidate: contract status in Model 3's participation (laptop). Report
`40_DOCS/model_evidence/Star_Late_Test.md`. Nothing adopted.

**Contract dollars re-scored, 2026-09-30e.** `run_dollar_rescore.py` v1.1 ran on the laptop. It is
the adopted line on the 1,111 answerable contracts, and the rebuilt models reproduce their 2026-09-24
figures exactly. RMSE, $M:
- current 3.681 (was 3.648 before its 28 September revisions);
- obvious fixes 3.616;
- fixes + games-share change 3.555;
- adopted rebuilt 3.614;
- previous rebuilt 3.630.

Reading:
- Comparables and the equation do not separate in dollars (888/2000).
- The games-share change is lowest on squared and absolute error in all four tables. Against adopted
  it is lower in 1,869-1,917 of 2,000, not decisive, and it was not added to the rebuilt model here.
- On 41 six-to-eight-year deals the current model is best (10.62) and least biased (-4.09); the new
  forecasts are at -5.8 to -6.1.

Report `40_DOCS/model_evidence/Dollar_Rescore.md`. Nothing adopted.

**Exit risk for pages with no star exit: `exit_hazard.py` v1.3, 2026-09-30c.** Thomas's laptop run
of `run_dollar_rescore.py` failed on a singular matrix in the skater exit-risk fit.
- **Cause:** the pre-valuation windows for pages 2010-2016 contain no star exit, so the star effect
  is fitted at minus infinity. In the cloud the fallback stopped at a star exit risk of about 1e-5.
- **Fix:** such windows are now fitted with Firth's penalty. Star exit risk on those pages becomes
  0.2%-0.7% (27-30).
- **Unchanged, bit for bit:** every table for pages 2017-2026 and the 2018-2024 table. Production's
  skater values do not move.
- **The goalie table is unchecked** (its ages need the contract export). The fix prints a line if a
  goalie window takes the new path.
- **Harness effect** (current model, answerable rows): RMSE 0.9036 to 0.9033, Brier 0.1918 to
  0.1917. No conclusion changes. Correction notes are in `Step_Attribution.md`,
  `Obvious_Fixes_Test.md`, `Star_Bias_Test.md` and `Exit_Hazard_Window_Test.md`.
- All four point-valued models in the dollar script were run on every signing page 2010-2025,
  horizons 0-9.

**Star under-forecast, four single changes, 2026-09-30b.** `star_candidates.py` v1.2 and
`run_star_bias_test.py` v1.2 test four single changes on the fixed current model.
- One helps: the games-share forecast reads the player's level (change G). Season-WAR RMSE falls
  from 0.8619 to 0.8584 (1,995/2000), and the 3+ tier's bias over seasons 1-5 from -0.42 to -0.30.
  The valuation-season miss falls from -0.19 to -0.06; five seasons out the bias is still -0.44.
- G helps the rebuilt model too (0.8634 to 0.8591, 2000/2000). With G in both, the two models do not
  separate (1,230/2000).
- A participation hinge, raw comparables steps and a half-width window do not help stars.
- The remaining miss is the late rate walk and late participation. Report
  `40_DOCS/model_evidence/Star_Bias_Test.md`. `run_dollar_rescore.py` v1.1 adds G. The branch was merged to
  main. Nothing adopted.

**The current model with every listed fix, 2026-09-30.** `obvious_fixes.ObviousFixes` keeps the
comparable-player aging and takes these fixes:
- the fitted three-season starting rate;
- the rebuilt games share and chance of playing;
- per-page fits on the corrected age table;
- additive aging changes;
- departures imputed at replacement.

On the 35,878 answerable rows its season-WAR RMSE is 0.8619, against 0.9036 current and 0.8634
rebuilt. It is lower than the rebuilt model in 1,529/2000 resamples (not decisive), and higher on
absolute error (0.5151 against 0.5081). Its star bias five out is -0.54, against -0.88 rebuilt.
The plain 50/30/20 start alone gives 0.8822. Report `40_DOCS/model_evidence/Obvious_Fixes_Test.md`.
`run_dollar_rescore.py` (laptop) re-scores dollars for the current model as revised, the fixed
model and both rebuilt ones; not yet run. Nothing adopted.

**Current and rebuilt forecasts piece by piece; three documents, 2026-09-28l.** `run_step_attribution.py`
v1.0 compares the rebuilt forecast (no-contract twin) with the current model as it now runs, on the same
35,878 answerable rows: season-WAR RMSE 0.9036 against 0.8634 (-4.4%, 2000/2000), lower at every
horizon. Swapped in alone, rebuilt production-if-plays gives -4.2% and the rebuilt chance of playing
-1.6%; Brier 0.1918 against 0.1359. Report `40_DOCS/model_evidence/Step_Attribution.md`. Three Claude Docs
written (step-by-step comparison, the regression check, speaking notes); links in the session log.
Karl's 25 September regression suggestion was for choosing comparable weights, not the rebuilt
model's age equation; it is untested. Nothing adopted.

**Fitted equation against comparable players, aging alone, 2026-09-28k.** `run_aging_method_test.py`
v1.0 holds all but the yearly changes fixed. On the rate per 82 in seasons played, the regression
beats the comparables (1.0499 against 1.0604; comparables lower in 1/2000), at each horizon and in each
tier below 3 wins. For 3+ players the comparables are better (1.523 against 1.548) and less biased five
out (-0.43 against -0.93). Season WAR cannot separate them. By the declared rule, no clear winner.
Nothing adopted; a dollar-weighted comparison is open. `40_DOCS/model_evidence/Aging_Method_Test.md`.

**Dashboard launcher: refresh the chain, then open, 2026-09-28m.** Double-clicking
`Open-Dashboard.cmd` (repo root) runs the new `20_CODE/dashboard_refresh.py` v1.0. In order: the
contract spines, the age join, both value engines, the three guard runs, `contract_npv.py`, the
panel, then `player_dashboard.py` v1.2; it then opens the page. A step passes only if it exits 0,
prints no guard-failure line, and rewrote its own files in this run (the goalie engine exits 0
without writing when its parity gate halts). It stops if GitHub holds newer commits. The dashboard
header shows the commit and the run that built it. `join_clauses_to_spine.py` now reads the clause
scrape from `SOURCE_DIR` first; the spines rebuild byte-identical. Test run into a scratch folder:
10 of 10 steps, 7.1 minutes. Every upstream output matched the accepted 14:21 run except 5 age-table
rows, the two pending Elite Prospects birthdate fixes (Alex Picard F, Mikko Lehtonen F), which moved
1,358 contracts by net -$85,592 (largest $3,053, Cam Fowler 2018). **The live `30_OUTPUT` is not
yet refreshed:** the first double-click applies those two fixes.

**Draft and prospect stock-take; decisions D29-D32; EP pull widened, 2026-09-28k.** Draft pillar
reproduces (linkage and curve re-run to identical hashes) and is ready to resume on Thomas's
decisions: break-test bands (D29), own-slot convention for unknown picks (D30), conditional picks
convey (D31); future-pick premium open; player-model choice deferred to the next supervisor
meeting. `slot_curve.py` and `future_pick_premium.py` recreated (July versions not found anywhere);
the sample reproduces, per-trade values do not. Prospect pillar: `ep_extract.py` v3.0 (34 leagues,
from 2006-07, draft pass run: 4,765 picks; full pull not yet run), `ep_nhl_bridge.py` v1.0 (EP id to
NHL id by draft slot, 2,232 of 2,233 agree with PuckPedia). Goalie birthdates: 98 of 280 missing; the
NHL stats API supplies 96. Plans rewritten: `01_Draft_Model_Sequence.md`, `02_Prospect_Model_Sequence.md`.

**Merged to main; changes document; goalie exit risk blocked, 2026-09-28j.** Branch
`claude/aging-model-questions-fl340y` merged into `main`. New `40_DOCS/Model_Changes_September_2026.md`
(plain-English account of the aging, age-table, birthdate and exit-risk changes). Two more birthdate
corrections are in `age_join.py` (take effect at its next run). The goalie exit risk is still
2018-2024: a pre-valuation version needs goalie birthdates for pre-2018 retirees first.

**Both revisions live on the laptop, 2026-09-28i.** `contract_npv.py` v1.5 re-run with the per-page
skater hazard: guards as recorded (k=0 $0.00; 2,981 contracts; panel 7,565 rows; goalie hazard
unchanged). 1,359 contracts moved (451 up, 908 down), net -$188.1M, contract part only; stars up,
older and fringe players down. NPV p10 -$8.32M, median +$0.27M, p90 +$2.45M (start of day: -7.80 /
+0.29 / +2.49).

**D18 revised: skater exit hazard fitted per valuation page, 2026-09-28h.** Adopted by Thomas.
`contract_npv.py` v1.5 builds the skater table per page on transitions 2007 to t0-2
(`exit_hazard.pre_valuation_window`); goalies unchanged. Adopted production equals the tested arm on
the harness. The laptop re-run of `contract_npv.py` and `contract_npv_panel.py` is owed. Laptop
contract comparison of the aging revision: 1,097 of 2,981 contracts moved (887 down), net -$295.1M,
all on the skater curve path.

**Exit hazard fitted before each page: tested, 2026-09-28g.** `run_exit_hazard_window_test.py` v1.0 on the
harness. The hazard fitted per page on transitions finished before it (expanding from 2007) beats
production's 2018-2024 table: Brier 0.2143 against 0.2275, season-WAR RMSE 0.8591 against 0.8619, both
2000/2000. The 2018 start existed because of the incomplete age join, now fixed. Not adopted;
decision owed. New read-only `20_CODE/npv_spine_compare.py` for the laptop's before/after spines.

**Player chain re-run on the revised code, 2026-09-28f.** Laptop run of `age_join.py` (1,276 Elite
Prospects matches, ten sibling birthdates corrected, 99.9% of rows aged) and all six chain scripts.
Guards and counts as recorded: k=0 identity $0.00; 2,981 contracts (2,591 / 390); panel 7,565 rows.
NPV median +$0.29M to +$0.28M; p10 -$7.80M to -$8.10M. Positive-anchor backcast against hold-flat:
k=1 +1.2% (was +1.5%), k=3 +7.9% (was +8.3%), now out of sample.

**D3 revised: aging curve fitted per valuation page; age join fixed; group weights swept, 2026-09-28c.**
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

**Scope advice, 2026-09-24:** advisory council report and transcript in
`40_DOCS/model_evidence/council-report-2026-09-24-thesis-scope.html` and its matching
transcript. Recommends freezing player optimization and defining the minimum
complete cross-asset study. No adoption, approved scope, or queue change.

**Player decision guide, 2026-09-24:**
`40_DOCS/model_evidence/Player_Model_Decision_Guide.html` explains the previous and
rebuilt models with side-by-side flowcharts, an issue/response table, a worked
participation example, and matched-sample evidence. This is a decision aid;
model adoption remains deferred. Code and prior independent audit checked;
no model changes or new statistical runs.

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



### Superseded sections (as they stood before the 2026-10-14 refresh)

#### Model spec

**Proposed rebuild plan (2026-09-14c; not adopted):** `40_DOCS/model_evidence/Player_Model_Rebuild_Plan.md` gives the staged plan requested for comparison, with Claude as intended builder. Thomas has not selected a plan. Existing production specification and work-queue order remain in force. See `sessions/2026-09-14c.md`.

**Core NPV:** `NPV = sum_t (Value_t - Cost_t) / (1+r)^t + Terminal Value`

- **Value_t** — projected production in dollars: a comparable-based aging curve x the cap-inflation-indexed dollars-per-win rate. Fit only on player-seasons observable at the valuation date.
- **Cost_t** — cap hit in dollars, prorated for mid-season acquisitions.
- **r** — discount rate: injury risk + opportunity cost of cap space.
- **Terminal Value** — zero if the contract expires into UFA; for RFA-expiring contracts, re-run the player model over the expected RFA-control years at projected qualifying-offer cost, using the WAR-only coefficient.

**Pillar 1 — Player asset model.** Surplus = production value minus prorated cap cost over the contract life. Production -> wins currency -> dollars at the market-derived rate (regress contract cost as cap-share on projected wins; slope = price of a win, intercept = replacement cost). **UPDATED 2026-07-28 (review Stage 3):** the rate is now fit by **left-censored regression** (a Tobit model), because 529 of 2,349 contracts sit exactly at the league-minimum salary and are not freely negotiated prices — treating them as observed prices dragged the fitted line up. The line is **straight in production, no contract-length term** (a pre-registered Stage 2 test found length carries no genuine outcome signal beyond what production already predicts, so its omission is not model error). **Position enters as a slope difference, not a separate intercept** — at zero measured wins forwards and defencemen are paid alike, so one intercept covers both, but defencemen are paid more per win above that. Two market regressions only — RFA and UFA (unchanged; the censored refit did not need separate lines for the two, same as before). ELC players are valued through the RFA regression: project their production, price it at the RFA rate (what they would command as an RFA), then subtract their slotted ELC cost. ELC salaries are CBA-set, not market-negotiated, so no separate ELC rate is estimated. Goaltenders handled separately on measurement grounds, rate unchanged by this update.

**Cap-share is the treatment of cap opportunity cost (review item 5.3, resolved 2026-07-28).** The spec previously implied a separate charge for tied-up cap space beyond the 3% denominator; that 3% is cap growth (dollar-year conversion), not an opportunity charge. Corrected: expressing value and cost as shares of the cap **is** the opportunity-cost treatment (a player consuming 10% of the cap is already charged 10% of the scarce resource, whatever the dollar level). No separate component added — one would double-count the cap-share framing and would barely move surplus **ratios** in any case (a uniform charge largely cancels across both sides of a trade). Documented limitation: the model does not price the optionality forgone by locking up cap space for many years; adding that charge would make long contracts look **worse**, so its omission is conservative relative to the project's headline long-contract finding, not flattering to it.

**Pillar 2 — Draft pick model.** A pick is a call option on an unknown player. Value via a bucketed yield curve (coarser buckets where the curve flattens), in the same dollar-surplus currency. Future picks: expected value over the standings-outcome distribution, discounted at a higher rate than players.

**Pillar 3 — Non-roster prospect model.** Project future surplus for unestablished players. NHLe (era-varying) translates junior/college/European production; a Bayesian pedigree update blends draft-slot prior with D+1/D+2 performance; risk-adjusted by a bust rate. Window up to seven years (3 ELC + up to 4 RFA), terminating at UFA eligibility.

**Back-test logic.** Per trade, compute NPV of assets sent vs received using only point-in-time information; the differential is the ex-ante prediction. Express each trade as a **surplus ratio (NPV sent / NPV received)** — robust to level errors in the dollars-per-win rate. Compare to realized on-ice outcomes measured by the **non-Bacon** game-level metric (the yardstick that breaks circularity for systematic claims). Decompose residuals: genuine mispricing vs team-fit premiums, private-information rents, monopsony pricing under trade-protection clauses.

---
#### Resolved decisions & change log → DECISIONS.md

**Aging comparable-weight audit and elite shrinkage test (2026-09-14, WRITTEN BUT NOT YET RUN ON REAL DATA):** `25_TESTS/aging_comp_weight_audit.py` measures what the curve's comparable weights actually do — the retention slope (how much of a player's deviation from his position-and-age cell survives into the estimate), the pooled weight's real share, and comparable-set quality by level band. `25_TESTS/aging_elite_shrinkage_test.py` is a nine-arm held-out comparison on the bandwidth test's design (`SHRINK_K` settings, bandwidth scalings, the joint cell, a reliability-weighted lambda), reporting **signed bias by anchor-level band** on both endpoints. Both require the PuckPedia birthdate export and so must run on the desktop machine. Preliminary audit figures, on synthetic age cells, are recorded in `STANDING_FLAGS.md`; the bandwidth reproduces the production docstring's 2.526 and does not depend on the age partition, but nothing else transfers until the real run. Production unchanged. See `sessions/2026-09-14.md`.

**Aging yardstick test (2026-09-10):** `25_TESTS/aging_bandwidth_test.py` compared the shared scale with each target's median distance to eligible comparables. Whole-career holdout and historical training windows both gave slightly larger errors for the target-specific alternative (about 0.10%-0.18% across rate and season-total proxy outcomes). Production unchanged. Report: `40_DOCS/Aging_Yardstick_Comparison.md`; five generated `30_OUTPUT/aging_bandwidth_test_*` artifacts. Test-only exclusion of the merged Erik Gustafsson career needs a separate identity review. See `sessions/2026-09-10c.md` for scope and limitations.

**Aging comparables-limit test (2026-09-13):** `25_TESTS/aging_comp_limit_test.py` v1.0 audited the production blend on real ages (effective comparables ~92% of the eligible pool; the pooled weight of 10 takes ~5% for every tier) and scored 14 rules on held-out careers. Keeping only the 50 most similar comparables, pooled weight retained, lowered error 0.3%-0.8% in all four all-player comparisons and 1.3%-2.1% in season totals for 3+ WAR/82 players; removing the pooled weight alone did nothing, and removing it from a limited blend made things worse. Evidence-weighted lambda and no shrinkage both lost. Production unchanged (locked). Report: `40_DOCS/model_evidence/Aging_Comparable_Limit_Test.md`; generated `30_OUTPUT/aging_comp_limit_test_*` artifacts. See `sessions/2026-09-13b.md`.

**Realized-vs-projected NPV by tier (2026-09-13b):** `25_TESTS/npv_realized_by_tier.py` v1.0 compared the production chain's priced contract value with realized value on 4,677 played contract seasons. No overall bias, but a monotone tilt: under-projected below 1 WAR, over-projected above, +$0.98M per season (13.9%) at 3+ and +$1.49M (20.9%) for sustained stars. In-sample, contract part only. Generated `30_OUTPUT/npv_realized_by_tier_*` artifacts.

**Starting-point and market-line fix test (2026-09-13b):** `25_TESTS/anchor_shrink_test.py` v1.1. A 2009-2017 starting-point pull-back improves forecasts for most contracts but overshoots stars; refitting the market line on pulled-back WAR changes no prices and with the pull-back returns production NPVs. Whether stars are over-valued depends on the back-test's undecided realized-value currency. Production unchanged. Report `40_DOCS/model_evidence/Anchor_Shrink_Test.md`; generated `30_OUTPUT/anchor_shrink_test_*` artifacts.

**Whole-chain sweep (2026-09-14):** `25_TESTS/pipeline_experiment.py`, `market_line_experiment.py`, `games_line_experiment.py` v1.0. Rolling (pre-valuation) calibrations throughout. A rolling starting-point pull-back removes the level tilt on 2020-25 pages; the exit hazard is estimated on the wrong population (all seasons, not contracted ones) and over-predicts exits; the two together (L+H) are within 5% of unbiased at every level. Games played carry their own market price; a games-aware value line is a D6-D9 design question. Second pass (`market_line_search.py`, `pipeline_experiment2.py`, `games_line_experiment.py` v1.1): age in the pull-back makes the package near NPV-neutral; term in the value line cuts held-out cap-hit error 39% and adds $3.3-4.1B of NPV, a framing decision. Production unchanged. Report `40_DOCS/model_evidence/Pipeline_Experiment.md`; generated `30_OUTPUT/pipeline_experiment_*`, `market_line_experiment_*`, `games_line_experiment_*` artifacts.

**Rebuild plan, Fable version, and diagnostics (2026-09-14d):** `40_DOCS/model_evidence/Player_Model_Rebuild_Plan_Fable.md` is a proposal for rebuilding the player forecasting chain in six phases (frozen-information harness; component-wise shrunk ability forecast with rate and games separate; participation with returns; additive aging on the shrunk rate; contract-price model and production currency dated at the signing; valuation by simulation). Two test scripts carry its evidence: `signing_date_audit.py` v1.0 (the locked rate sample reads trailing seasons that 30% of contracts were signed before, 58% at 3+ WAR) and `component_persistence_test.py` v1.0 (shooting is 49% of WAR/82 covariance at year-to-year r 0.35; a component-wise rolling anchor cuts error 7-9% across horizons 0-2). Competing plan (09-14c): `40_DOCS/model_evidence/Player_Model_Rebuild_Plan.md`. Production unchanged. See `sessions/2026-09-14d.md`.

Moved 2026-09-09 (v3.2). The locked decision record (D1-D27, the Phase-1b/1c/1d blocks, the Phase 3a D22-D27 draft-curve block, and the Player Model Review Stages 2-5 item-by-item record) and the running change log for the state files now live in **`00_STATE/DECISIONS.md`**. `git log 00_STATE/` is the second, mechanical copy of that history. Per-session detail is in `00_STATE/sessions/`.

---

#### Data & scripts inventory

**Data in hand (local source of truth; subset mirrored into the project)**
- `WAR.csv` — Bacon skater WAR, component-decomposed. 17,123 rows, seasons **2007-08 -> 2025-26** (regressions use 2015+; pre-2015 vintage excluded).
- `Goalies_WAR.csv` — Bacon goalie WAR. 1,639 rows. (The "not yet integrated" note was stale: the goalie pillar has been wired since 2026-06-30 and `goalie_value_spine_v2.csv` is live.)
- `nhle_temporal.csv` — era-varying NHLe. 2,196 rows, 142 leagues, 2006-07 -> 2025-26 (lockout year absent by design).
- `draft_slot_baseline.csv` — per-slot NHLer/Star probabilities. 225 rows, monotone decreasing.
- PuckPedia player-contract export + trades export (CONFIDENTIAL xlsx). Trades export: **980 trades, 2018-2026**, one row per asset per trade.
- `capspace_clauses.csv` / `capspace_clauses.db` — NTC/NMC scrape, 15,261 contract-season rows.
- `capspace_targets.csv` (1,672), `capspace_misses.csv` (30), `clause_disagreements.csv`, `capwages_per_season.csv` (14,720) — clause validation set.
- **NHL API game-log store (local `new_scrape/nhl_gamelogs.sqlite`, mirrored to Dropbox `10_SOURCE/`)** — scraper v2.4 full run: 11,870 games (2017-18 -> 2025-26), 427,241 skater-games, 8 raw tables (incl. 1.39M shot events, 8.67M+ shift rows; 582 games recovered via the HTML shift-report fallback). Model output tables now include `shot_xg` (1,019,261 scored shots), `shot_score_state` + `score_state_factors`, and **`player_game_value` (427,241 rows — one goal-denominated value per skater per game, with team)**. Only summaries travel into chats; the in-project `games.csv`/`goalie_games.csv`/`goal_events.csv` copies are stale v1-era subsets slated for removal.
- **`contract_season_spine.csv` (15,918 contract-seasons)** and **`contract_level_spine.csv` (6,851 contracts)** — join outputs; the model's cost backbone. (In the project.)
- **`skater_value_spine.csv` (11,821 rows, 6,892 priced) — NEW 2026-07-05.** Layer 1 output of Phase 1b: skater Value_t/Cost_t/Surplus_t per contract-season, 2015-2025. Local parity confirmed. (In the project.)
- **`contract_npv_spine.csv` (2,981 contracts: 2,591 skater, 390 goalie, as of the 2026-09-28i laptop run; 2,909 was the 2026-07-05 count) — NEW 2026-07-05.** Phase 1d output: one discounted NPV per contract (contract + terminal components), both positions, valued from each contract's first 2018-2025 season. The first artifact in the project that is a real, summed, discounted NPV. (In the project.)
- **Draft-pick pillar artifacts — NEW 2026-07-19:** `draft_pick_linkage.py` v1.1 (NHL Records pull + guarded resolution: ID-with-name-agreement, 19 aliases, collision blocklist, temporal guard, 12 variant unions) → `draft_pick_linkage.csv` (4,765 picks 2005-2026, war_names pipe-separated); `draft_yield_curve.py` v1.1 (D22-D27, verified CBA constants embedded) → `draft_pick_outcomes.csv` (2,324-pick audit panel) + `draft_yield_curve.csv` (the locked curve, Rules A and B). RESOLVED 2026-07-30: `draft_pick_linkage.py` and `draft_yield_curve.py` are in Dropbox `20_CODE/`; the three CSV outputs are in `30_OUTPUT/`.
- **`WAR_with_age.csv` — regenerated 2026-09-28** via `age_join.py` with the Elite Prospects birthdates restored (1,276 EP matches; about 99.9% of rows aged) and ten sibling/namesake birthdates corrected. (The 2026-07-05 build had a 60.1% player match, 70.9% of season-rows aged; age = Feb 1 of the season's ending year). Feeds the aging curve and the exit-hazard age join.
- Archived 2026-12-29 (`90_ARCHIVE/2026-12-29/40_DOCS/` on the desktop; in git at 1114aeb): 25 finished files from `40_DOCS/`, listed in
  `sessions/2026-12-29.md`, "The docs folder cleaned". Older mentions of them in the state files keep their old path.
- Research Brief (PDF); `WAR_AAV_Regression_Report` **v2** (v1 superseded and removed from the project).

**Document framing (read carefully)**

- **Plain-language overview (2026-09-24b):** `40_DOCS/Project_Overview_Plain_Language.pdf` (two pages, rendered from the Word source `Project_Overview_Plain_Language.docx`, which carries Thomas's edits and the discounting step) gives the research question, the three asset classes, what the back-test looks for, and a flow chart of each valuation path with build status, plus the rebuilt draft curve as a bar chart. Written for a non-specialist reader. See `sessions/2026-09-24b.md`.

- **Doc 2 follow-up (2026-09-10b):** current supervisor copy clarifies the evidential status of projection safeguards, negative-baseline math, and exit-model pooling. The similarity-weight passage remains for the user's own rewrite after an explanation in chat. Other edits preserved; no model changes. See `sessions/2026-09-10b.md`.

- **Doc 2 aging revision (2026-09-10):** `40_DOCS/Supervisor_Drafts/Doc_2_Player_Pillar_I.docx` incorporates the user's edited Downloads copy and replaces only Section 3 with a calculation-ordered explanation addressing four annotations. Other user edits preserved exactly. Text/core schema and worked examples checked; Word pagination remains unavailable. See `sessions/2026-09-10.md`.

- **Current supervisor review copies:** `40_DOCS/Supervisor_Drafts/Doc_2_Player_Pillar_I.docx`, `Doc_3_Player_Pillar_II.docx`, `Doc_4_Drafting_Prospects_Unbuilt.docx`, and `Doc_5_Cross_Cutting.docx`. Created 2026-09-09 after the user found the earlier rewrite too compressed. Restore explanatory depth, evidence, and examples while retaining factual qualifications; parent-directory shorter copies left unchanged. Text/core schema checked, Word pagination unverified. See `sessions/2026-09-09g.md`.

- Docs 2-5 in `40_DOCS/` were rewritten against implementing code on 2026-09-09. They distinguish built components from plans, qualify retrospective information exposure, and correct surplus-ratio and bias interpretations. Text, ZIP/XML, and core WordprocessingML schema checks pass; visual pagination remains unverified because the bundled renderer is unavailable. See `sessions/2026-09-09f.md`. No model specification or locked result changed.

- `40_DOCS/Repository_Review_and_Doc_1_Edits.md` — GitHub/source review dated 2026-09-09, with proposed Doc 1 passages and newly recorded follow-ups. Does not revise locked model results; see STANDING_FLAGS and `sessions/2026-09-09c.md`.

- [DELETED 2026-10-04, Thomas; in git history] `40_DOCS/Doc_1_Circularity_and_Game_Value.docx` — new 1370-word draft incorporating user-provided editorial feedback, 2026-09-09. Text and XML checked; schema and visual pagination QA unavailable in the current runtime. See `sessions/2026-09-09e.md`.
- **There is no paper manuscript.** The file labelled `NHL_..._Paper_v6.docx` is the model **overview / scoping document** — it states what the model will do and what the back-test looks for, not written-up findings. It is out of date and slated for replacement. **No paper is written until the model is built.**
- The `Model_Open_Questions_v3` doc has been **removed from the project** (canonical open questions live in `00_STATE/STANDING_FLAGS.md`).
- `NHL_Trade_Model_Build_Roadmap.docx` — **CORRECTION (2026-07-03): located.** It sat in the cloud root (created 2026-07-02); v1.5 wrongly recorded it as not locatable. Content is superseded by the re-sequenced Work Queue and by the four sequence documents. DELETED 2026-07-30 during the file-system migration; recoverable from Dropbox trash.

**Scripts built (reconciled against what is locatable)**
- `skater_value_engine.py` — **UPDATED 2026-07-27 (item 1.5: sums a traded player's team-halves instead of discarding one, before the games filter, with an 82-game guard against merging two same-named players). NEW 2026-07-05.** Phase 1b Layer 1: builds `skater_value_spine.csv` from trailing WAR + the new locked skater-only rate + the D10 league-minimum floor. Two-stage reproduction guard baked in (must pass before any output is trusted). Excludes the merged-name rows (Ryan Johnson, Nathan Smith); resolves the Sebastian Aho (D) / WAR.csv "Sebastian Aho Swe" alias explicitly. (In the project; local parity confirmed 2026-07-05.)
- `skater_forward_projection.py` — **v2.0, 2026-10-02: xNPV 1 only (D33).** Prices each contract season on xNPV 1's WAR if he plays, on `XNPV1_RATE` via `price_constants()`, at the D11 cap path with the D10 floor as an expected value (spread = xNPV 1's own misses). `SkaterProjector` keeps the spine, signing dates and `contract_chain()` / `check_as_of()`. The anchor-and-ratio path, the switch and its validation battery are removed (last at 7f91f0e); `XNPV_SKATER_MODEL` other than xNPV 1 stops the run. New xNPV 1 battery. *History below.* v1.6 (2026-10-02) added `XNPV1_RATE` / `price_constants()`; v1.5 (2026-10-02) the switch. v1.4, UPDATED 2026-09-28 (D3 revision: the aging curve is fitted per valuation page on seasons before it; `curve_for(t0)`; `ratio_path(nk, age, horizon, t0)` requires the page; `curve` attribute removed and raises).** v1.3, UPDATED 2026-09-13 (D28: `contract_chain()` / `check_as_of()` / `page_date()` / `load_signing_dates()`, `project_contract(player_id, valuation_season, as_of=None)` now includes extensions signed by the as-of date; CAP_CEILING gains 2026 $104.0M and 2027 $113.5M; one-season-left path label fixed, value-neutral).** v1.2, UPDATED 2026-07-27 (item 1.3: RATIO_FLOOR=0.0 plus a `ratio_floored` flag column; item 1.5: its OWN copy of the WAR loader fixed — this is the copy that prices contracts; item 1.6: curve lookup now goes through `career_key`). NEW 2026-07-05.** Phase 1b Layer 2: `SkaterProjector.project_contract(player_id, valuation_season)` projects each remaining contract season via the D3 decay path (aging curve as ratio path on the raw-WAR anchor), D12 v3 negative-anchor replacement-reversion, D11 ex-ante ceilings, D10 floor. Imports Layer 1 constants; requires `aging_curve.py` + `WAR_with_age.csv`. Boundary guard added for panel-edge ages (the locked aging engine IndexErrors past its max age — left untouched, wrapped instead).
- `rfa_terminal_value.py` — **v2.0, 2026-10-02: xNPV 1 only.** Control years are xNPV 1's WAR if he plays, priced on `price_constants()`. The D14(c) qualify rates are bucketed on xNPV 1's forecast for the season after the contract; a decision with no forecast counts as negative. The battery runs on xNPV 1. *History below.* UPDATED 2026-09-28 (passes the valuation page to `ratio_path`, D3 revision).** v1.3, UPDATED 2026-09-13 (D28: control years attach to the end of the contract chain; `terminal_value(..., as_of=None)`).** UPDATED 2026-07-27 (item 1.10: max-salary fallback where available, `qo_salary_source` tag, guard against substituting while a real salary is on file, source split reported in the run log). NEW 2026-07-05.** Phase 1c: `TerminalValuer.terminal_value(...)`. UFA/"no QO" → 0; RFA → Layer 2 walk through control years vs iterated era-aware QOs (D13 truncation, D14(c) empirical qualify-gate calibration re-estimated each run). QO mechanics assert-self-test on import.
- `exit_hazard.py` — **UPDATED 2026-09-28 (D18 revision: `T_EARLIEST = 2007` and `pre_valuation_window(t0)` = (2007, t0-2), the window the skater pricing table now uses; the standalone report and the goalie table still use T_FIRST/T_LAST = 2018-2024).** v1.2, UPDATED 2026-07-27 (item 1.4: cells come from a fitted additive model, not raw cell means; `(bucket,"ALL")` marginals stay raw; `unknown`-age cells no longer emitted; four guards including a calibration check. NEW DEPENDENCY: statsmodels + scipy — this file used to run on numpy and pandas alone).** NEW 2026-07-05. Phase 1a (D18): estimates the exit hazard (P(no NHL season at t+1)) by quality×age from the panel. Exposes `build_transitions` / `build_hazard_table` as importable functions so `contract_npv.py` shares one code path (no drift). Skater table; goalie table built by the same functions inside the NPV engine.
- `contract_npv.py` — **v2.0, 2026-10-02: skaters on xNPV 1 only.** PV_k = (p_play_k × value_k − cap hit_k) / 1.03^k. Removed: the skater exit-hazard tables, the Layer 1 identity check and the hazard-index audit sweep. The goalie branch is unchanged. Writes `xnpv1_forecasts.csv` and prints its version in the run log. *History below.* v1.5, UPDATED 2026-09-28 (D18 revision: `h_sk_for(t0)` fits the skater exit hazard per valuation page; `h_sk` removed and raises; goalie table unchanged).** v1.4, UPDATED 2026-09-13 (D28: `npv(player_id, valuation_season, as_of=None)`, same chain in the goalie branch; summary carries `as_of` and `chain`).** v1.3, UPDATED 2026-07-27 (item 1.2: hazard indices read at k−1 on BOTH axes, with a `legacy_hazard_index` audit switch that re-measures the correction into the run log every run; item 1.4: goalie-table audit reported here since the goalie panel is built here). NEW 2026-07-05.** Phase 1d: `NPVEngine.npv(player_id, valuation_season)` stacks Layer 2 + terminal value + survival weights + 3% denominator into one discounted contract NPV, both positions. Contains the goalie mini-engine (`GoalieProjector`, flat projection, self-calibrating goalie rate recovered from the spine). Writes `contract_npv_spine.csv`. Has a diagnostic k=0 consistency check that prints the offending player/season before failing (added after a stale-spine mismatch was traced this way on Thomas's machine).
- `contract_npv_panel.py` — **v1.1, UPDATED 2026-09-13.** Validation panel (never a back-test input), now 2018-2026: 7,565 rows, 626 on the 2026-27 page (May 2026 export; summer-2026 signings missing). Each page valued as of July 1 of its season; new columns `as_of_date`, `n_extension_contracts`, `extension_contract_ids`.
- `skater_forecast.py` + `forecast_config.py`, `player_season_table.py`, `information_set.py`, `contract_source.py`, `participation_model.py`, `forecast_harness.py` — **NEW 2026-10-02 (promoted from the rebuild, D33).** xNPV 1: fitted three-season start, comparable-player aging added to it, a games share that reads the player's level, a chance of playing that reads contract status. `ContractForecaster` fits once per valuation page. Needs the contract export CSV and an age table at 99%+ birthdates.
- `xnpv1_price_line.py` — **v1.2, NEW 2026-10-02.** Re-fits the Stage 3 specification on xNPV 1's valuation-season forecast (the `XNPV1_RATE` lock, D33 addendum). It is also the lock's reproduction guard. One-off; not in the dashboard chain.
- `dashboard_refresh.py` + `Update-Dashboard.cmd` / `Open-Dashboard.cmd` (repo root) — **2026-10-02: the old launcher is renamed Update-Dashboard (rebuild); the new Open-Dashboard only reopens the last build.** v1.0, NEW 2026-09-28. Launcher: re-runs every script the dashboard reads (`join_clauses_to_spine.py`, `age_join.py`, `skater_value_engine.py`, `goalie_value_engine.py`, `skater_forward_projection.py`, `rfa_terminal_value.py`, `exit_hazard.py`, `contract_npv.py`, `contract_npv_panel.py`; `draft_pick_linkage.py` only with `--refresh-draft`), then `player_dashboard.py`, then opens the page. A step passes only on exit 0, no guard-failure line (GUARD FAILED / FAIL / FAILED / HALTED), and its own output files rewritten this run. The first failure stops the chain and nothing opens. Stops if GitHub is ahead of the clone (`--allow-behind` overrides). Writes `dashboard_refresh_log.txt`, `_summary.txt` and `_manifest.json` (commit, uncommitted script changes, script hashes, step times) to OUTPUT_DIR. `--output-dir` runs a test chain elsewhere. About 7 minutes.
- `player_dashboard.py` + `player_dashboard_template.html` — **v1.2, 2026-09-28: embeds the launcher's run record; the header shows the commit and run that built it, or says it was built by hand. Valuation unchanged.** v1.1, 2026-09-13. Local viewer (`30_OUTPUT/player_dashboard.html`, embeds confidential PuckPedia data, never shared). Pick a player and a date; shows the page in force, with in-season extension variants from their signing dates (D28). Re-runs the engine for every page and variant and refuses to write unless it matches the panel within $1.
- `valuation_walkthrough.py` — **ARCHIVED 2026-10-02 with xNPV 0** (90_ARCHIVE/2026-10-02/ on the laptop; git 7f91f0e). Record of what it was: **v1.0, NEW 2026-09-25.** Viewer: the production aging curve worked through with real data for three traded forwards (O'Reilly, Kadri, Pacioretty), written as a live-formula workbook `30_OUTPUT/aging_walkthrough.xlsx` plus `.json` and run log. Imports `aging_curve.py` and `skater_forward_projection.py` read-only; refuses to write unless its hand arithmetic matches production (yardstick exact; weights, curve and multipliers to 1e-12; anchor/age/horizon in full mode with the contract spine) and the saved workbook, evaluated with Excel operator rules, matches Python to 1e-9. Aging only: no dollars, survival or discounting.

- `aging_comp_weight_audit.py` + `aging_elite_shrinkage_test.py` — **NEW 2026-09-14, v1.0 each, NEITHER RUN ON REAL DATA.** Read-only diagnostics on the aging curve's comparable weighting. The audit reports the fitted bandwidth, the retention slope by position before and after pooling, and comparable-set quality by level band, writing `30_OUTPUT/aging_comp_weight_audit.csv` with per-age detail. The test is a nine-arm whole-career-holdout comparison built on `aging_bandwidth_test.py`'s design, importing its `truncated_player` and `ratio_prediction` so holdout semantics cannot drift, and reporting signed bias within fixed anchor-level bands. Neither touches a production constant; both hash the production files and assert they did not change. Require `OUTPUT_DIR/WAR_with_age.csv`. (In the project.)

- `aging_curve.py` + `age_join.py` — **BOTH UPDATED 2026-09-28.** `aging_curve.py`: `AgingModel(before=t0)` fits on seasons that started before t0 (D3 revision; `None` keeps the whole-file fit for recorded tests). `age_join.py`: Pass 5 corrects ten birthdates the fuzzy pass had taken from a sibling or namesake (Rick Nash had Riley Nash's), and a guard stops on undeclared shared identifiers; the Elite Prospects birthdates are read from `SOURCE_DIR/ep_birthdates.csv` first (the migration put them there; the old `OUTPUT_DIR/ep_out/` path had made Pass 4 skip silently, leaving 1,278 of 3,199 skaters ageless), and a missing file stops the run. **Not yet re-run on the laptop; `WAR_with_age.csv` and every valuation are owed a refresh.** Previously UPDATED 2026-07-27. `aging_curve.py`: item 1.6 (careers keyed on the cleaned name via `career_key`, `CURVE_NAME_SPLITS` for the two Elias Petterssons, team-halves summed) and item 1.7 (adjacency required for the two-season window, non-adjacent entries dropped from the comparables pool, trend divides by the real age gap). `age_join.py`: item 1.8 (`join_on_id_and_name()` + `id_name_conflicts()` + a guard self-test + `age_join_id_conflicts.csv`). Previously described as **finalized** mean-reversion aging engine (lambda=0.55, player-split cross-validated) and hardened age join. (In the project.)
- `join_clauses_to_spine.py` + `join_clauses_runlog.txt` — clause-to-spine join and validation log. **UPDATED 2026-09-28:** reads the clause scrape from `SOURCE_DIR/capspace_clauses.csv` first, then the scraper's `OUTPUT_DIR/capspace_out/` copy, and stops if neither exists (the old path alone does not exist on the desktop). Both spines rebuilt from the `SOURCE_DIR` copy are byte-identical (SHA-256) to the 2026-07-01 spines. Now step 1 of the dashboard launcher. (In the project.)
- **Game-level model chain (built + validated end-to-end 2026-07-03; Phase 4a):**
  - `nhl_gamelog_scraper.py` **v2.4** — JSON API scraper + legacy HTML shift-report fallback (recovered all 582 gap games; 0.00 min TOI reconciliation) + foreign-team shift filter. Prints SCRIPT_VERSION on every run (stale-file guard — three stale-run incidents this project).
  - `on_ice_reconstruction.py` **v1.3** — matches shifts to shot events (99.72% headline code-match; 117 suspect-code games flagged); **roster-truth rule** (box score is roster truth) neutralizes three NHL-feed corruption modes found in exactly 3 games league-wide.
  - `xg_model.py` — logistic xG on distance/angle/type/strength/rebound; holdout AUC 0.739; xG/goals ratio 1.000; three label-leak bugs caught pre-ship via coefficient sanity checks.
  - `score_state.py` — goal replay -> leading/tied/trailing tags (11,870/11,870 games reconcile exactly); EV factors 1.046/1.000/0.958 (trailing share 52.2% on xG).
  - `metric_assembly.py` — combines score-adjusted on-ice xG (equal split by actual on-ice counts — accounting identity exact at +0.000000), penalty component (v=0.2097 goals/drawn penalty), ixg stored separately. Orphan tripwire guards the roster join. **Headline validation: season-level R²=0.583 vs team goal differential, fitted to nothing; goals-per-win = 5.90.**
- `ep_extract.py` — **v3.5, 2026-10-08** (v3.1 reads league pages itself: the package's clean-up fails under pandas 3; v3.2 reads bios one player at a time with a 4-second pause (10 in v3.3-3.4); v3.4 reads bio pages itself, because the package's block check mistook "Belleville" for EP's block page and retried one player forever). Elite Prospects extraction (TopDownHockey_Scraper; cached, rate-limited, SQLite at `30_OUTPUT/ep_out/ep_prospects.db`). 34 leagues, seasons from 2006-07, a draft pass (`ep_draft_selections`, run 2026-09-28: 4,765 picks), bios for trade assets and every drafted player. **Full pull complete 2026-10-08:** 459,898 skater and 30,037 goalie league-season-team rows (679 and 677 of 680 league-seasons; the gaps are seasons EP does not have), 4,953 of 4,953 bios.
- `ep_nhl_bridge.py` — **v1.0, NEW 2026-09-28.** EP id to NHL id: draft year + overall pick (EP draft pages against NHL Records), plus PuckPedia's id pairs; names and birthdates as checks only. 2,232 of 2,233 agree with PuckPedia; writes `30_OUTPUT/ep_out/ep_nhl_bridge.csv`. Re-run 2026-10-09 with the bios: birthdates agree for 4,734 of 4,760 drafted players (the 26 others are the same players with typo'd dates). Proposal, not adopted.
- `slot_curve.py` + `future_pick_premium.py` — **v2.0 each, RECREATED 2026-09-28** (the July versions were not in git, Dropbox, the archive or any local transcript). Per-pick curve price and the unknown-slot conventions (D30); the pick-for-pick discount investigation, guarded on the recorded 119/56/39/35/17 sample. Writes `30_OUTPUT/future_pick_premium_diagnostics.csv`.
- `capspace_scraper.py` + `capspace_capwages_compare.py` — clause scrape + CapWages comparison. (In the project.)
- `capspace_capwages_finalize.py` — **built (2026-06-11), tested on a 48-player subset only, never run to completion.** This was Phase 2 of a two-stage CapWages-adjudicated workflow (compare -> manual XLSX review -> finalize) intended to produce `capspace_clauses_final.csv`. The full CapWages scrape + manual adjudication step was never launched. **Superseded** by the direct join script below — do not revive unless a more rigorous clause cross-validation pass is explicitly requested later.
- `capspace_validator.py` — **built and run (2026-06-11)**, not located as a standalone file in the project. Surfaced 4 WARN cases (data-quality disagreements, not parser bugs), resolved manually. Validation work is done; the file's absence from the project is not a gap.
- `parse_capfriendly_trades.py` — **not located.** Contingency parser feeding `trades.db`, off the critical path; do not block on it.

**External sources:** hockeystats.com/TopDownHockey (all player value + NHLe); cap-space.com (clauses, MIT GitLab, ID-keyed URLs); CapWages (clause cross-check); Elite Prospects (via TopDownHockey_Scraper); NHL JSON API (game-level); CapFriendly via Wayback (contingency -> trades.db).

**Pending / missing**
- ~~**`Reevaluation.pdf`**~~ — **RESOLVED 2026-07-28.** Thomas confirmed it has already been fully actioned outside the project record. Removed from the cloud root before the 2026-07-30 migration. No further action.
- **`Model_Review_Resolution_July_2026.md`** — the plain-language Stage-2-5 resolution document generated 2026-07-28 as a chat deliverable. **RESOLVED 2026-07-30.** Uploaded to Dropbox `40_DOCS/` during the file-system migration, and retained in the Claude project.
- ~~**Script and run-log staleness**~~ — **RESOLVED 2026-07-30 by the Dropbox migration.** The 2026-07-28 Drive survey found no `draft_yield_curve.py`/`.csv` newer than 2026-07-20, and no updated `skater_value_engine.py` / `rfa_terminal_value.py` reflecting either the 2026-07-27 Stage 1 fixes or the 2026-07-28 Stage 2-5 rebuild; both the cloud copies and the Claude-project mirror were two full review sessions behind. The migration resolved this by consolidating a single live copy of each script into `20_CODE/` and archiving the superseded duplicates. The audit was also more serious than the survey showed: the cloud held two competing script sets, and the stale set contained Dropbox conflict copies (`aging_curve (1).py`, `age_join (2).py`, and nine others). Six files in the Claude project were stale, four of them wrong rather than merely old, and all six were removed. **Standing replacement for this item:** run the `audit files` protocol in Section 12 rather than an ad hoc survey.
- ~~`capspace_clauses_final.csv`~~ — **abandoned, not pending.** Was the output of the two-phase CapWages-adjudicated finalize workflow (never run to completion); superseded by the direct join script, which produces `contract_season_spine.csv` / `contract_level_spine.csv` straight from `capspace_clauses.csv` via most-restrictive-clause collapse. P1 is effectively **closed** — the clause data is already joined and live in the spine.
- ~~Goaltender WAR integrated into the spine (P2).~~ Done 2026-06-30 (stale entry, struck 2026-09-28).
- Elite Prospects production pull — `ep_extract.py` v3.0 ready; draft pass run 2026-09-28; the league and bio passes are not yet run (P3).
- Goalie birthdates for 98 of 280 goalies (93 last seen before 2018) — blocks the goalie exit hazard on pre-valuation seasons. The NHL stats API goalie-bios endpoint returned 96 of the 98 (tested 2026-09-28); not yet wired in.
- Mid-season allocation model — **model chain BUILT and validated (2026-07-03); the allocation *application* (splitting back-test trades around trade dates using `player_game_value`) is the remaining step (Phase 4a-ii).**
- A saved file of the three notes-only regression findings (RESET floor, goalie slope + low YoY correlation, defence weakest fit).
- ~~NHLe slug crosswalk — generated, not yet verified.~~ **Verified 2026-09-28:** it is the league list inside `ep_extract.py`, and every slug matches a league name in `nhle_temporal.csv`.
- `trades.db` 2018-2022 spot-validation (contingency).
- ~~Data-quality note: `puckpedia_player_id` 17422~~ — **RESOLVED 2026-07-28.** It is **Stanislav Demin**, age 19, traded Vegas to Chicago on 2020-02-24 in the three-way Robin Lehner deal with Toronto. He is a non-roster prospect with no PuckPedia contract, which is why a contract-keyed export carries no name or EP id for him. Genuinely a one-off: of 1,503 trade rows carrying a `player_id`, exactly one has no name. Not a data defect — the prospect pillar showing up before the prospect pillar exists. Resolves itself at Phase 3b.

---
#### Experimental player-model rebuild → `50_REBUILD/` (2026-09-14/15)

**RETIRED 2026-10-02.** xNPV 1 (D33) was promoted into `20_CODE/`. The rest of the tree is in git at
7f91f0e and in `90_ARCHIVE/2026-10-02/50_REBUILD/` on the laptop, and the folder name is gitignored.
The section below is the record of the experiment.

**Status: experimental, isolated, nothing adopted into production.** The live chain in `20_CODE/`
is untouched and every locked decision stands. The rebuild lives in its own tree with its own
output and its own gitignore; writes are refused outside it by a path guard, so the separation is
enforced rather than promised.

**Built and guarded.** A frozen-information harness (`forecast_harness.py`, `information_set.py`),
one shared season table with a reproduction guard that matches the production loader on all 14,193
keys at zero difference (`player_season_table.py`), an ability forecast with a three-season window
and fitted decay (`ability_forecast.py`), an additive aging curve with a survivorship correction
(`aging_additive.py`), a participation model (`participation_model.py`), a signing-dated contract
price model and production currency (`contract_price_model.py`, `production_currency.py`), a
predictive-interval layer that turns any of those forecasts into a distribution over a season
(`predictive_interval.py`), and the runners that produced the reports in `40_DOCS/model_evidence/`.

**Review correction, 2026-09-15:** the reported 16.0%/43.6% error improvements and +0.999 to
-0.365 star-bias comparison use a flat 60/40 benchmark, not the live chain's aging and survival.
The original stress runner reproduces, but the independent review confirmed inconsistent
shortened-season rate/games units, unfitted participation horizons after year six, market fits
split by contract starts rather than signings, and incomplete harness sample guards. Historical
dollar illustrations also use future actual caps without discounting. The forecast-page seal
does not cover the market-selection runners. See `40_DOCS/model_evidence/reviews/Player_Rebuild_Candidate_Review_Codex.md`.
These findings take precedence over the earlier broad validation claims. No implementation was
changed; repaired development comparisons and the unbuilt simulation work must precede adoption.
Thirty variants remain registered in `40_DOCS/model_evidence/variant_register.csv`.

**Skater contract test corrected, 2026-09-23f.** Contract valuations now read contract state at
the signing (`attach_forecasts`, check 42).
- **The leader under-predicts priced contracts' first seasons by 12 points** (0.782 against 0.900).
- **Visible contract status at the signing** halves that and wins contract dollars in 1,999 of 2,000
  resamples (MAE slightly worse) ($3.533M -> $3.517M RMSE; bias -0.597 -> -0.549).
- **Recommendation reversed:** adopt it for the skater leader. [ADOPTED provisionally 2026-09-23g; see the entry at the top.]

Suite 42/42. See `40_DOCS/model_evidence/Skater_Contract_Test.md`.

**Skater contract-data test, 2026-09-23e.** The leader was compared with four matched versions
differing only in participation's contract inputs.
- **The skater export carries survival too**, more mildly than the goaltender one.
- **The period indicator does nothing** for skaters.
- **Visible contract status helps, consistently but trivially:** season WAR RMSE -0.05% (100%),
  dollar RMSE -$5k of $3.5M (91%).
- [WITHDRAWN 23f] **Recommendation:** keep the leader without contract inputs, pending Thomas.

See `40_DOCS/model_evidence/Skater_Contract_Test.md`.

**Goalie branch closed and frozen, 2026-09-23d.** Baseline adopted: production's ability forecast;
participation with no contract inputs (`PART_VARIANT = "none"`); trailing share; the pooled price
line with a goaltender level; shared control-year code.
- **On the baseline:** participation Brier 0.1958; price-line level 0.006882 (slope 33%); informed
  control value $1.05M on 21 contracts.
- **The dollar trade-off:** on one fixed line the baseline removes the dollar bias (-0.007) at a
  small cost in squared dollar error (32%).
- **The rest is sensitivities and deferred items**, all listed in
  `40_DOCS/model_evidence/Goalie_Branch_Baseline.md`.

Suite 41/41.

**Goalie participation replacement, inputs separated, 2026-09-23b.** Five specifications are
scored (`PART_VARIANTS`).
- **Every replacement for the export-membership signal wins** on participation and season WAR, and
  removes the confident-fifth over-prediction.
- **The observable definition's gain is its before/after-2018 period indicator** (period only: Brier
  0.1927, best); contract status alone does not separate from no contract inputs.
- **In contract dollars on one fixed line**, no replacement lowers squared error. Period only is
  worst there and best on bias.
- **Which replacement is an open decision.** Suite 41/41. See
  `40_DOCS/model_evidence/Goalie_Participation_Top.md`.

**Goalie participation over-confidence diagnosed, 2026-09-23.**
`run_goalie_participation_top.py` v1.0; `participation_model.py` v1.6 (`contract_state` option).
- **Cause:** the vendor contract export is a snapshot (every contract ends 2018 or later), so on
  early pages the contract columns encode survival. The model then read "known to the export" as
  "will play" for retired goaltenders.
- [CORRECTED 2026-09-23b: the gain is the before/after-2018 period indicator's, not contract
  information.] **Candidate, contract state only where observable:** it fixes the confident fifth (+0.096 ->
  +0.005). Brier falls 0.2056 -> 0.1940 and season WAR RMSE 2.073 -> 2.062, both in 100% of
  resamples.
- **In dollars, on one fixed line:** production's bias drops +0.57 -> +0.19 $M, but squared dollar
  error ties.
- **Not adopted;** a decision for Thomas. The skater contract features read the same export
  (flagged).

Suite 41/41.

**Goalie control-year review corrected, 2026-09-22i.** `run_goalie_control_years.py` v1.1.
- **Scoring:** both forecasts and the realised path are priced on one declared line (production's).
  On squared dollar error the forecasts cannot be separated (rate 44-46%); the rate forecast is
  better on absolute error and bias.
- **Calibration:** the randomized PIT (`predictive_interval.randomized_pit` / `mixture_pit`, check 40)
  replaces naive interval coverage, which the floor's lump inflates. "Band too wide" is withdrawn.
  Production's contract distribution sits too high, floor outcomes are under-predicted, and the
  conditional season band is calibrated [CORRECTED 2026-09-23: the pooled diagnostics did not detect
  miscalibration in the statistics tested; subgroups can still be off].
- **The component:** participation is over-confident in its top fifth (+0.096). It is the next goalie
  repair target.

Suite 40/40.

**Goalie control years, 2026-09-22h.** `run_goalie_control_years.py` v1.0 prices goaltender
control years and contract terms as dollar distributions, on production's forecast (the default)
and the rate decomposition (the sensitivity), reusing the skater control-year, band and simulation
code.
- **Control years:** deciding as you go is worth $1.07M / $1.16M per owning contract (21
  contracts, selected toward goaltenders with an NHL record); production's rule gives $0.13M.
- **Scored against realised dollars** on 133 ended terms: production's point valuation has the
  lowest squared error (6.859; not decisive), and the rate forecast's simulated value is the best
  calibrated.
- **The goalie band over-covers** (80% band 92–93%) and needs recalibrating before any simulated
  goalie premium is cited.
- **Two shared defects fixed:** goalie models now read their page on replay (check 38); the
  persistence fit is constrained inside its search (check 39). Skater outputs agree with their
  baselines to 1.2e-8.

Suite 39/39. See `40_DOCS/model_evidence/Goalie_Control_Years.md`.

**Goalie rate review repaired, 2026-09-22g.** The scored decomposition and the price runner now
share one conditional forecast, `ConditionalSeason` (`run_goalie_rate.py` v1.1,
`run_goalie_price_line.py` v2.4). Before this, their share-model fallbacks differed. The repair moves 8
contracts by at most 0.0076 WAR per season, and the price results are unchanged in conclusion
(level-only 0.008503; decomposed against production 67%; UFA ratio 0.81). Check 37 asserts consumer
parity on every development page and horizon 0-7. Suite 37/37. **Decided:** production's season
total is the default goalie season forecast and the decomposition a sensitivity. Squared error is
the primary score for expected-value forecasts, with MAE and bias by horizon and role alongside. WAR
accuracy is to be confirmed in expected dollars.

**Goalie rate forecast, 2026-09-22f.** `run_goalie_rate.py` v1.0; `run_goalie_price_line.py`
v2.3. WAR per 82 in a season he plays: his last three seasons pooled by games and recency, shrunk
toward a norm by the games behind them, k fitted per horizon (120-160 games next season; 600 to "no
weight" from three seasons out). It beats production's implied rate as a per-game forecast (games-
weighted error 3.903 against 4.157, 100%). **As a season forecast, production's shrunk total stays
more accurate** (MAE 1.432, RMSE 2.073, against 1.439-1.466 and 2.098-2.105) and ranks better at every
horizon. The rate x share x participation decomposition is **better calibrated** (bias +0.030 against
+0.096; mean absolute role-third bias 0.079 against 0.142). With a real rate the share model helps
squared error and still hurts absolute error. The role term in the norm adds nothing. In the price
line, the decomposed forecast gives level-only error 0.008503 against 0.008635 on 137 common contracts
(68%); the slope still fails (28%); the UFA ratio reads 0.81 against 0.73. The forecast choice is an
open decision; production stays the benchmark. Suite 36/36. See `40_DOCS/model_evidence/Goalie_Rate_Forecast.md`.

**Goalie participation repaired after review, 2026-09-22d.** `participation_model.py` v1.5,
`run_goalie_price_line.py` v2.2, new `run_contract_ablation.py` v1.0. **Singular designs:** when every
player the contract export knows is under contract, the two contract columns mirror each other and
the regularised logistic fit resolved the lost rank arbitrarily and platform-dependently -- the
inferred cause of the review's different figures. Redundant columns are now dropped in a fixed order.
Corrected goalie figures: participation Brier **0.2056** against 0.2470 flat; season WAR error 1.488 ->
**1.432**; pooled bias +0.096, not eliminated, causes unresolved. **Fifteen skater fits** in the
contract-using variants had the same defect; re-measured, the Phase 2 result that contract data
hurts the participation forecast shrinks from +0.45%..+0.98% to +0.03%..+0.27% of WAR error and is
**withdrawn in conclusion**; whether the leader should use contract data is an open decision. The
goalie price runner now **reads contract state at the signing** (95/205 contracts move; first season
predicted 0.822 against 0.761 played, a recorded calibration gap). Refitted: level only 0.007017,
slope wins 22%, whole-path UFA ratio 0.79 (it has read 1.07, 0.75, 0.79): specification provisional,
D7 not settled. Checks 34 rewritten and 35 added, both mutation-tested. Suite 35/35. See
`40_DOCS/model_evidence/Goalie_Participation.md` and the correction in `40_DOCS/model_evidence/Phase2_Participation.md`.

**Goalie participation, 2026-09-22b.** `run_goalie_participation.py` v1.1, with
`participation_model.py` v1.4 (`exclude`) and `ability_forecast._anchors(cols=...)` (skater output
byte-identical). Whether a goaltender plays and how much he plays if he does are modelled apart,
ability held at production's projector. **Age is excluded from both goalie models because its
availability is selected on the outcome**: goalie anchors with a birthdate play at 0.90 at every
horizon, those without at 0.56/0.26/0.12 at zero/three/five seasons, so the skater rule of dropping
ageless rows fitted survivors only and predicted about 0.87 everywhere. With age excluded:
participation predicted 0.580 against 0.553 observed (flat rate 0.641), Brier 0.2075 [0.2056 after the 22d rank fix] against 0.2470
(100% of goaltender-resamples); the share-of-schedule model beats the flat carry on played seasons
(0.1686 against 0.1801); season WAR error 1.488 -> **1.437** with the participation model and
trailing share. **The share model worsens season WAR** because production's projector is a season
total shrunk toward a starter-level average and cannot be split into rate x share -- backup bias
+0.13 -> +0.54 -- so a goalie rate forecast is needed before it can be used. The pooled bias did not
move (+0.100 -> +0.104) [CORRECTED 22d: not evidence the bias lies outside participation; causes unresolved]. The price line refitted on the updated forecast keeps the level-only result
(100%), makes the slope a coin flip (58%), and shows **the goaltender slope unstable**: whole-path
UFA ratio 1.07 -> 0.75 on a -0.003 WAR move in the average forecast. Specification provisional.
Suite 34/34. See `40_DOCS/model_evidence/Goalie_Participation.md`.

**Goalie price line corrected after review, 2026-09-22.** `run_goalie_price_line.py` v2.0. Two
conclusions withdrawn. (1) The first pass compared no goaltender terms against a goaltender level AND
slope; on the same 174 contracts a **level alone** gives 0.007457 mean absolute error against 0.007489
with the slope as well, better than no terms in 100% of goaltender-resamples, while adding the slope
wins only 10%. So goaltenders need a price adjustment, a different level delivers all of it, the
slope has not earned its place -- which is not evidence the slopes are equal -- and **D7 is not
settled**. (2) What was reported as dollars per win was the partial slope on the season average with
first-year production held fixed; defined as one more expected win in every season it is **$2.022M
for a skater against $2.167M for a goaltender** (UFA; $1.928M/$2.073M RFA), a ratio of 1.07 rather than
1.18, as changes in the fitted annual price before the floor and not contract values. Sample
corrected to 263 eligible -> 205 with a forecast -> 174 priced; every line uses the same expanding
quarterly scheme; and the +0.167 WAR participation figure is re-labelled an illustration of scale,
not a decomposition. Suite 33/33. **Goaltender price specification provisional**; participation next.
See `40_DOCS/model_evidence/Goalie_Price_Line.md`.

**The goalie price line, 2026-09-18b.** `run_goalie_price_line.py` v1.0 answers whether a goalie
win prices like a skater win, which decides whether goaltenders can sit on the project's single
scale. One censored line over both populations with a goaltender indicator and an interaction,
refitted at each signing quarter on contracts signed before it. On the last fit **a forecast win
from a goaltender prices at $0.96M against $0.82M from a skater, a ratio of 1.18**; across the
window 0.74 to 1.57, with the spread almost entirely in fits under 600 contracts and the ratio
settling between 0.87 and 1.22 from 900 on. Reported as a conditional association, never as the
price of a win: the two forecasts are built by different rules, so part of any slope difference is
that difference. **Held-out error on goaltender contracts says a goaltender does not belong on the
skaters' line unchanged** -- 0.0103 cap share with no goaltender terms against 0.0075 with them.
**[CORRECTED 2026-09-22]** A goaltender LEVEL alone achieves the same (0.007457 against 0.007489 with
the slope too), so the two-term claim and "one market with two terms" are withdrawn; D7 is not
settled; the sample is 263 -> 205 -> 174, not 266; and the $0.96M/$0.82M figures are partial slopes,
not dollars per win.
`contract_price_model.contract_sample` now takes a position group so both samples come off one
census. Suite 33/33, the new check verified by breaking it. Nothing adopted. See
`40_DOCS/model_evidence/Goalie_Price_Line.md`.

**Goalie comparison corrected after review, 2026-09-18.** Three findings, all fixed.
`run_goalie_bakeoff.py` v2.0 now **imports production's own `GoalieProjector`** rather than a
reimplementation of it: the first pass was built from a partial reading of the method and missed
production's absent games filter, its strict slot rule with a stale anchor for a goaltender with no
t-1 season, and the **0.650** shrinkage target for that returning population -- up to 2.28 WAR away
on a single goaltender. The paired bootstrap now keys on (page, goaltender, horizon); joining on
goaltender and horizon alone turned 3,683 intended pairs into 19,853 rows. And the ageing candidate
now uses age: it had taken the intercept of its own regression and applied one drift to everyone,
so adding twenty years to every subject moved nothing. **Corrected: production's projector is the
best forecast at 1.488 MAE and nothing beats it** -- the closest candidate is +0.003 and wins 34% of
resamples, so the earlier improvement claim is withdrawn. **The bias is a diagnostic and not an established defect**
[qualified after review]: production's +0.101 mean error carries a career-bootstrap interval of
-0.129 to +0.315 that contains zero, and the shared participation estimator predicts 64.1% of these
seasons played against 55.3% observed, a gap illustrated at +0.167 WAR (an illustration of scale,
not a decomposition) and carried by every candidate -- so the pooled error cannot be attributed to an ability forecast and no dollar price
should be moved to cancel it. Weighting by workload is the clear negative (+0.097, 0%). On ageing, the
"not identified" claim is **withdrawn**: fitted properly the age slope is negative on every page
(-0.005 to -0.088 per year of age) and it is the common DRIFT that flips sign (+0.117 to -0.106);
the slope still does not beat production (+0.065, 0%). Suite 32/32 with four reintroduced defects
caught. Nothing adopted. See `40_DOCS/model_evidence/Goalie_Bakeoff.md`.

**The goalie branch opens, 2026-09-17f.** `goalie_season_table.py` and `run_goalie_bakeoff.py`
v1.0. The goalie panel is built in the skater table's schema so the harness, information set and
scoring work on it unchanged: **1,560 goaltender-seasons, 280 goaltenders**, 82 a season against
roughly 700 skater-seasons, one WAR number with no component split, and a games share that measures
ROLE rather than availability (median 0.44; no goaltender in the panel has played 82 games, the
busiest being 77). Six candidates scored on the same grid with one shared participation estimator.
**Production's locked rule (50/30/20, keep 0.35, league average 2.189, flat) carries a +0.218 WAR
bias at every horizon**: the constant sits above the development window's own mean. Measuring the
average at the page removes most of it and 0.071 of the error (100% of goaltender-resamples);
fitting the kept weight gives 0.43 rather than 0.35 and another 0.020. Workload weighting does
nothing (78%). The flat carry survives, but the age term it would replace is **not identified** --
the fitted average change flips sign from +0.117 on the 2015 page to -0.106 on 2021, which is the
Phase 3 survivorship problem on a twelfth of the sample, so flat is defensible because ageing
cannot be measured here rather than because it was ruled out. Suite 30/30 with both new checks
verified by deliberate breakage. Nothing adopted; no price, no dollars. See
`40_DOCS/model_evidence/Goalie_Bakeoff.md`.

**Control-year repair after review, 2026-09-17d.** Four findings, all fixed. Ownership now rests
on **eligibility alone** rather than the export's realised expiry label, which records a club
declining to qualify a player years after the signing being valued; the sample goes from 252
contracts to **398**, and the eligibility year is audited against the age-27 rule (89.3% exact, 130
earlier via accrued seasons, none later) and bounded by pricing the whole sample again on the age
rule alone (+$0.026M a contract). The informed rule now conditions only on the misses of seasons the
player actually **played**, integrating the unobserved ones out; conditioning on all of them had
moved the first control year's decision on 188 of 252 contracts. The qualifying-offer BANDS are now
dated like the floor, so a 2021 signing pricing a 2026 control year sees the pre-2026 regime. And
the rule set is now six rules differing one change at a time, so **the value of information is
$0.066M a contract**, not the $0.266M first reported -- that figure compared pricing the mean
against averaging the price, deciding in advance against deciding on the path, and stopping at the
first loss against counting later years, all at once, and is withdrawn. Being able to walk away at
all is worth **$0.422M**, six times the information. Production's own terminal value reads the same
expiry label (130 of the 187 zero-terminal contracts carry one of the two labels it zeroes outright: 97 "UFA no QO", 33 plain "UFA"), which is flagged as a finding about
production. Suite 28/28 with each defect reintroduced and caught. See
`40_DOCS/model_evidence/Control_Years.md`.

**The RFA walk-away and the control years, 2026-09-17.** `control_years.py` and
`run_control_years.py` v1.0 price the seasons a club holds after a contract expires with the player
still restricted: 252 of 1,217 development contracts, mostly one- and two-year deals. Control is a
right, so it is priced as a stopping rule on drawn paths under four rules differing only in what the
club may know -- take every year (-$0.556M on one control year), decide the whole schedule in
advance off the point projection as production does (+$0.079M), decide each year on what the path
has shown so far (+$0.190M), or know the whole path (+$0.367M). Across all 252: 0.136 / 0.451 /
**0.716** / 0.950 $M. **Deciding as you go is worth $0.266M a contract over deciding in advance**,
which is the part of the asset a point valuation cannot reach. The informed rule uses the
simulation's own fitted persistence to update the forecast on realised misses, integrated through
the empirical shape, and conditions participation on the current state; it is asserted to move not
at all when every season from the decision onward is redrawn. The ceiling is the best prefix, not
stopping at the first loss, because walking away is final. Offer bands reimplemented in this tree
and checked against production's at $0.00 on 4,000 cases; the league minimum is now dated like the
cap ceiling and carries the published 2026-29 schedule. Known approximation: the offer's base
salary is the contract average rather than the final year's salary (155 of 593 measurable contracts
have a higher final salary, 90th percentile 1.10), which makes the offer too cheap and the right too
valuable. Suite 28/28, the three new checks each verified by deliberate breakage. Nothing adopted;
the control value sits beside the contract's surplus rather than inside it. See
`40_DOCS/model_evidence/Control_Years.md`.

**Valuation integration and production reconciliation review, 2026-09-16 (repaired
2026-09-17):** reviewed `bc724e5` in isolation. The integration table builds and the raw
cross-model comparison reproduces; the reconciliation was not ready to close. Three findings,
all now repaired. (1) The reported "survival effect" also removed discounting, because
production's `surplus_no_survival` is undiscounted surplus plus terminal value at its own
reference date; the negative effects it produced were the warning. Rebuilt from production's
per-season detail with cost, discounting and terminal value held, the hazard is worth +$0.86M at
four years, +$1.69M at six, +$1.67M at seven and +$2.29M at eight, against gaps of $5.03M,
$15.86M, $24.61M and $33.63M. **The supported claim is only that the exit hazard alone does not
explain the long-contract gap**; the earlier claim that the gap lives on the value side is
withdrawn. (2) Contract IDs alone do not establish the same asset at the same date: production's
sweep labels output with the ID it requested and its engine can value another (10 rows), and the
two sides also differ on season count (3), terminal control value (185), cost by more than 10%
(46) and valuation versus signing year (240); 912 of 1,141 pass the four asset tests, of which
217 have a valuation year away from the signing year, leaving 695 -- not "comparable on every
test", and 17 of the 22 eight-year contracts carry the date flag. Flags and reasons are written
per row. (3) The integration's guards accepted mutated inputs: a $1M
shift in every simulated point surplus, a duplicated production contract, and reserved start
years all passed. `run_valuation_integration.py` v1.2 and the new
`run_production_reconciliation.py` close all three. A second review pass (`f452cd7`) confirmed
the corrected hazard effects contract by contract to within $4e-09 and found two residual items,
both now fixed in v1.2 of the reconciler: the hazard arithmetic mixed fresh engine details with
saved spine totals (a $1M shift in the saved totals alone produced 1,043 negative effects, printed
as a count and not failed), and the 912-row group was labelled "comparable on every test" when it
does not include the date flag. Term-group means account for 84.8% of
the squared variation in the dollar gap. The independently regenerated `goalie_value_spine_v2.csv`
hashes to the locked `55c935dd...` in the reviewer's checkout, so the container-local
`7e481bf4...` is unexplained and the float-formatting guess is withdrawn. See
`40_DOCS/model_evidence/reviews/Valuation_Integration_Review_Codex.md` and
`40_DOCS/model_evidence/Production_Reconciliation.md`. No production code or source input was changed.

**RFA control-year review, 2026-09-17:** reviewed `61c62bc` in isolation.
Full suite passes 28/28 and main values reproduce on 252 contracts (declared $0.451M,
informed $0.716M, oracle $0.950M). Item remains open: signing-date ownership excludes
101 later no-QO outcomes; informed policy reads latent performance shocks during missed
seasons (hidden-history intervention changes decisions in 188/252 contracts); future
QO bands enter contract 6876's 2021 valuation; and the myopic stopping/point-price
baseline comparison does not isolate information value or optimal continuation.
Repair dated eligibility, observation conditioning and QO vintage; implement continuation
or label a myopic policy, and compare like valuation rules before claiming an information
premium. Correct salary-approximation direction language (155 above, 17 below; broader
593-record sample). See `40_DOCS/model_evidence/reviews/Control_Years_Review_Codex.md`. Previous
simulation/reconciliation closures remain in scope. No production/candidate model
patch, adoption or merge; sources untouched and generated evidence ignored.

**RFA control-year repair review, 2026-09-17:** verified `fc4190d` in isolation.
Reproduced 28/28 checks and 398 contracts; declared/informed/oracle means
$0.636647M/$0.704391M/$0.903579M. All four old-defect mutations are caught;
hidden missed-season interventions now move nothing. Targeted filter, observation,
historical-QO, and matched-pricing repairs are verified. Proceed with further
prototype development, with scope corrected: the policy counts expected later
profits but omits the option to learn and stop later. A Gaussian two-season example
returns zero under the implemented rule versus 0.12336 under a feasible informed
rule. The $67,745 gain is specific to these policies; $838 does not measure the
full continuation option. Age-only sensitivity is $25,867 on common draws, close
to the reported $26,318; 356 unchanged windows are now identical. It is not a bound
on historical eligibility bias. Correct stale salary/front-loading prose and
production-zero counts (97 no-QO plus 33 plain UFA, not 130 no-QO). Before adoption,
resolve historically admissible eligibility, offer costs, and policy scope; retain
remaining goalie/joint-path/dollar-scoring/back-test work. See
`40_DOCS/model_evidence/reviews/Control_Years_Repair_Review_Codex.md`. No candidate merge,
production edits or adoption. Earlier simulator/reconciliation closures stand.

---

**Goalie branch review, 2026-09-17:** reviewed `08731eb`, including `b36a738`.
RFA corrections verified: 356 unchanged windows exactly equal; salary coverage
339 with 221/110/8; approximate-policy and sensitivity limits disclosed. Prior
RFA prototype clearance stands. Goalie panel and table reproduce: 1,560 seasons,
280 goalies, six rules with 3,683 cells each, full suite 30/30. Three corrections
precede forecast selection: the production-labelled rule excludes low-GP priors,
changes gap handling, and omits the 0.650 stale-history target; bootstrap omits
page and expands 3,683 pairs to 19,853; the aging challenger applies a common
intercept drift and discards the age slope. Actual production projector through
the shared participation estimator has MAE 1.48784 versus fitted candidate
1.49123; difference +0.00339, goalie-cluster 95% interval [-0.01516,+0.02206].
No decisive improvement over production. Corrected workload bootstrap win share
37.5%, not 78%. Adding 20 years to subjects changes the age candidate by zero.
Retain panel; correct benchmark/pairing and narrow aging claims before choosing
what enters the goalie price line. See `40_DOCS/model_evidence/reviews/Goalie_Branch_Review_Codex.md`.
No candidate merge, adoption, production edit, or confirmatory-page access. Earlier
simulation/reconciliation closures and remaining Phase 5 limitations stand.

---

**Goalie price-line review, 2026-09-22:** reviewed `16d1d5f` in isolation.
Original run and 33/33 checks reproduce; all 52 captured executed fits converge,
and both check-33 mutations are caught. Two corrections precede price-specification
closure: the missing level-only challenger matches the gain on the same 174 goalie
contracts (MAE .007456 versus .007489 with both terms), so a separate goalie slope
is not established; reported dollar-per-win levels omit first-year and RFA effects.
Last-fit UFA +1 expected win in each season changes latent annual price by
$2.022M/$2.167M for skaters/goalies, versus the reported first-year-fixed partial
slopes $.819M/$.964M. Interaction remains a conditional contrast; table levels and
ratios need the forecast-change definition. Development goalie sample is 263
eligible, 205 forecast-attached, 174 pooled-priced. All fits use expanding samples
at quarterly cutoffs; goalie-only prices five under the chosen 200-row minimum.
See `40_DOCS/model_evidence/reviews/Goalie_Price_Line_Review_Codex.md`. Participation work may
proceed with price specification provisional; do not treat two terms as settled D7.
Bias diagnostic is qualified, but its +.167 calculation is illustrative, not an
identified decomposition. Prior forecast/RFA/simulator/reconciliation closures stand.
No model edits, candidate merge, adoption, or confirmatory market scoring.

**Goalie participation review open, 2026-09-22:** reviewed `6e9286e` in isolation.
34/34 passes, and participation improves Brier and WAR error, but exact figures
differ (Brier .2101 vs reported .2075; WAR MAE 1.446 vs 1.437, concentrated at h2).
Contract price consumer uses July page status instead of actual signing-date
status; correcting only prediction-date features changes 92/205 contracts.
Check 34 misses a constant participation predictor and compares identical filtered
inputs for share dating. Annual runner independently ignores future mutations.
Withdraw the claim that remaining WAR bias is proven unrelated to participation.
Repair the date path and guard, reconcile the numerical differences, then rerun
price comparisons. Specification and D7 remain provisional; rate forecasting is
an experiment, not adoption. See `40_DOCS/model_evidence/reviews/Goalie_Participation_Review_Codex.md`.
Earlier review closures stand. No candidate merge or model edits.

**Goalie rate review open, 2026-09-22:** reviewed `0bec937` in isolation.
36/36 passes and published rate/season/price comparisons reproduce. One P2 repair:
price consumer and scored FlatShare arm use different trailing-share fallbacks
when a horizon has no share fit. 435 conditional forecast cells differ; aligning
paths changes 8/165 contract forecasts, maximum .00760 WAR per season. Price
level-only MAE .008503 becomes .008504 on the same 137 contracts; conclusion holds.
Share a conditional-forecast rule and add consumer parity guard before closure.
Production remains the stronger season point benchmark (RMSE 2.073 vs 2.099 for
rate/share); carry rate as sensitivity. Squared error primary for means, alongside
MAE, subgroup bias and dollar/distribution validation. Weighted rate targets and
joint rate/workload assumptions need explicit definition. Pricing and D7 provisional.
See `40_DOCS/model_evidence/reviews/Goalie_Rate_Review_Codex.md`. Prior closures stand; no adoption,
model changes or candidate merge.

**Goalie control-year review open, 2026-09-22:** independently reviewed `088546f`.
39/39 checks pass; old replay and persistence mutants both fail. Control and term
figures reproduce. Two evaluation corrections remain: common realised-dollar
target across forecast arms (current targets differ by $0.514M on average), and
coverage tests accounting for the salary-floor and non-participation masses.
Matched-currency production bootstrap advantage is 53.7-55.6%, not 64%; its own
simulated 80% intervals cover 89.55% of its draws versus 93.23% of outcomes.
Production's central interval still merits investigation. Do not narrow bands
from nominal coverage alone. Keep production default/rate sensitivity provisional.
See `40_DOCS/model_evidence/reviews/Goalie_Control_Years_Review_Codex.md`. Prior closures stand;
no implementation edits, merge or adoption. Phase 5 remains open.

**Goalie participation snapshot review open, 2026-09-22:** reviewed `c4ddcf0`.
41/41 checks pass; season and fixed-currency dollar results reproduce. Default
contract-dollar outputs match the preceding run exactly. One P2 finding before
adoption: the replacement unknown flag is a before/after-2018 indicator. Keeping
only that indicator yields Brier .192665 versus proposed .194038, and wins 91.2%
of career resamples; WAR error is essentially tied. Contract status alone gives
.195583 versus .195769 without either input. Add these intermediate comparisons
and withdraw attribution of the extra gain to contract information before choosing
a specification. Removing old export-membership bias remains supported. No
candidate adopted; previous evaluation closures stand. See
`40_DOCS/model_evidence/reviews/Goalie_Participation_Top_Review_Codex.md`.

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

**Predictive uncertainty and the leakage battery, 2026-09-15c.** The forecast now states a
range, which the harness has been scoring since it was written and finding empty every run. The
distribution is a mixture: a lump of probability on exactly zero for the seasons a player spends
out of the league, and a fitted spread around the conditional forecast for the seasons he plays.
The spread is fitted rolling, by replaying the model on pages whose outcome seasons had all
finished before the decision date; scale is a line in the size of the forecast fitted per season
ahead, shape is the empirical distribution of the scaled misses. `run_uncertainty.py` reports
coverage and width by horizon and by subgroup within horizon; `run_leakage_tests.py` runs five
tests, four of them about look-ahead. The new tests all pass with the largest change to any
forecast or band exactly zero, including the one the previous spot check could not do: handing
the model the whole source and relying on its own outcome-window rule rather than on the
harness's filter. Three guards (18-20) are added to the reviewer's suite, one of them on the
interval layer itself, because it is the first component in the tree that reads outcomes at fit
time. **Run on the full table** (98.3% age coverage, 32,946 replayed misses, 40,510 scored rows), then
**revised after independent review**. The aggregate calibration is good: the 80% band holds 82-84%
of seasons at every horizon and the 90% band holds 91-92%, both erring slightly wide. **The
subgroups are where the work is, and they fail on the two populations the project already knows
are weakest.** At the stated 80% the 3+ tier falls from 0.847 at the valuation season to 0.608
five seasons out and the 22-and-under band runs 0.761 to 0.663, while the 34-and-over band
over-covers to 0.977; 18.5% of played star seasons at five out finish above their own page's 95th
percentile, where 5% is intended. Two causes are visible in the misses -- a star middle at +0.51
against the band's own -0.11, which points at the star residual, and star and young right tails at
+3.64 and +3.55 against a pooled +2.56, which points at the band -- and **the share carried by
each is not established**, because the diagnostic conditions on playing while coverage includes
non-participation. **The band was not widened**: that would hide a known bias behind a bigger
interval. The review also found and this branch fixed a sensitivity test that refitted while
claiming not to (reversing its headline), a residual diagnostic that used the last page's
calibrator for every page, and a predictive distribution whose mean sat up to 0.23 wins above the
point forecast because the shape was never centred -- the last of these passed every existing
guard. Report:
`40_DOCS/model_evidence/Predictive_Uncertainty_and_Leakage.md`; review:
`40_DOCS/model_evidence/reviews/Uncertainty_Implementation_Review_Codex.md`.

**An aggregate contract simulator (2026-09-16d, revised after review). Phase 5 is NOT closed.**
`npv_simulation.py` draws career paths: participation as a two-state chain that allows a return and
reproduces the model's marginals exactly, and the forecast's miss correlated across seasons through
a Gaussian copula that leaves each season's fitted shape untouched. The review found the runner
using a 2025 calibration -- holding outcomes through 2024 -- for all 1,217 earlier contracts, a
look-ahead in the only part of the chain that reads outcomes; each contract now uses its own page
and **check 25** enforces it by corrupting the future and requiring every calibrated quantity to be
bit-identical. It also found rank correlations handed to the normal draws without the
rank-to-Gaussian conversion (0.427 asked, 0.410 delivered), now inverted and tested analytically
rather than by Monte Carlo. Returns are modelled rather than excluded on a non-sequitur. Holding
after the fixes: the identity at $1.49e-08 against `ProductionCurrency.value` on 300 contracts;
averaging path values worth +$0.19M on the average contract, concentrated where the league minimum
binds; an eight-year cohort averaging $11.0M of within-contract sd around $5.5M with a 38% chance
of losing money. **228 of 1,217 contracts change sign**; the fixed-tier means do not. Still absent:
RFA walk-away and control years, goalies, dollar reconciliation. Report:
`40_DOCS/model_evidence/NPV_Simulation.md`; review: `40_DOCS/model_evidence/reviews/NPV_Simulation_Review_Codex.md`.
Suite 25/0/0. Nothing adopted.

**Review stage closed, component variant repaired (2026-09-16c).** The independent reviewer closed
the coverage-and-valuation review at `e14e873`. The first item on its next-work list is done:
`A2AgingParticipationImputed` raised `AttributeError` because the component model's overriding
training-pair builder was a copy of the base one with the three lines recording the fitted
horizons dropped. Those lines now live in one `_record_fitted_horizons` that both builders call,
and `BaseModel.fit` initialises `fitted_horizons_ = None` -- the convention `_guard_horizons`
already read -- so an unrecorded range fails visibly instead of downstream. New check 23 fits and
queries **all 34 registered variants**; suite is **23 passed, 0 skipped, 0 failed**. Remaining
work: the joint simulation, valuation integration and dollar reconciliation, then the back-test
with its grouping rule and protocol declared in advance.

**Valuation sensitivity on a declared fixed grouping (2026-09-16, revised after review).** Same
1,217 development contracts under five forecasts, from production's own projection and survival
(imported through the adapter and priced through THIS tree's currency, which is not the production
contract-NPV chain's output) to the adopted candidate. Groups cut once on the candidate's forecast
and applied to every column. **Every group keeps its sign in all five columns and the ordering is
identical in all five**; contract by contract the models correlate 0.974-0.988 and agree on sign
for 88-97%. The earlier report's "top tier flips sign" was an artifact of per-column tier
membership (51, 68, 18, 19, 18 contracts) and is withdrawn. **The magnitude is still unsettled**:
the top group runs -1.74 to -4.55 $M on 18 contracts with no uncertainty estimate. Participation,
tested properly by pinning the probability of playing to one while holding the imputed aging,
moves the top group to -1.910 or -1.592; signs and ordering survive, but "calibration is
immaterial" is withdrawn. Sample loss is at the **price fit**, not the forecast horizon (438 at
attachment, 241 at the price fit). Report: `40_DOCS/model_evidence/Valuation_Sensitivity.md`; review:
`40_DOCS/model_evidence/reviews/Valuation_Sensitivity_Review_Codex.md`. Nothing adopted.

**Subgroup miscalibration: measured, causes unresolved (2026-09-16, revised after fact check).**
Nominal 80% ranges hold 82-84% of outcomes overall, **61% for the 3+ tier five seasons out and 66%
for players 22 and under**; 18.5% of played star seasons five out exceed their own page's 95th
percentile against an intended 5%; participation probabilities are miscalibrated for those groups.
A common-unit accounting that closes puts the stars' bias mostly in the **rate** (-0.680 of -0.866
five out) and identifies **games played** as a substantial error source nothing had remarked on
(the largest single component of the young players' bias three seasons out). **The respective
roles of participation, games, rate and selection are unresolved**, and the diagnostic's earlier
causal reading was fact-checked and largely withdrawn -- nine claims, listed in the report's
section 5, including the "ceiling" framing that the rest rested on. The loop is closed
deliberately: repeated adjustments to one development sample cannot separate these causes. Report:
`40_DOCS/model_evidence/Coverage_Decomposition.md`; review:
`40_DOCS/model_evidence/reviews/Coverage_Decomposition_Review_Codex.md`. Nothing adopted.

**The cap path, 2026-09-15c.** The rebuild's ceiling table gains 2026-27 at $104.0M, confirmed,
with the 2025-01-31 announcement date enforced in both directions. 2027-28 stays out because the
figure in circulation is an estimate; production carries it as $113.5M and the discrepancy is in
the flags, inert under D11 until a 2027-28 page exists.

**Decisions taken inside the tree only.** Term-in for the production currency (Thomas,
2026-09-15). One shared price line for restricted and unrestricted free agents — D7's locked answer
survived a test on signing-dated forecasts. Neither is adopted into production.

**The two candidate anchors have not been separated.** The calibrated total and the component model
are within 1.1% at every horizon, tie at the valuation season, and are within 0.002 wins of each
other on the star tier. The criterion that would separate them is dollar error on a contract, which
needs the back-test.

#### Work queue → WORK_QUEUE.md

Moved 2026-09-09 (v3.2). The phase-sequenced list of yet-to-do work now lives in **`00_STATE/WORK_QUEUE.md`**. Pillar-level detail stays in `01_Draft_Model_Sequence.md`, `02_Prospect_Model_Sequence.md`, `03_Player_Market_Model_Sequence.md`, and `04_Discount_Heterogeneity_Sequence.md` (added 2026-09-14; a back-test extension rather than a pillar, and gated on 01 and 02).

---

#### Regression results (locked — build on these, do not re-derive)

- **SUPERSEDED 2026-07-05 — see Phase 1b decisions D6-D9 above.** The items below marked *(superseded)* came from a regression that, undocumented, pooled goalies into the skater sample. They are kept for audit trail, not for use.

- **THE 2026-07-05 RATE BELOW IS ITSELF SUPERSEDED, TWICE OVER — see the current rate at the bottom of this section.** It was first refit under D20 (COVID proration, alpha=0.01831864/beta=0.01924854, same n=2,349), then replaced entirely 2026-07-28 by the review Stage 3 rate (left-censored, position-interaction, no length term). Kept here for audit-trail continuity only.

- **NEW LOCKED skater rate (2026-07-05, SUPERSEDED — see above):** one pooled market (RFA+UFA skaters, no split — see D7), estimated on 2018-2025 contract starts (D8), no era regime (D9). **alpha = 0.0184516 (1.845% cap), beta = 0.0202139 (2.0214% cap per WAR) — ≈$1.93M per WAR at the 2025-26 ceiling. R-squared = 0.4638, n = 2,349.** Refit under D20 to alpha=0.01831864/beta=0.01924854 (COVID proration; same n and R² order of magnitude). **Both figures are now historical — see the current rate below.**
- **RFA vs UFA distinct *(superseded)*:** baseline **F=3.63, p=0.0266** — did NOT survive goalie removal. Skater-only: **F=0.12, p=0.887** — not statistically distinct. See D7.
- **Headline R-squared (WAR-only): 0.39-0.43** *(superseded, goalie-pooled)*. Skater-only headline is now **R-squared = 0.4638** (see NEW LOCKED rate above). Full-controls R-squared of 0.74 remains suspect for the same reason flagged previously — largely contract length acting as a quality proxy (length alone ~66% of cap-share variance; length-WAR r~0.49-0.51) — not re-tested on the skater-only sample yet.
- **Data correction:** `true_start_year = end_year - length + 1` (PuckPedia stores first season for completed contracts, last season for active long-term deals). Fixed ~433 active contracts; narrowed the RFA/UFA slope gap 18% -> 11% *(pre-goalie-removal finding; gap is now ~0% per D7)*.
- **Regimes *(superseded)*:** flat-cap era (2020-2022) previously read as the only structural break (Chow). On the skater-only, 2018+ sample this mostly does not hold: 2018-19 vs flat-cap p=0.75 (no break); only a marginal post-2023 cheapening survives (p=0.044), treated as noise (D9). The old finding was partly an artifact of the thin, selected 2015-2017 tail (see D8).
- **Form:** Ramsey RESET rejects linearity, but it traces to a **floor effect below WAR ~0.1-0.3**, not a WAR-squared term. *[notes-only, not re-tested on the new sample]*
- **RFA extensions** command lower cap-share — a certainty discount, not a growth premium. *[notes-only, not re-tested on the new sample]*
- **Goalies:** near-zero YoY WAR correlation **among established goalies at contract signing** (**r=0.079**, GP>=10 in both lookback seasons, n=220, contracts 2015-2026) vs 0.557 for skaters in the same contract-anchored comparison; goalie WAR slope ~half the skater slope (superseded — see re-derived rate below). *[notes-only]* Goalie baseline R-squared=0.456 vs skater 0.480 (a different spec from the 0.39-0.43 UFA/RFA split, and using the OLD 60/40 weighting — see re-derived rate below) — goalies are not dragging the fit; the issue is **predictability, not fit**.
- **Defence** contracts have the weakest fit (baseline R-squared=0.295). *[notes-only]*
- **RFA terminal value:** use the WAR-only coefficient (remaining RFA years are not expected contract length, so the length coefficient would mechanically inflate cost).
- **Goalie trailing-WAR weighting for the NPV projection (resolved 2026-06-30):** the r=0.079 figure above is contract-signing-anchored and answers a different question than "how should the model weight trailing seasons for any goaltender that shows up in a trade." Full-panel test (every consecutive goalie-season pair, 2007-08 to 2025-26): t-1 alone gives r=0.303 unfiltered (n=1200), r=0.209 at GP>=20 (n=776). Tested 12 weighting schemes across t-1/t-2/t-3; **50/30/20 (t-1/t-2/t-3) wins** (r=0.335 unfiltered n=783, r=0.257 at GP>=20 n=458), best under both sample restrictions, though all multi-season blends cluster within a few thousandths of each other so the exact split is not sharply identified. **Locked weighting: 50/30/20**, with a fallback cascade — 60/40 t-1/t-2 with two consecutive priors, t-1 alone (flagged low-confidence) with one, league-replacement level for rookies with no NHL history. Reconstructed the original r=0.079 methodology independently (n=220, r=0.093) — confirms this is not a bug; the gap is sample selection (contract-signing-anchored, established-only vs the full career panel), driven by goalie playing time being endogenous to perceived quality (weaker goalies get benched, stronger ones start more), which inflates the naive full-panel correlation.
- **Goalie shrinkage lambda (resolved 2026-06-30):** estimated via 5-fold player-split cross-validation (mirrors the skater aging-curve lock), blending the trailing-WAR projection with league-average goalie WAR (2.19). Result: lambda=0.55 unfiltered, **lambda=0.65 at GP>=20 (LOCKED, stable across 6 random seeds)**. **LABEL CORRECTION (2026-07-05, D19):** lambda here is the weight on the LEAGUE AVERAGE, not on trailing WAR — goalies KEEP 0.35 of trailing (shrink 0.65 toward the mean), which is HARDER shrinkage than skaters' kept-0.55, not "surprisingly close to" it. The original "close to the skater 0.55, explained by goalie WAR's ~2x spread" gloss inverted the comparison; the true a-priori-expected story is that goalies' weaker year-to-year signal earns heavier shrinkage. The locked NUMBER (0.65 toward the mean) is unchanged and the shipped `goalie_value_spine.csv` was always correct — only the narrative wording was wrong. Verified: spine `shrunk_projection` backs out kept=0.35 exactly; head-to-head on 645 goalie-seasons, kept-0.35 beats kept-0.65 (MAE 2.084 vs 2.131). Uses a flat league-average target, not age-conditioned (goalie birthdate coverage 64%).
- **Goalie dollar rate, re-derived 2026-06-30:** the old ~half-skater-slope/R-squared=0.456 figures used the flat 60/40 skater weighting, predating the goalie-specific finding above. Re-estimated using the SAME 50/30/20 cascade as input: n=350 (goaltender contracts 2015-2026), intercept=1.398% cap-share (replacement cost, ~$1.34M at 2025-26 cap), slope=1.097% cap-share per WAR (~$1.05M per WAR), **R-squared=0.526** (up from 0.456). Confirmed the gain is from the weighting scheme, not sample composition, by testing both schemes on the identical n=350 sample (old 60/40: R-squared=0.488; new: 0.526). **Unaffected by the 2026-07-28 skater rate rebuild — goalies keep their own rate throughout.**

- **CURRENT LOCKED SKATER RATE (2026-07-28, review Stage 3 — supersedes both entries above):** left-censored (Tobit) maximum-likelihood fit, same n=2,349 sample, no contract-length term (Stage 2 found none belongs — see the Player Model Review Stages 2-5 block in Resolved Decisions). **Intercept alpha=0.0132478230 (1.325% cap, $1.265M at the 2025-26 ceiling) shared by both positions. Slope beta=0.0212322891 (2.123% cap/win, $2.028M/win) for forwards; defencemen carry an additional beta_d_add=0.0028702824 (0.287% cap/win), for a combined 2.410% cap/win ($2.302M/win).** Residual scale sigma=0.02276380 (Tobit reports this in place of an OLS R²). The straight-line, censored, position-interaction specification beat a nonlinear (bent) curve on out-of-sample prediction despite the bent curve fitting better in-sample — bent curve rejected. **This is the rate now in force for every skater valuation, and the one the draft-pick curve was rebuilt against (see D22-D27 above).** Locally re-run and confirmed 2026-09-09 — the verification gap this line used to flag is closed; see the Resolved Decisions verification-gap entry.

---
