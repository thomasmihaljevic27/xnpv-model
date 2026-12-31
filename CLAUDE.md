# CLAUDE.md — xNPV Model

## What this is

A Master's economics thesis building a net-present-value framework that prices three NHL
trade-asset classes (rostered players, draft picks, non-roster prospects) on one common scale,
projected surplus value in dollars, then back-tests historical trades against realized outcomes
to find categories of systematic mispricing. The cross-asset integration onto a single currency
is the contribution. Audience is an econometrics supervisor who weighs identification issues
(circularity, look-ahead bias, selection bias) above all other concerns.

## Current state, and how stale it is

State lives in four version-controlled files in `00_STATE/`, plus a per-session log:

- **`PROJECT_STATE.md`** — the anchor: objective, model spec, current build state, the
  data/scripts inventory, locked regression results, per-pillar status, file-management protocol.
- **`WORK_QUEUE.md`** — the phase-sequenced list of yet-to-do work.
- **`DECISIONS.md`** — the locked decision record (D1–D27 and the review-stage items) and the
  running change log for all four state files.
- **`STANDING_FLAGS.md`** — Karl's identification axes, the triaged open questions, the
  original-conflicts resolution record.
- **`MODEL_DIRECTIVES.md`** (new 2026-10-04) — Thomas's explicit model directives, the investigate list,
  the open decisions, and the plan of record (the order of work). The model must match it; read it
  before changing any model code, and change nothing in it without Thomas's say.
- **`sessions/YYYY-MM-DD[letter].md`** — one file per working session, beat-by-beat: what was
  discussed, decided, done, which artifacts were touched, and any thread left without a
  follow-up. `git log 00_STATE/ 20_CODE/` is the mechanical second copy of that history.

All four share `PROJECT_STATE.md`'s Generated / Refresh-due dates and its staleness trigger.
As of the 2026-10-14 refresh (PROJECT_STATE v3.4, "Current state" and "Model as built"): skater and goalie
contracts are priced on xNPV 1 with the five player directives built; the draft pick curve and the traded-pick
values are built, with the arbitration cost for control seasons adopted on both sides (2026-10-13); the
prospect model is built (2026-10-14: slot, production adjusted to NHL terms and age, undrafted players on NHL
contracts with the slot at zero, `prospect_values.py`), each addition Thomas's. As of the 2026-12-30 refresh (PROJECT_STATE
v3.9): the model in force is `30_OUTPUT/_model_2026-12-30` on the desktop, and all four chapters carry it. The work is the write-up for Karl.
As of 2026-12-31 every tracked change in the four chapters is accepted and they are ready for Thomas to send. Next is the one document Karl asked for, with an
introduction, a literature review and a conclusion (WORK_QUEUE 4 to 4d); the merge waits for Thomas's go-ahead.
The Word files are the chapters: edit them, not the builders, which are behind. Each chapter's status is in PROJECT_STATE's "Current state" and
what to do next in WORK_QUEUE's top block. `Thesis Draft.docx` waits until the chapters are signed off (Thomas, 2026-12-23).
Built 2026-10-15: drafted players who died before reaching the NHL are left out of every fit (`deceased_draftees.py`), and
the prospect model has no age-removed version (age centred at 18; `prospect_values.py` v1.7).
Built 2026-10-14: every age the model reads follows the CBA (September 15; drafted players' signing ages in the
year they signed), the arbitration price is consistent with the forecast, and the 60/40 checks are retired.
Built 2026-10-20: every script dates a contract by one rule (`contract_source.contract_terms`: a bought-out deal at its
own first season, its full signed term counted until the buyout is known); the model charges PuckPedia's cap hit
(`model_cap_hit`); the market value regression is re-locked; the back-test's three rules are in (the 2025-26 cap, retained salary
charged to the retaining club, the season left on in-season trades).
Run 2026-10-20: the back-test (`trade_sides.py`, `backtest.py`; protocol `40_DOCS/Backtest_Protocol.md`, committed
before the run). Its Game Value check was run the same day (9 results hold, 1 not confirmed). LTIR relief (2026-10-20): `ltir.py` reads
Spotrac's injured-reserve pages saved by Thomas in `10_SOURCE/ltir/` ("Label + CBA test"); the trade valuations and the
back-test import it.

**Craft is retired as a canonical surface (2026-09-09).** Do not read it, reconcile against it,
or sync to it. "How it works" explainers live in `40_DOCS/`. Precedence when sources conflict:
the four `00_STATE/` files + the `sessions/` log > the scoping document > the Research Brief.
There is no paper manuscript. Writing begins once the model is built.

**Session-close ritual.** When a session has changed state or run work: write/append the
`sessions/` file for today, update whichever of the four state files each change touches, append
a `DECISIONS.md` change-log entry, and commit + push it all in one commit. The session is not
done until that commit exists.

## Stack

Python 3, SQLite. pandas, numpy, statsmodels, scipy, requests, TopDownHockey_Scraper.
No virtualenv convention is established yet. Stata or R on request only.

## Folder map

    00_STATE/     PROJECT_STATE.md + WORK_QUEUE.md + DECISIONS.md + STANDING_FLAGS.md,
                  LESSONS.md (the dated incidents behind the "Don't" list, by theme),
                  sessions/ (per-session log), two sequence docs, 03 and 04 (the draft and prospect plans
                  were archived 2026-10-09), MANIFEST.csv,
                  inspection_ledger.csv (which seasons each evaluation scored; committed, union-merged)
    10_SOURCE/    vendor and scraped source data. Code reads it, never writes it
    20_CODE/      flat. The live pipeline and its tools, current version only
    25_TESTS/     flat. Finished one-off tests and diagnostics; each puts 20_CODE/ on its path
    30_OUTPUT/    flat. Every spine, panel, curve, diagnostic, run log. Gitignored
    40_DOCS/      reports, reviews, briefs; model_evidence/ holds the player-model test reports
                  and independent reviews behind D33 (moved from 50_REBUILD/docs/ 2026-10-02)
    90_ARCHIVE/   YYYY-MM-DD/ superseded material under original names. Gitignored
    (50_REBUILD/  the player-model rebuild, retired 2026-10-02: code in git at 7f91f0e and in
                  90_ARCHIVE/2026-10-02/ on the laptop; the folder name is gitignored)

A test or diagnostic goes in `25_TESTS/` once its result is recorded (moved there 2026-09-30); a new
one may start in `25_TESTS/` directly. `40_DOCS/model_evidence/reviews/` holds the independent reviews'
reports; their scripts went to the archive with `50_REBUILD/`. `20_CODE` and `30_OUTPUT` are flat deliberately. Per-pillar subfolders were tried, sat empty
for a month, then filled with duplicates and sync-conflict copies while real work happened in
one flat directory.

## How to run it

Paths come from `.env` (copy `.env.example`). Run from the repo root.

Player pillar, in order:

    python 20_CODE/war_name_crosswalk.py         # each contracted player's WAR spelling (before age_join; 2026-10-14)
    python 20_CODE/elc_signing_dates.py          # entry-level signing years (CBA arbitration and entry-level ages)
    python 20_CODE/skater_forward_projection.py  # Layer 2, forward projection
    python 20_CODE/rfa_terminal_value.py         # terminal value at expiry
    python 20_CODE/exit_hazard.py                # exit-risk report; goalies' survival weights
    python 20_CODE/contract_npv.py               # summation, writes contract_npv_spine.csv
    python 20_CODE/contract_npv_panel.py         # panel build

Skater contracts are priced on xNPV 1 (D33), the only skater model since 2026-10-02. The forecast is
`20_CODE/skater_forecast.py` (with `forecast_config.py`, `player_season_table.py`, `information_set.py`,
`contract_source.py`, `participation_model.py`, `forecast_harness.py`); `contract_npv.py` fits it in-process,
one fit per valuation page, and writes `30_OUTPUT/xnpv1_forecasts.csv`. It needs the contract export as CSV
in SOURCE_DIR and an age table at 99%+ birthdates. Survival is xNPV 1's chance of playing; the skater exit
hazard no longer prices anything (goalies still use theirs).

xNPV 0, the old anchor-and-ratio projection, was archived on 2026-10-02 after the switch comparison was
accepted (git 7f91f0e is the last commit that has it). `XNPV_SKATER_MODEL` set to anything but `xNPV 1` now
stops the run. Finished tests in `25_TESTS/` that build `NPVEngine` on xNPV 0, or that import from
`50_REBUILD/`, reproduce their recorded results only from a checkout of 7f91f0e.

xNPV 1's seasons and control years are priced by `skater_forward_projection.price_constants()`. It returns
`XNPV1_RATE` (the term-in line, re-locked 2026-12-30; `XNPV1_RATE_TERM_FREE` beside it as the sensitivity). Its alpha is a forward's: a
defenceman is priced a flat amount above it (`defence_intercept(posgrp)`, Thomas 2026-12-29: "Switch it"), which every place that prices
a skater season adds, because `price_constants()` does not carry it. Set to
None, it falls back to Stage 3, and every row's `price_line` column says which line priced it ("provisional"
means Stage 3). Both come from `python 20_CODE/xnpv1_price_line.py` v2.5: the Stage 3 sample, every signing status since 2026-12-30, re-fitted
on xNPV 1's forecast dated at each contract's signing (directive 5), with a linear term for contract length
(directive 4). Each re-run must give the lock back (its reproduction guard). The pick curve (`pick_curve.py`)
prices delivered wins on `XNPV1_RATE` at one year of term (open decision 3). The D14(c) qualify rates are
bucketed on xNPV 1's forecast. (Corrected 2026-10-14: this said the 2026-10-02 lock and that the draft curve
stays on Stage 3; both were stale.)

Player dashboard: double-click `Update-Dashboard.cmd` (or `python 20_CODE/dashboard_refresh.py`) to rebuild;
`Open-Dashboard.cmd` only reopens the last build and shows when it was made.
It re-runs everything the dashboard reads, from `join_clauses_to_spine.py` and `age_join.py`
through the chain above plus `goalie_value_engine.py`, then builds and opens
`30_OUTPUT/player_dashboard.html` (about 7 minutes). The step list lives in `dashboard_refresh.py`'s
`CHAIN`; a new script the dashboard depends on must be added there, or the launcher will not run it.

Game-level chain, in order:

    python 20_CODE/nhl_gamelog_scraper.py
    python 20_CODE/on_ice_reconstruction.py
    python 20_CODE/xg_model.py
    python 20_CODE/score_state.py
    python 20_CODE/metric_assembly.py

Draft pillar (restarted 2026-10-09 with the supervisor; the specification is `00_STATE/MODEL_DIRECTIVES.md`
directive 6). The old models (`draft_yield_curve.py`, `slot_curve.py`, `future_pick_premium.py`) and plans are in
`90_ARCHIVE/2026-10-09/`, with the old curve's output as a reference. In order:

    python 20_CODE/draft_pick_linkage.py     # picks linked to careers (also the kept check)
    python 20_CODE/elc_signing_dates.py      # entry-level signing years (the CBA ages)
    python 20_CODE/pick_curve.py             # each drafted player priced; the star value (its sensitivity; the qualifying-offer chain beside)
    python 20_CODE/traded_pick_values.py     # every traded pick valued at its trade
    python 20_CODE/prospect_values.py        # prospects: every traded prospect valued (slot, production, age)
    python 20_CODE/traded_player_values.py   # traded players valued at their trade's page (2018-19 on; trade_page.py)
    python 20_CODE/rights_values.py          # rights: a player traded before he signed his page contract; written into traded_player_values
    python 20_CODE/buried_contract_values.py # traded veterans with no recent NHL season: cost above burial
    python 20_CODE/contracts_2017.py         # 2017-18 traded players' contracts from CapWages (--fetch [--only NAME ...] for pages)
    python 20_CODE/page_2017_values.py       # the player model's 2017 page for them
    python 20_CODE/trade_asset_values.py     # every traded asset once: one value, its source, at the page's and the 2025-26 cap

One command runs that whole list in order (2026-10-18): `python 20_CODE/trade_refresh.py`, about 8 minutes. It also runs
the five checks those scripts guard against: `25_TESTS/draft_window_count.py` before the pick curve;
`prospect_slot_years_check.py`, `prospect_nhle_look.py` and `prospect_age_look.py` before the prospects;
`uncovered_assets_audit.py` before the 2017 contracts and again after the 2017 page. It stops at the first step that
exits with an error, prints a guard failure, prints no version line, or leaves an output unwritten, and records each
output's hash in `30_OUTPUT/trade_refresh_manifest.json`. `--output-dir DIR` runs it into a copy of 30_OUTPUT. Run
`dashboard_refresh.py` first whenever the contract side changed (the PuckPedia export, WAR, the ages, the market value regression or
any script in its chain): this chain reads its outputs. It fetches no CapWages page (`contracts_2017.py --fetch` stays a
step run by hand, with Thomas's approval each time); the draft linkage pulls a draft year from records.nhl.com only if
its cached file in `30_OUTPUT/draft_raw/` is missing.

The back-test, after `trade_refresh.py` (both by hand; not in its chain):

    python 20_CODE/trade_sides.py   # each club's side of each trade, zero-sum
    python 20_CODE/backtest.py      # outcomes, club sides, the protocol's tests (about 10 minutes)

The extended trades (2026-11-11): `python 20_CODE/trade_ledger_extend.py` writes `30_OUTPUT/trades_extended.db`, a copy of
`trades.db` plus PuckPedia's trades after 2022-03-28 in the same tables (its rules are in its docstring; `trades.db` is
never written). The trade scripts read it only when the environment variable `XNPV_TRADES_DB` holds its full path
(`trade_page.ledger_path()`). `pick_curve.py` (v1.12, Thomas: "Yes, switch") always reads `trades_extended.db` for its rule on
rights that lapsed, so `trade_refresh.py` builds that ledger first (18 steps). Run the chain and back-test on it into their own
folder, never into `30_OUTPUT` itself: set `XNPV_TRADES_DB`, then `python 20_CODE/trade_refresh.py --output-dir
30_OUTPUT/_extended_run`, then `trade_sides.py` and `backtest.py` with `OUTPUT_DIR` set to that folder. The cuts:
`python 25_TESTS/backtest_cuts.py` with `XNPV_CUTS_SCOPE` unset (the declared window), `new` or `all` (the last two with
`OUTPUT_DIR` on the extended folder). The declared window, 2017-07-01 to 2022-03-28, stays the confirmatory run.

The term sensitivity (2026-11-12): the model prices a contract season on the term left at the valuation date (directive 4).
With the environment variable `XNPV_TERM_BASIS=original`, each contract season is priced on its contract's signed length
instead, in the forecast and the back-test's outcome alike (`skater_forward_projection.signed_term`). It is a sensitivity
only, run into `30_OUTPUT/_original_term_run/` exactly as the extended run with the variable set; never set it for a run
into `30_OUTPUT` or `_extended_run`. Unset, nothing changes. Why it exists: `STANDING_FLAGS.md`, "The remaining-term rule".

The stop-at-flip sensitivity (2026-11-24; Karl's question at the 2026-11-23 meeting): with `XNPV_STOP_AT_FLIP=1`,
`backtest.py` (v1.9) holds an asset its acquirer traded on later only to that second trade and adds the model's trade-day
value of it there (`exit_M`); outputs carry `_flipstop`, so it runs into `_extended_run` beside the full run without
overwriting it (`XNPV_TRADES_DB` set, `OUTPUT_DIR` on `_extended_run`). Then `python 25_TESTS/flip_stop_check.py` (default
`OUTPUT_DIR`) for its guards and Section 3's regression refitted. Unset, nothing changes. Rules: `40_DOCS/Backtest_Protocol.md`,
"Realized value stopped when the club trades the asset on".

The lockout season (corrected 2026-12-23): 2012-13 counts as 48 games everywhere, the goaltender pull is 60%, and there is no switch.
`python 25_TESTS/lockout_sensitivity_run.py corrected --restore-clauses` rebuilt the whole chain into `30_OUTPUT/_lockout_corrected`, which
held this desktop's corrected outputs until 2026-12-29; since 2026-12-30 they are in `30_OUTPUT/_model_2026-12-30` (every signing status in the market value regression); before that, from the defenceman re-lock of 2026-12-29, in `30_OUTPUT/_model_2026-12-29c` (`_model_2026-12-29` until arbitration eligibility was counted from games, `arb_count.py`, later that day, and `_model_2026-12-29b` until the drafted players' was too; the live `30_OUTPUT` is the old model); then `python 25_TESTS/chapter_figures_run.py
_lockout_corrected` rebuilds the figures behind Picks and Prospects. Result: `STANDING_FLAGS.md`, "The lockout season". The desktop lacks five CapWages pages the laptop has (`capwages_2017/`: Hossa, Berglund,
Schlemko, Cole Schneider, Oleksy), so a Findings run there misreads two clauses.

The Findings figures in one command (2026-12-18): `python 20_CODE/findings_refresh.py` runs the 24 steps behind
`30_OUTPUT/findings_doc/numbers.json` in order (both ledgers' trade chains and back-tests, the regressions and checks, the Stata
export); `--from N` resumes at a step, `--list` prints them. It needs the laptop's `_extended_run/`.

The Game Value check (2026-10-20): the same script with XNPV_OUTCOME_METRIC=gv_adj, then gv_raw (outputs carry the
metric's suffix), then `python 25_TESTS/backtest_gv_compare.py` for the protocol's verdicts. In PowerShell set the variable
first: `$env:XNPV_OUTCOME_METRIC = "gv_adj"`, and remove it afterwards (`Remove-Item Env:XNPV_OUTCOME_METRIC`).

Its rules, tests and groups are in `40_DOCS/Backtest_Protocol.md`, committed before the first run; a change to any of
them after a run goes in as a dated amendment saying what changed and why.

Stata data (2026-10-23; one command since 2026-11-08): `python 20_CODE/stata_refresh.py`, after the dashboard chain,
the trade chain and the back-test with its Game Value runs. It runs the three exports in order (`stata_export.py`: the
pick curve and the prospect model; `stata_export_players.py`: the market value regressions and the forecast pieces on every page;
`stata_export_backtest.py`: the back-test and Game Value), each of which refits its regressions from the CSVs as written
and stops on any difference from the model; then it fills `20_CODE/stata_walkthrough_template.do` with the figure each
command should print (computed as Stata computes them, `stata_expected.py`) and writes `30_OUTPUT/stata/` with the CSVs
and `xnpv_walkthrough.do`. In Stata each section imports its CSV with `import delimited` (no frames, no combined dataset). The Stata CSVs carry plain names
(`stata_refresh.RENAMES`, 2026-11-09), applied after the exports pass; the exports and the model keep their own names.
The guide, `40_DOCS/Stata_Data_Codebook.md`, is the commands alone, by pillar, with the do-file's step numbers; the
runner stops if a guide command is missing from the do-file. A new regression or reported test goes in the export that
owns its data, the template and the guide together.

The findings document's data for Stata (2026-11-19): `python 20_CODE/stata_export_findings.py`, after the back-test and
the findings scripts, writes `stata/findings_data.csv` in OUTPUT_DIR (one row a club side, every section's sample a yes/no
column; since v2.0, 2026-12-30, only what the chapter reports, in percent of the cap) and `findings_walkthrough.do`; the guide is `40_DOCS/Stata_Findings_Codebook.md`. It stops if the CSV, read
back, does not give the model's figures.

The combined thesis draft (2026-11-29): `NODE_PATH=<folder with docx> node 25_TESTS/thesis_doc.js` writes
`40_DOCS/Thesis Draft.docx` from the four chunk builders and the companion (renumbered by chapter; each rewrite in
`30_OUTPUT/thesis_doc/rewrites.txt`). An edit made in the draft itself is lost at the next build; the plan for the parts
still to write is `40_DOCS/Thesis_Outline.md`.

To answer questions about the curve on the spot: `python 25_TESTS/pick_lookup.py --help`. Each finding in
`Valuing Draft Picks.docx`, with its command and expected value: `40_DOCS/Valuing_Draft_Picks_Reproduction.md`.
`draft_pick_linkage.py` v1.2 (2026-10-18, commit bc8db88) added sixteen hand-verified WAR spellings; the four finished
tests pinned to the old prospect rows (`prospect_curve_vs_line.py`, `prospect_production_form.py`,
`prospect_term_combinations.py`, `prospect_age_correlation.py`) reproduce their recorded results only from git before it.

## Don't

Each line is a standing principle. The incidents behind it, each with its date and Thomas's words, are in
`00_STATE/LESSONS.md`, under the theme named at the end of the line. **Before a kind of work, read its theme in
`LESSONS.md`** (each theme opens with the work it covers). Writing rules for reader-facing documents are in the
writing-style skill, not here.

*Model and code*

- **Don't blend a second value provider.** Single-provider discipline holds for every player-value input. (Model and code)
- **Don't let a valuation see its own season.** Check every new join or metric against the valuation date. (Model and code)
- **Don't reopen locked decisions** (D1-D33 in `00_STATE/DECISIONS.md`, except the retired D22-D27 and D29-D32) without a
  deliberate revisit, and don't write that a change reopens none until each decision it touches is checked against the
  code. The rates in force are the ones the code assigns (`skater_forward_projection.XNPV1_RATE` and
  `XNPV1_RATE_TERM_FREE`, `contract_npv.GOALIE_RATE`, the Stage 3 fallback in `skater_value_engine.NEW_LOCKED`); the
  record of each lock is in LESSONS. (Model and code)
- **Don't describe anything from a docstring, a rules file, a summary, a label or an old to-do's wording.** Read the
  line of code that runs, and the last assignment of a constant. (Model and code)
- **Don't change anything until every reader of what it moves is found.** The pinned checks upstream of the pick curve
  and the prospect model, the draft pillar (it reads the skater forecast), every caller that prices the same page, and
  every consumer of an old default (grep the old name, not only the switch); tell Thomas which checks will stop. (Model and code)
- **Don't build anything but the method decided.** Build it from the record's full method, not its headline, and as
  Thomas asked, not an equivalent; borrowed code brings in no setting nobody named; recent seasons are weighted
  50/30/20 unless said otherwise first. (Model and code)

*Testing and reporting results*

- **Don't compare two results until they are like for like.** The same target, rows and weights on both sides; each
  part of a multi-part change scored alone and together; a formula change shown not to change the sample. (Testing and reporting results)
- **Don't overstate the evidence.** Count every cell before "all", "every" or "none"; report independent units, not
  rows; read each figure off its labelled row; quote a subgroup only from a fit on its rows; call nothing better
  without its test against the current model; price an option against a baseline someone chose. (Testing and reporting results)
- **Don't trust a check or a fit that cannot fail.** Equality guards built from each side's own inputs, money rounded
  before ties, a runner's comparator read from the code, both outcomes counted in every category of every estimation
  window, and no reserved pages spent testing a runner. (Testing and reporting results)

*Data, runs and files*

- **Don't rename anything in `20_CODE/` or `30_OUTPUT/`, and don't add version suffixes to live files.** Scripts import
  each other and read outputs by name; a superseded copy moves to `90_ARCHIVE/YYYY-MM-DD/` under its own name. (Data, runs and files)
- **Don't trust an output because a script ran, or a file by its size.** Check the version line, the guards, the
  hashes and the real path of every input (never a practice `.env`). (Data, runs and files)
- **Don't commit anything from `30_OUTPUT/` or the PuckPedia exports, and don't read or write Google Drive.** (Data, runs and files)
- **Don't run a reader without checking which folder it reads** (`_extended_run` or the live folder). (Data, runs and files)
- **Don't diagnose from the story.** Get an input's write date, coverage and hash, recompute the starting count, send
  the stuck request yourself, and pull one real unit end to end before handing over a scraper. When a machine lacks
  data, stop and ask Thomas to copy it. (Data, runs and files)

*Windows laptop and git*

- **Don't hand over a command for the Windows laptop without checking it there:** PowerShell 5.1, a CRLF clone with
  the same untracked files, and `sync.ps1` staging everything; say plainly when not to run the sync. (Windows laptop and git)
- **Don't say a file, commit or branch exists, or does not, before `git fetch --prune origin`.** (Windows laptop and git)

*Documents*

- **Don't hand Thomas any reader-facing text the writing-style skill has not passed:** an agreed spine, its section
  review procedure and its mechanical check, every time. (Documents and writing)
- **Don't write over a document Thomas has saved.** Run `git status` on its own first; if the file is modified, commit
  his copy as his and carry every edit (deletions included) into the builder before any build. Tracked changes and
  replies go in the main file, never a separate copy; every builder that writes a file he edits carries the overwrite
  guard. (Documents and writing)
- **Don't tell Thomas a figure is changed until the file he reads shows it.** (Documents and writing)
- **Don't move to the next section until Thomas signs off on this one,** and ask for sign-off only after the full
  review, never after a patch. (Documents and writing)
- **Don't queue updates to the supervisor documents** in `40_DOCS/Supervisor_Drafts/`: they are point-in-time
  snapshots. (Documents and writing)

*Working with Thomas*

- **Don't put an item to Thomas without what he is asked to do** (do, decide, read, bring) and, in hockey terms, what
  each option changes and costs: never by a branch name, a version label or a table from an earlier message. (Working with Thomas)
- **Don't add to what Thomas asked or decided.** Queue his items in his words; don't turn his answers or settled
  choices into checks owed; ask whether a dated to-do still stands before listing it. (Working with Thomas)
- **Don't redesign how Thomas works.** When he asks for something simpler, keep the plain route and ask which build he
  means; when a variant he asked to see is one he likes, ask in the same reply whether it replaces the main one. (Working with Thomas)
- **Don't run Stata unasked;** write the commands for Thomas to run. (Working with Thomas)
- **Don't close a turn on a side question.** End on the decision that matters most to what was just found; when a rule
  we wrote causes the problem, say that first. (Working with Thomas)
- **Don't attribute a transcript line by its speaker label;** check it against who would say it. (Working with Thomas)

## Working style

In chat with Thomas: plain English, high hockey fluency, a technical term named once and then
explained plainly with why it matters, numbered steps with the reasoning behind them.

In reader-facing documents (anything in `40_DOCS/` written for Karl or the thesis): the writing-style skill, version
2.5 (2026-12-18: each rule stated once, and a section review procedure to run before Thomas reads any section). Its
rules are not repeated here. The version-controlled copy is `40_DOCS/writing-style/SKILL.md`; the installed copy is the
claude.ai plugin's `skills/writing-style/SKILL.md` under `C:/Users/Thomas/AppData/Local/Claude-Data` (find it with a
search for that path; on 2026-12-18 it was under `claude_pzs8sxrjxfjjc/rpm/25de8e95/c216877f/plugin_012sE8cRbb9odRSER6EqKV5W/`).
A plugin sync can overwrite the installed copy with an old one: after a sync, and after every edit, copy the repo file
over it and compare the two by hash. Every build of `model_doc.js` and `findings_doc.js` runs `25_TESTS/doc_check.py`
on the file it writes (each hit goes to `30_OUTPUT/doc_check/`). The summary of the skill this section carried until
2026-12-18 is kept verbatim in `LESSONS.md`.

For code, explain each block in prose before or alongside it, with heavy
inline comments flagging every baked-in assumption: join keys, dedupe rules, which coefficient
vintage is in use, how a curve is applied.

**Never use a codename as if it were a name.** Model labels (A0, A1, A2), horizon codes
(h0-h5), phase numbers, decision IDs (D6, D20) and file prefixes are filing labels. They are
useful for pointing at a row in a table; they carry no meaning on their own, and a sentence
built out of them is unreadable. Lead with what the thing IS, in hockey English, and put the
label in parentheses afterwards if it earns its place. "A2 loses to A1 at h4" says nothing;
"the component model is 8% worse four seasons out" is the same sentence with the meaning left
in. This applies to chat, commit messages, session logs and every document. A table may use
short labels in its cells only if the column or a line above it says what each one means.

Every time I get corrected on something, record it so it doesn't repeat: the incident, dated, with Thomas's words, in
`00_STATE/LESSONS.md` under its theme; a new principle also gets one line in the "Don't" list above; a writing rule
goes in the writing-style skill (both copies, same hash), not here.
