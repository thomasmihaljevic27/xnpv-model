"""
=============================================================================
 skater_forward_projection.py   v2.2            Phase 1b -- Layer 2
                                  xNPV 1 prices skater contracts (D33)
=============================================================================
 WHAT CHANGED IN v2.2 (2026-10-19; Thomas: "Everywhere, re-lock", "Full term until buyout", "PuckPedia's"):
 the cost is PuckPedia's cap hit; contract_chain reads each contract's seasons as known on the valuation date
 (contract_spans_at): a bought-out deal runs its signed term until the buyout is known, a deal replaced by a later
 one ends where it starts, and of two deals covering t0 the one signed last by the date is played; chain_rows
 builds every caller's rows.

 WHAT CHANGED IN v2.1 (2026-10-05, plan of record step 6; MODEL_DIRECTIVES.md directive 4)
 ------------------------------------------------------------------------------------------
 The price line is TERM-IN (XNPV1_RATE re-locked on xnpv1_price_line.py v2.0: signing-dated
 forecasts, one linear term for years). A contract season is priced on the term REMAINING at the
 valuation date, the same for every remaining season; an RFA control year on one year. The
 term-free line (XNPV1_RATE_TERM_FREE) is priced beside every value as the sensitivity, and each
 contract season reports its term premium (gamma_term x remaining term x ceiling) in its own column.
 Open decision 2: valuation_as_of() dates a contract's first-season valuation at its signing when it
 was signed after 1 July (contract_npv's sweep and contract_npv_panel use it).
 WHAT THIS DOES
 --------------
 Values every remaining season of a skater's contract, plus every extension
 signed by the as-of date, from the standpoint of one valuation page. For
 season k (k = 0 is the valuation season, unplayed on 1 July):

   1. WAR: xNPV 1's forecast of the WAR he produces IF HE PLAYS (rate per 82
      games x games share), from skater_forecast.ContractForecaster, fitted
      once per page on seasons before it.
   2. CHANCE OF PLAYING: xNPV 1's p_play for that season, contract status
      read at the as-of date. contract_npv.py multiplies the value by it.
   3. PRICE: WAR -> cap share on xNPV 1's own price line (XNPV1_RATE, D33
      addendum: one intercept, a separate defence slope, fitted on the
      forecast) -> dollars at the ex-ante cap path (D11: the page's ceiling
      grown 3% a year).
   4. FLOOR: E[max(price, league minimum)] (D10), the price spread around
      its point estimate set by xNPV 1's own misses at k
      (skater_forecast.war_if_plays_sd).
   5. COST: the season's real cap hit.
 contract_npv.py applies the chance of playing, discounts and sums;
 rfa_terminal_value.py adds the RFA control years on the same forecast and
 price line.

 WHAT CHANGED IN v2.0 (2026-10-02): xNPV 0 ARCHIVED
 --------------------------------------------------
 The anchor-and-ratio projection (the trailing 60/40 anchor walked by the
 comparable-player aging ratio) is removed, with its switch
 (XNPV_SKATER_MODEL) and its validation battery. Thomas accepted the switch
 comparison on 2026-10-02. The file as it stood, with its full version
 history (v1.0 to v1.6), is in git at commit 7f91f0e and in
 90_ARCHIVE/2026-10-02/ on the laptop. The removal was checked to leave
 every xNPV 1 value identical.
 Setting XNPV_SKATER_MODEL to anything but "xNPV 1" now stops the run, so
 an old environment cannot silently price something else.

 USAGE
 -----
   python skater_forward_projection.py          # validation battery
   from skater_forward_projection import SkaterProjector
   sp = SkaterProjector()
   sp.project_contract(player_id=..., valuation_season=2023)
=============================================================================
"""

import os
import re
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# CONFIG -- file locations
# ---------------------------------------------------------------------------
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = "xNPV 1"           # the one skater forecast (D33)
# v2.0: the switch is gone. A leftover setting from the two-model period must
# not pass silently, so anything but xNPV 1 stops the run.
_env_model = os.environ.get("XNPV_SKATER_MODEL")
assert _env_model in (None, "", MODEL_NAME), (
    f"XNPV_SKATER_MODEL={_env_model!r}: xNPV 0 was archived 2026-10-02 (git 7f91f0e); "
    f"unset the variable or set it to {MODEL_NAME!r}")
SKATER_MODEL = MODEL_NAME       # kept for callers that read the name

SOURCE_DIR = Path(os.environ["SOURCE_DIR"])   # vendor inputs, read-only
OUTPUT_DIR = Path(os.environ["OUTPUT_DIR"])   # generated spines / panels / logs
F_SEASON_SPINE = OUTPUT_DIR / "contract_season_spine.csv"
OUT_LOG        = OUTPUT_DIR / "skater_projection_run_log.txt"

# ---------------------------------------------------------------------------
# LOCKED CONSTANTS
# ---------------------------------------------------------------------------
CAP_CEILING = {             # realized ceilings -- used ONLY for t0 itself
    2015: 71.4e6, 2016: 73.0e6, 2017: 75.0e6, 2018: 79.5e6, 2019: 81.5e6,
    2020: 81.5e6, 2021: 81.5e6, 2022: 82.5e6, 2023: 83.5e6, 2024: 88.0e6,
    2025: 95.5e6,
    2026: 104.0e6, 2027: 113.5e6,   # v1.3: published in the 2025 MOU; same
                                    # figures as goalie_value_engine.py. Read
                                    # only as the t0 ceiling of a 2026/2027 page.
}
CAP_GROWTH = 0.03           # D11: future ceilings grow 3%/yr from t0's ceiling

LEAGUE_MIN_SALARY = {       # CBA-published; 2026+ from the 2025 MOU schedule
    2015: 575_000, 2016: 575_000, 2017: 650_000, 2018: 650_000,
    2019: 700_000, 2020: 700_000, 2021: 750_000, 2022: 750_000,
    2023: 775_000, 2024: 775_000, 2025: 775_000, 2026: 850_000,
    2027: 900_000, 2028: 950_000, 2029: 1_000_000,
}
MIN_GROWTH = 0.03           # beyond the published schedule

# --- ITEM 4.5 STEP 2: the censored interaction rate -------------------------
# Superseded on 2026-07-27. The old single-slope rate was ALPHA=0.01831864,
# BETA=0.01924854, fitted by ordinary least squares with the 529 contracts
# pinned at the league minimum treated as if they were negotiated prices.
#
# The rate now in force is left-censored at the league minimum (item 3.3),
# straight in production (item 3.2 rejected the bend out of sample), omits
# contract length (item 2.1 found term buys no realized production), and lets
# the slope differ by position while holding the intercept common (item 3.4).
#
# Stage 3 is no longer what prices skater contracts (xNPV 1 prices on its own
# line, below). It stays here as the fallback price_constants() returns when
# XNPV1_RATE is None, and because rfa_terminal_value logs it. BETA is the
# FORWARD slope; call skater_rate_cap_pct for a position-aware rate.
ALPHA = 0.0132478230          # $1.2652M at the 2025-26 ceiling
BETA = 0.0212322891           # $2.0277M per win, forwards
BETA_D_ADD = 0.0028702824     # $0.2741M per win extra, defencemen
BETA_D = BETA + BETA_D_ADD    # $2.3018M per win, defencemen


def posgrp_from_nk(nk):
    """The name key already carries the position as "name|F" or "name|D"."""
    try:
        return str(nk).rsplit("|", 1)[-1].strip().upper()
    except Exception:
        return "F"


def skater_slope(posgrp):
    """Price of one win, in cap share, for this position group."""
    return BETA_D if str(posgrp).upper().startswith("D") else BETA


def skater_rate_cap_pct(war, posgrp):
    """Predicted cap share at `war` trailing wins for this position group.
    Common intercept, position-dependent slope."""
    return ALPHA + skater_slope(posgrp) * war
# --- end item 4.5 step 2 ----------------------------------------------------


# --- v1.6: xNPV 1's OWN PRICE LINE (deliberate revisit of the Stage 3 rate,
# approved by Thomas 2026-10-02) ----------------------------------------------
# The Stage 3 line above was fitted on each contract's TRAILING 60/40 WAR. xNPV
# 1 prices its FORECAST, which is shrunk toward the league (0.180 + 0.674 x
# trailing on the development pages), so a per-trailing-win slope applied to
# forecast wins under-prices every win above the intercept. xnpv1_price_line.py
# re-fits the SAME specification (left-censored at the league minimum, one
# intercept, a defence slope) on the SAME 2,349 contracts with the input
# replaced by xNPV 1's valuation-season forecast of WAR if he plays.
#
# LOCKED 2026-10-02 from the laptop run (xnpv1_price_line.py v1.0, log
# 30_OUTPUT/xnpv1_price_line_log.txt): 2,347 of the 2,349 Stage 3 contracts
# (two have no xNPV 1 forecast); the re-fit on the trailing total on those rows
# gave back the Stage 3 line. At the 2025-26 ceiling: $0.735M at zero forecast
# wins, $2.950M per forecast win for forwards, $4.350M for defencemen (Stage 3:
# $1.265M, $2.028M, $2.302M per trailing win). Censored log-likelihood 4,048.2
# against 3,902.1 for the trailing total on the same rows. Evidence and
# reading: 40_DOCS/model_evidence/xNPV1_Price_Line.md. If XNPV1_RATE is set
# back to None, xNPV 1 prices on Stage 3 and every row says "Stage 3
# (provisional for xNPV 1)".
# The draft curve (draft_yield_curve.py) keeps its own Stage 3 copy, because it
# prices realised wins, not this forecast.
#
# RE-LOCKED 2026-10-05 (Thomas; plan of record step 6, directives 4 and 5), from the laptop run of
# xnpv1_price_line.py v2.0 on skater_forecast v2.2: each contract's forecast dated at its SIGNING,
# and contract length in the line as one linear term (gamma_term, cap share per year of term). 2,296
# of the 2,349 Stage 3 contracts (50 with no forecast at the signing, 3 signed after their start).
# At the 2025-26 ceiling: -$0.416M at zero forecast wins and zero term, $1.668M per forecast win for
# forwards, $2.012M for defencemen, +$0.853M a season per year of term; censored log-likelihood
# 4,526.4 against 3,897.2 for the same signing-dated fit without term. The v1.x lock above this
# comment's first paragraph (alpha 0.0076921739, beta 0.0308904772, beta_d_add 0.0146619104, n 2347)
# was fitted on the v1.x forecast, start-dated, without term; it is in git at 3ee2f88.
# HOW TERM IS USED (directive 4's details, Thomas 2026-10-05): a contract season is priced on the
# term REMAINING at the valuation date, the same for every remaining season (_project_xnpv1); an RFA
# control year on one year (rfa_terminal_value). XNPV1_RATE_TERM_FREE is the same signing-dated fit
# without term: the term-free sensitivity reported beside every term-in value.
# RE-LOCKED 2026-10-14 (Thomas: "lock it"), from xnpv1_price_line.py v2.1 on skater_forecast v2.3 with
# every age on September 15 of the season's starting year (was February 1 of the ending year). Same 2,296
# contracts and fingerprint. At the 2025-26 ceiling: $1.673M per forecast win for forwards (was $1.668M),
# $2.043M for defencemen ($2.012M), +$0.852M a season per year of term ($0.853M). The 2026-10-05 lock
# (alpha -0.0043574069, beta 0.0174691916, beta_d_add 0.0035971954, gamma_term 0.0089321965; term-free
# 0.0081646316 / 0.0310794541 / 0.0135178851) is in git at 64d1ecb.
# RE-LOCKED AGAIN 2026-10-14 (Thomas: "Re-lock"), from xnpv1_price_line.py v2.2 on the sample corrected by the
# name crosswalk (war_name_crosswalk.py: 29 contracts whose PuckPedia and WAR spellings differ now join, 27 of
# them fitted; n 2,323 against 2,296). At the 2025-26 ceiling: $1.675M per forecast win for forwards (was
# $1.673M), defence add 0.0037579 (was 0.0038753, -3%), term 0.0089301 (was 0.0089195). The line just above's
# values (alpha -0.0043530319, beta 0.0175137032, beta_d_add 0.0038753270, gamma_term 0.0089195167; term-free
# 0.0081699059 / 0.0310586846 / 0.0139734816) reproduce on the crosswalk-off sample (price_line_crosswalk_check.py).
# RE-LOCKED 2026-10-20 (Thomas: "lock the re-fitted price line"; re-fitted 2026-10-19, "Everywhere, re-lock"), from xnpv1_price_line.py
# v2.3 on the sample with bought-out deals at their own first season (contract_source.contract_terms; 14 such deals in
# the sample, n 2,336 fitted against 2,323). At the 2025-26 ceiling: $1.674M per forecast win for forwards (was $1.675M),
# defence add 0.0039447 (was 0.0037579, +5%), term 0.0089105 (was 0.0089301). The 2026-10-14 crosswalk lock (alpha
# -0.0043651624, beta 0.0175356938, beta_d_add 0.0037579369, gamma_term 0.0089300596; term-free 0.0081469438 /
# 0.0311507981 / 0.0137184862; n 2,323, rows a8fbd5c03a0c) is in git before this change.
# RE-LOCKED 2026-10-21 (Thomas: "Re-lock"), from xnpv1_price_line.py v2.3 on skater_forecast v2.4 / participation_model
# v2.0 (the forecast audit's decisions: no defenceman term in the games share, floor 0, age centred at 27.22; no age
# squared or seasons since debut in the chance of playing). Same 2,336 contracts and fingerprint. At the 2025-26 ceiling:
# $1.672M per forecast win for forwards (was $1.674M), $2.061M for defencemen ($2.051M), +$0.851M a season per year of
# term (unchanged to the thousand). Pricing on the forecast over the contract's term was tested first and not adopted
# (25_TESTS/term_average_price_line.py v1.0). The 2026-10-20 lock (alpha -0.0043026112, beta 0.0175297693, beta_d_add
# 0.0039447231, gamma_term 0.0089105379; term-free 0.0081818739 / 0.0312216498 / 0.0140759564) is in git before this.
# RE-LOCKED 2026-12-23 (Thomas: "just use the correct model"), from xnpv1_price_line.py v2.3 with 2012-13 on its 48-game
# schedule in the forecast (forecast_config.PRORATION, SEASON_LEN). Same 2,336 contracts and fingerprint; 1.744% of the cap per
# forecast win for forwards (was 1.751%). The 2026-10-21 lock (alpha -0.0043092485, beta 0.0175092736, beta_d_add 0.0040764912,
# gamma_term 0.0089103033; term-free 0.0081682729 / 0.0311829464 / 0.0143706284) is in git at ffe3c34.
# RE-LOCKED 2026-12-28 (Thomas: "Drop it"), from the same script on skater_forecast v2.5 (no seasons since debut in the games
# share). Same 2,336 contracts and fingerprint; 1.745% of the cap per forecast win for forwards (was 1.744%). The 2026-12-23
# lock (alpha -0.0042814257, beta 0.0174410994, beta_d_add 0.0040337623, gamma_term 0.0089007667; term-free 0.0081673125 /
# 0.0310930653 / 0.0142852887) is in git at 791c22b.
# RE-LOCKED 2026-12-29 (Thomas: "Switch it"), from xnpv1_price_line.py v2.4: a defenceman is priced a FLAT AMOUNT above a forward
# (alpha_d_add, 0.609% of the cap a season) in place of a higher price per win (beta_d_add, now 0). Same 2,336 contracts and
# fingerprint, same number of terms; AIC and BIC 56.6 lower; with both terms in, the price per win is not significant (p = 0.33;
# 25_TESTS/defence_price_test.py). 1.928% of the cap per forecast win for every skater (was 1.745% forwards, 2.150% defencemen).
# The 2026-12-28 lock (alpha -0.0042750925, beta 0.0174502478, beta_d_add 0.0040454371, gamma_term 0.0088982329; term-free
# 0.0081664671 / 0.0311151195 / 0.0143081732) was never committed; it is recorded here and in DECISIONS.
# RE-LOCKED 2026-12-30 (Thomas: "I would rather include the contracts"), from xnpv1_price_line.py v2.5: the sample keeps every signing
# status, not only UFA and RFA (241 more contracts: 204 by players not given a qualifying offer, 35 Group 6 free agents, 2 with no label).
# n 2,577; 1.909% of the cap per forecast win (was 1.928%), 0.597% for a defenceman (0.609%), 0.897% a year of length (0.869%).
# The 2026-12-29 lock (alpha -0.0064272556, beta 0.0192843406, alpha_d_add 0.0060907128, gamma_term 0.0086895453, sigma 0.01539985,
# n 2336, rows d9d1d82777bf; term-free 0.0033196334 / 0.0348372732 / +0.0125063982) is in git at bb546a0.
XNPV1_RATE = dict(alpha=-0.0076870406, beta=0.0190907153, beta_d_add=0.0, alpha_d_add=0.0059653605,
    gamma_term=0.0089663956, n=2577, sigma=0.01525335, rows_fingerprint="8d80df4545f9")
XNPV1_RATE_TERM_FREE = dict(alpha=0.0015667728, beta=0.0352009581, beta_d_add=0.0, alpha_d_add=0.0126047213,
    gamma_term=0.0000000000, n=2577, sigma=0.02153188, rows_fingerprint="8d80df4545f9")


def defence_intercept(posgrp, term_free=False):
    """The flat amount (cap share) added to a defenceman's season; 0 for a forward. price_constants() does not carry it, so
    every place that prices a skater season adds it: this file, rfa_terminal_value.price, pick_curve.price, backtest.line."""
    r = XNPV1_RATE_TERM_FREE if term_free else XNPV1_RATE
    if r is None:                                   # Stage 3 fallback: its defence term is a price per win
        return 0.0
    return float(r.get("alpha_d_add", 0.0)) if str(posgrp).upper().startswith("D") else 0.0


# SENSITIVITY SWITCH (2026-11-12, Thomas: "Yes, run it"; STANDING_FLAGS "The remaining-term rule"). Unset or "remaining":
# the model as decided (directive 4), every contract season priced on the term LEFT at the valuation date. "original":
# each contract season is priced on the SIGNED length of the contract it belongs to, so a contract fair when signed is
# not marked down as its term runs out. Read only by the back-test's sensitivity run; no default output uses it.
TERM_BASIS = os.environ.get("XNPV_TERM_BASIS", "remaining")
assert TERM_BASIS in ("remaining", "original"), TERM_BASIS


def signed_term(r, fallback):
    """The signed length, in seasons, of the contract a season row belongs to (TERM_BASIS = "original"): the season
    spine's pp_signed_end - pp_first_season + 1 (a bought-out deal at its full signed term, as contract_terms), or the
    2017 page's own orig_first / orig_end; `fallback` (the seasons left) where a row carries neither."""
    for a, b in (("pp_first_season", "pp_signed_end"), ("orig_first", "orig_end")):
        if a in r.index and b in r.index and pd.notna(r[a]) and pd.notna(r[b]):
            return max(int(r[b]) - int(r[a]) + 1, 1)
    return int(fallback)


def price_constants(model=None, term_free=False):
    """(alpha, beta_F, beta_D, gamma_term, label): the price line skater
    seasons are priced on, in cap share (per win; per year of term). The only
    place the choice is made. alpha is a FORWARD's: add defence_intercept(posgrp)
    for a defenceman (2026-12-29). term_free=True gives the sensitivity line
    (gamma_term 0). `model` is accepted for callers written when two models
    ran; anything but "xNPV 1" (or None) is refused."""
    assert model in (None, MODEL_NAME), f"unknown skater model {model!r}; only {MODEL_NAME} remains"
    r = XNPV1_RATE_TERM_FREE if term_free else XNPV1_RATE
    if r is not None:
        return (float(r["alpha"]), float(r["beta"]), float(r["beta"]) + float(r["beta_d_add"]),
                float(r.get("gamma_term", 0.0)),
                "xNPV 1 term-free line" if term_free else "xNPV 1 term-in line")
    return ALPHA, BETA, BETA_D, 0.0, "Stage 3 (provisional for xNPV 1)"


# --- REVIEW ITEM 3.6: value the range of outcomes, not the best guess ------
# The price line is straight, so for an unfloored value the average outcome
# and the average of the outcome values are identical. The league-minimum
# floor is the one thing that is not straight: it caps the downside and leaves
# the upside open, so for a player near the floor the average of the outcomes
# is worth more than the single best guess. Each season is therefore valued as
# E[max(price, floor)], with the price normally distributed about its point
# estimate. The spread is xNPV 1's own season-WAR miss at k
# (skater_forecast.war_if_plays_sd: mean absolute error x 1.2533), converted
# to dollars with the season's own slope and ceiling.
from scipy import stats as _st_36


def expected_floored_value(point_value, sd_dollars, floor_dollars):
    """E[max(value, floor)] with value normally distributed about its point
    estimate. Closed form:

        E[max(X,F)] = F*Phi(d) + mu*(1-Phi(d)) + sigma*phi(d),  d = (F-mu)/sigma

    Verified against a four-million-draw simulation to within $1,000 across
    the range in use. Returns max(point, floor) exactly when sd is zero."""
    if sd_dollars <= 0:
        return max(point_value, floor_dollars)
    d = (floor_dollars - point_value) / sd_dollars
    return (floor_dollars * _st_36.norm.cdf(d)
            + point_value * (1.0 - _st_36.norm.cdf(d))
            + sd_dollars * _st_36.norm.pdf(d))
# --- end item 3.6 ---------------------------------------------------------

NAME_ALIASES = {("sebastian aho", "D"): "sebastian aho swe"}

_VARIANTS = {
    "alexander": "alex", "alexandre": "alex", "nicholas": "nick",
    "michael": "mike", "matthew": "matt", "christopher": "chris",
    "maxime": "max", "zachary": "zach", "joshua": "josh", "samuel": "sam",
    "benjamin": "ben", "daniel": "dan", "jonathan": "jon",
    "steven": "steve", "gregory": "greg", "patrick": "pat",
}

def norm_name(s):
    """Same normalization rules as the Layer 1 engine / age join."""
    if pd.isna(s):
        return ""
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    s = s.lower().replace("-", " ")
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"[.'\u2019]", "", s)
    s = re.sub(r"\b(jr|sr|iii|ii|iv)\b", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    parts = s.split()
    if parts:
        parts[0] = _VARIANTS.get(parts[0], parts[0])
    return " ".join(parts)

POSGRP = {"Center": "F", "Left Wing": "F", "Right Wing": "F",
          "Defense": "D", "Goaltender": "G"}

LOG = []
def log(msg=""):
    print(msg)
    LOG.append(str(msg))


def cap_path(t0, k):
    """D11: the ceiling a GM standing in season t0 would plan with for
    season t0+k. k=0 -> the known ceiling; k>=1 -> grown at CAP_GROWTH.
    No realized future ceilings, ever."""
    base = CAP_CEILING[t0]
    return base * (1 + CAP_GROWTH) ** k


def league_min_path(season):
    """League minimum for a season: published schedule, grown past its end."""
    if season in LEAGUE_MIN_SALARY:
        return LEAGUE_MIN_SALARY[season]
    last = max(LEAGUE_MIN_SALARY)
    return LEAGUE_MIN_SALARY[last] * (1 + MIN_GROWTH) ** (season - last)


# ---------------------------------------------------------------------------
# v1.3: the information date and the contract chain
# ---------------------------------------------------------------------------
# Confidential vendor file, read-only. The spine carries no signing date, so
# it is joined from here by contract_id (the key player_dashboard.py uses).
F_PP_CONTRACTS = Path(os.environ["PUCKPEDIA_CONTRACTS_XLSX"])


def page_date(t0):
    """The date a season-t0 page comes into force: July 1 of t0. Every input
    the page reads (seasons t0-1 and earlier) is complete by then."""
    return pd.Timestamp(year=int(t0), month=7, day=1)


def check_as_of(t0, as_of):
    """Default the as-of date to the page date, and refuse a date outside the
    page's window [July 1 of t0, June 30 of t0+1]. Earlier, the page's own
    inputs are not all complete; later, the next page's inputs exist and
    valuing on this page would ignore them."""
    as_of = page_date(t0) if as_of is None else pd.Timestamp(as_of)
    assert page_date(t0) <= as_of < page_date(t0 + 1), (
        f"as-of date {as_of.date()} is outside the {t0} page's window "
        f"({page_date(t0).date()} to "
        f"{(page_date(t0 + 1) - pd.Timedelta(days=1)).date()})")
    return as_of


def valuation_as_of(contract_id, t0, signed):
    """OPEN DECISION 2 (Thomas, 2026-10-05): the date a contract is valued at on
    page t0 when t0 is its FIRST season. A contract signed after 1 July of t0
    (and inside the page's window, to 30 June of t0+1) is valued at its SIGNING
    date, so its own chance of playing reads it as signed (investigation E2: log
    loss 0.2632 against 0.3309 at 1 July). Returns that date, or None (1 July,
    the page date) for a contract signed by 1 July or with no signing date on
    file. Only the chance of playing and the D28 chain read the date; the page's
    rate and games share are unchanged (ContractForecaster.forecast)."""
    sg = signed.get(int(contract_id)) if contract_id is not None else None
    if sg is None or pd.isna(sg):
        return None
    sg = pd.Timestamp(sg)
    return sg if page_date(t0) < sg < page_date(t0 + 1) else None


def load_signing_dates():
    """contract_id -> PuckPedia signing date (NaT where not on file)."""
    pp = pd.read_excel(F_PP_CONTRACTS, usecols=["contract_id", "signing_date"])
    assert pp["contract_id"].is_unique, "PuckPedia export: duplicate contract_id"
    dates = pd.to_datetime(pp["signing_date"], errors="coerce")
    return dict(zip(pp["contract_id"].astype(int), dates))


def contract_spans_at(rows, signed, as_of):
    """v2.2 (2026-10-19; Thomas: "Everywhere, re-lock", "Full term until buyout"): the seasons each of ONE player's
    contracts covers as known on `as_of`, from his spine rows (the contract table is as played).
    {contract_id: (first, end, last_played)}; a contract that covers nothing on the date is left out.
      * a deal that ended early (pp_cut_short, a buyout) runs to its SIGNED end (pp_signed_end) when the valuation
        is dated before the buyout became known (pp_off_contract), and to its last season played on or after it
      * a deal that a later one replaced: when contract B, signed after A and on or before `as_of`, starts inside
        A's span, A ends the season before B starts (Ilya Kovalchuk's Los Angeles deal, terminated, then his
        Montreal one; Brooks Orpik's bought-out Washington deal, then his next one). An extension starts after A's
        end and replaces nothing. A contract without a signing date is never dated against another."""
    out = {}
    g = rows.groupby("contract_id")
    first = g["season_start"].min()
    last = g["season_start"].max()
    has = "pp_signed_end" in rows.columns
    for cid in first.index:
        c = int(cid)
        end = int(last[cid])
        if has:
            r0 = rows.loc[rows["contract_id"] == cid].iloc[0]
            off = pd.to_datetime(r0.get("pp_off_contract"), errors="coerce")
            cut = r0.get("pp_cut_short", 0)          # blank on rows other scripts add (the 2017 page's CapWages deals)
            if pd.notna(cut) and int(cut) and pd.notna(off) and as_of < off:
                end = int(r0["pp_signed_end"])
        out[c] = [int(first[cid]), end, int(last[cid])]
    for a, (fa, ea, _) in list(out.items()):
        sa = signed.get(a, pd.NaT)
        if pd.isna(sa):
            continue
        later = [fb for b, (fb, _, _) in out.items()
                 if b != a and pd.notna(signed.get(b, pd.NaT)) and sa < signed[b] <= as_of and fa <= fb <= ea]
        if later:
            out[a][1] = min(later) - 1
    return {c: tuple(v) for c, v in out.items() if v[1] >= v[0]}


def contract_chain(spine, player_id, t0, signed, as_of):
    """The contracts a team holds for this player as of `as_of`, in order.

    v2.2 (2026-10-19): read from contract_spans_at, so a deal counts its full signed term until its buyout and a
    replaced deal ends where its replacement starts. The contract being played in t0 is the one covering t0 on the
    date; when two do (a deal and the one that replaced it before the date is known, or duplicate records), the one
    signed most recently on or before `as_of`, else the earliest signed (until v2.1: the first row found, which
    charged Kovalchuk's trade to Washington his terminated Los Angeles deal). Then repeatedly adds the contract that
    STARTS the season after the chain ends -- an extension -- provided its signing date is on or before `as_of`.
      * join key: contract_id within this player's spine rows
      * contiguity: an extension must start at end + 1; a later contract
        after a gap is not an extension of this one and is never added
      * missing signing date: never added (conservative, cannot be dated)
      * two candidates starting the same season (duplicate records): the
        lower contract_id, so the choice is deterministic
    Returns [] when no contract is active in t0."""
    rows = spine[spine["player_id"] == player_id]
    if rows.empty:
        return []
    spans = contract_spans_at(rows, signed, as_of)
    cover = [c for c, (f, e, _) in spans.items() if f <= t0 <= e]
    if not cover:
        return []
    known = [c for c in cover if pd.notna(signed.get(c, pd.NaT)) and signed[c] <= as_of]
    if known:
        cid = max(known, key=lambda c: (signed[c], -c))
    else:
        cid = min(cover, key=lambda c: (pd.isna(signed.get(c, pd.NaT)),
                                         signed.get(c, pd.NaT) if pd.notna(signed.get(c, pd.NaT)) else pd.Timestamp.max,
                                         c))
    chain = [cid]
    while True:
        nxt = sorted(c for c, (f, _, _) in spans.items()
                     if f == spans[chain[-1]][1] + 1 and c not in chain
                     and pd.notna(signed.get(c, pd.NaT)) and signed[c] <= as_of)
        if not nxt:
            return chain
        chain.append(nxt[0])


def chain_rows(spine, player_id, chain, t0, signed, as_of):
    """v2.2 (2026-10-19): the chain's contract seasons from t0 on, one row per season, as known on `as_of`: each
    contract's played rows to its end on the date (contract_spans_at), plus, for a deal valued before its buyout, the
    seasons signed for after its last season played, each a copy of its last played row (its cap hit)
    (after_buyout = 1). Every caller that prices a chain builds its rows here."""
    rows = spine[spine["player_id"] == player_id]
    spans = contract_spans_at(rows, signed, as_of)
    parts = []
    for c in chain:
        f, e, lp = spans[c]
        own = rows[(rows["contract_id"] == c) & (rows["season_start"] <= e)].copy()
        own["after_buyout"] = 0
        parts.append(own)
        if e > lp:
            base = own.sort_values("season_start").iloc[[-1]]
            for y in range(lp + 1, e + 1):
                x = base.copy()
                x["season_start"], x["season"], x["after_buyout"] = y, f"{y}-{y + 1}", 1
                for col in ("cs_cap_hit", "cs_aav", "cs_nhl_salary", "cs_minors_salary", "cs_signing_bonus",
                            "cs_perf_bonuses"):
                    if col in x.columns:
                        x[col] = np.nan
                parts.append(x)
    out = pd.concat(parts, ignore_index=True)
    return out[out["season_start"] >= t0].sort_values("season_start")


class SkaterProjector:
    """Builds the contract spine and signing dates once, then answers
    per-contract projection queries with xNPV 1's forecasts."""

    def __init__(self, model=None):
        # `model` is accepted for callers written when two models ran.
        assert model in (None, MODEL_NAME), (
            f"unknown skater model {model!r}; only {MODEL_NAME} remains "
            "(xNPV 0 archived 2026-10-02)")
        self.model = MODEL_NAME
        self._forecaster = None

        # ---- contract spine: seasons, costs, birthdates ---------------------
        #   * goalies are dropped here (contract_npv prices them separately)
        #   * join key to xNPV 1: nk = normalised "first last" + "|" + F/D,
        #     the key player_season_table builds as pkey; NAME_ALIASES
        #     resolves the one known collision
        #   * cost: PuckPedia's cap hit (2026-10-19; until then the clause pipeline's first)
        cs = pd.read_csv(F_SEASON_SPINE)
        sk = cs[cs["position"] != "Goaltender"].copy()
        sk["posgrp"] = sk["position"].map(POSGRP)
        sk["full_name"] = sk["first_name"].astype(str) + " " + sk["last_name"].astype(str)
        # 2026-10-14: the WAR spelling for ids war_name_crosswalk.py matched (Dadonov, Beniers, Peterka ...)
        import contract_source as _CS
        sk["full_name"] = _CS.war_full_name(sk, sk["full_name"])
        sk["nname"] = sk["full_name"].map(norm_name)
        def make_key(row):
            alias = NAME_ALIASES.get((row["nname"], row["posgrp"]))
            return (alias if alias else row["nname"]) + "|" + row["posgrp"]
        sk["nk"] = sk.apply(make_key, axis=1)
        # 2026-10-19 (Thomas: "PuckPedia's"): PuckPedia's cap hit, the source the price line is fitted on. Until
        # v2.1 the clause data's figure came first, which on 700 contract-seasons differed from PuckPedia's on the
        # same contract (Giroux $9.525M against $8.275M) and on others was another contract's (Marleau).
        sk["cost"] = sk["model_cap_hit"].astype(float)     # 2026-10-20: the clause figure after a late signing's year 1
        sk["bd"] = pd.to_datetime(sk["birthdate"], errors="coerce")
        self.spine = sk

        # ---- signing dates, for deciding which extensions are known (v1.3) --
        self.signed = load_signing_dates()

    @property
    def forecaster(self):
        """xNPV 1's per-page forecasts, built on first use."""
        if self._forecaster is None:
            import skater_forecast
            self._forecaster = skater_forecast.ContractForecaster()
        return self._forecaster

    def age_at(self, birthdate, season_start):
        """Integer age on September 15 of the season's STARTING year (the age_join.py
        convention since 2026-10-14). Reported on each row; xNPV 1 reads its own ages."""
        if pd.isna(birthdate):
            return None
        ref = pd.Timestamp(year=season_start, month=9, day=15)
        a = ref.year - birthdate.year - (
            (ref.month, ref.day) < (birthdate.month, birthdate.day))
        return int(a)

    def project_contract(self, player_id, valuation_season, as_of=None):
        """All remaining seasons of the contract active at t0, plus every
        extension signed on or before `as_of` (default July 1 of t0), valued
        from the standpoint of `valuation_season` (t0). One row per season
        k = 0..end of the chain; empty when the player has no contract in t0
        or xNPV 1 has no forecast for him on this page."""
        as_of = check_as_of(valuation_season, as_of)
        chain = contract_chain(self.spine, player_id, valuation_season,
                               self.signed, as_of)
        if not chain:
            return pd.DataFrame()
        cid = chain[0]                    # the contract being played in t0
        # v2.2: the chain's seasons as known on as_of (a deal valued before its buyout runs its signed term)
        rows = chain_rows(self.spine, player_id, chain, valuation_season, self.signed, as_of)
        # GUARD: k is the row position, so the chain must give exactly one
        # row per consecutive season. A duplicate season row would shift
        # every later season's discount, chance of playing and cap path.
        ss = rows["season_start"].to_numpy()
        assert len(ss) and ss[0] == valuation_season and (
            np.diff(ss) == 1).all(), (
            f"player {player_id} t0={valuation_season}: contract chain "
            f"{chain} does not give one row per consecutive season: {list(ss)}")
        nk = rows.iloc[0]["nk"]
        return self._project_xnpv1(player_id, valuation_season, as_of, rows, cid, nk)

    def _project_xnpv1(self, player_id, valuation_season, as_of, rows, cid, nk):
        """One row per contract season: the WAR and chance of playing from
        xNPV 1, priced on xNPV 1's price line.

        For season k (k = 0 is the valuation season, unplayed on 1 July):
          projected_war  xNPV 1's WAR if he plays, rate_82 x gp_share
          p_play         xNPV 1's chance he plays that season, contract
                         status read at `as_of` (1 July of the page unless an
                         in-season date is given); contract_npv multiplies
                         the value by it (D16(i): survival on the value side)
          value_dollars  E[max(price, league minimum)] with the price on
                         xNPV 1's line (position slope) and the ex-ante cap
                         path, the spread being xNPV 1's own miss at k
                         (skater_forecast.war_if_plays_sd), k = 0 included
        Returns an empty frame when xNPV 1 has no anchor for the player on
        this page (no qualifying season in its three-season window or the
        returning-player lookback)."""
        from skater_forecast import war_if_plays_sd, MODEL_NAME
        horizon = len(rows) - 1
        fc = self.forecaster.forecast(nk, valuation_season, horizon, as_of)
        if fc is None:
            return pd.DataFrame()
        age = self.age_at(rows.iloc[0]["bd"], valuation_season)
        _posgrp = posgrp_from_nk(nk)
        # v1.6: xNPV 1's own price line once locked, Stage 3 until then.
        # v2.0 (directive 4): the TERM-IN line, priced on the term REMAINING at
        # the valuation date, the same for every remaining season (the chain's
        # seasons from t0 on, extensions signed by as_of included; at the first
        # season of a contract this is its full length). The term-free line is
        # priced beside it as the sensitivity.
        _alpha, _bf, _bd, _gamma, _line = price_constants(MODEL_NAME)
        _slope = _bd if _posgrp.startswith("D") else _bf
        _af, _bff, _bdf, _gf, _linef = price_constants(MODEL_NAME, term_free=True)
        _slopef = _bdf if _posgrp.startswith("D") else _bff
        _alpha += defence_intercept(_posgrp); _af += defence_intercept(_posgrp, term_free=True)
        term_years = len(rows)
        out = []
        for k, (_, r) in enumerate(rows.iterrows()):
            f = fc.iloc[k]
            assert int(f["h"]) == k, "forecast rows out of step with contract seasons"
            season = int(r["season_start"])
            w = float(f["war_if_plays"])
            ceil = cap_path(valuation_season, k)
            lm = league_min_path(season)
            term_k = signed_term(r, term_years) if TERM_BASIS == "original" else term_years
            val_raw = (_alpha + _slope * w + _gamma * term_k) * ceil
            sd_w = war_if_plays_sd(k)
            val = expected_floored_value(val_raw, _slope * sd_w * ceil, lm)   # D10 floor
            val_raw_f = (_af + _slopef * w) * ceil                            # term-free
            val_f = expected_floored_value(val_raw_f, _slopef * sd_w * ceil, lm)
            out.append({
                "player_id": player_id, "full_name": r["full_name"],
                "contract_id": int(r["contract_id"]),
                "active_contract_id": cid,
                "is_extension": int(r["contract_id"]) != cid,
                "as_of": as_of.date().isoformat(),
                "season_start": season, "k": k,
                "valuation_season": valuation_season, "age_at_valuation": age,
                "model": MODEL_NAME,
                "anchor_war": float(f["tw_WAR"]),          # xNPV 1's trailing total
                "anchor_source": "stale_history" if f["stale_history"] else "trailing_3",
                "path": MODEL_NAME,
                "decay_ratio": np.nan, "multiplier_applied": np.nan,
                "ratio_floored": False, "decay_ratio_raw": np.nan,
                "rate_82": float(f["rate_82"]), "gp_share": float(f["gp_share"]),
                "projected_war": w,
                "p_play": float(f["p_play"]), "p_play_dated": f["p_play_dated"],
                "expected_war": float(f["p_play"]) * w,
                "extrapolated": bool(f["extrapolated"]),
                "cap_ceiling_exante": ceil, "league_min": lm,
                "posgrp": _posgrp, "slope_used": _slope,
                "alpha_used": _alpha, "price_line": _line,
                "term_years": term_k, "gamma_used": _gamma,
                "term_premium_dollars": _gamma * term_k * ceil,
                "value_dollars_term_free": val_f,
                "surplus_dollars_term_free": val_f - r["cost"],
                "value_dollars": val, "floor_bound": val_raw < lm,
                "value_point_estimate": max(val_raw, lm),
                "uncertainty_correction": val - max(val_raw, lm),
                "proj_sd_war": sd_w,
                "sd_placeholder": False,
                "cost_dollars": r["cost"],
                "surplus_dollars": val - r["cost"],
            })
        return pd.DataFrame(out)


# ---------------------------------------------------------------------------
# VALIDATION BATTERY (runs when executed directly; v2.0 tests xNPV 1)
# ---------------------------------------------------------------------------
def validate():
    log("=" * 74)
    log("LAYER 2 VALIDATION BATTERY  (xNPV 1)")
    log("=" * 74)

    # ---- 1. the price lines ---------------------------------------------------
    # Stage 3 must equal the value engine's locked constants (one definition
    # in the project), and xNPV 1 must be priced on its own locked line, not
    # the provisional fallback.
    import skater_value_engine as SVE
    L = SVE.NEW_LOCKED
    gap = max(abs(ALPHA - L["alpha"]), abs(BETA - L["beta"]), abs(BETA_D_ADD - L["beta_d_add"]))
    log(f"\n[1] Stage 3 constants equal skater_value_engine.NEW_LOCKED: largest gap {gap:.1e}")
    assert gap < 1e-10, "this file's Stage 3 constants differ from the value engine's"
    assert XNPV1_RATE is not None, "XNPV1_RATE is None: xNPV 1 would price on the provisional line"
    a, bf, bd, g, line = price_constants()
    af, bff, bdf, _gf, linef = price_constants(term_free=True)
    c = CAP_CEILING[2025]
    log(f"    in force: {line}: ${a * c / 1e6:.3f}M + ${bf * c / 1e6:.3f}M per forecast win "
        f"(forwards), ${bd * c / 1e6:.3f}M (defence), + ${g * c / 1e6:.3f}M a season per year of "
        f"remaining term, at the ${c / 1e6:.1f}M ceiling")
    log(f"    sensitivity: {linef}: ${af * c / 1e6:.3f}M + ${bff * c / 1e6:.3f}M per forecast win "
        f"(forwards), ${bdf * c / 1e6:.3f}M (defence)")

    # ---- 2. the floor formula against a simulation ----------------------------
    # E[max(X, F)] for X ~ N(mu, sd): closed form against 4M draws, tolerance
    # five of the simulation's own standard errors.
    log("\n[2] E[max(price, floor)], closed form against 4,000,000 draws:")
    rng = np.random.default_rng(36)
    for mu, sd, fl in ((0.5e6, 1.5e6, 0.775e6), (0.9e6, 1.0e6, 0.775e6), (3.0e6, 2.5e6, 0.775e6)):
        x = np.maximum(rng.normal(mu, sd, 4_000_000), fl)
        cf = expected_floored_value(mu, sd, fl)
        se = x.std() / np.sqrt(len(x))
        log(f"    point ${mu / 1e6:.2f}M, spread ${sd / 1e6:.2f}M: closed ${cf:,.0f}  "
            f"simulated ${x.mean():,.0f}  (gap ${abs(cf - x.mean()):,.0f}, 5 s.e. ${5 * se:,.0f})")
        assert abs(cf - x.mean()) < 5 * se, "the floor formula disagrees with the simulation"

    # ---- 3. priced contracts: the arithmetic, row by row ----------------------
    # A fixed sample of contracts at their first 2018-2025 season. Each priced
    # season is recomputed from the forecast, the price line, the cap path and
    # the floor, and must match to a millionth of a dollar.
    from skater_forecast import war_if_plays_sd
    sp = SkaterProjector()
    firsts = (sp.spine[sp.spine["season_start"].between(2018, 2025)]
              .sort_values(["contract_id", "season_start"])
              .groupby("contract_id", as_index=False).first())
    sample = firsts.sample(min(300, len(firsts)), random_state=7)
    priced, unpriced, rows_checked, worst = 0, 0, 0, 0.0
    for _, r in sample.iterrows():
        t0 = int(r["season_start"])
        pr = sp.project_contract(int(r["player_id"]), t0)
        if pr.empty:
            unpriced += 1
            continue
        priced += 1
        assert (pr["model"] == MODEL_NAME).all() and (pr["price_line"] == line).all()
        assert list(pr["k"]) == list(range(len(pr))), "seasons out of order"
        assert pr["p_play"].between(0, 1).all(), "a chance of playing outside [0, 1]"
        fc = sp.forecaster.forecast(r["nk"], t0, len(pr) - 1)
        slope = bd if posgrp_from_nk(r["nk"]).startswith("D") else bf
        slopef = bdf if posgrp_from_nk(r["nk"]).startswith("D") else bff
        assert TERM_BASIS == "original" or (pr["term_years"] == len(pr)).all(), "the remaining term is not the seasons left"
        for k, x in pr.iterrows():
            ceil = cap_path(t0, int(x["k"]))
            wk = float(fc.iloc[int(x["k"])]["war_if_plays"])
            sd_ = war_if_plays_sd(int(x["k"]))
            lm_ = league_min_path(int(x["season_start"]))
            raw = (a + defence_intercept(posgrp_from_nk(r["nk"])) + slope * wk + g * len(pr)) * ceil
            want = expected_floored_value(raw, slope * sd_ * ceil, lm_)
            want_f = expected_floored_value((af + defence_intercept(posgrp_from_nk(r["nk"]), True) + slopef * wk) * ceil, slopef * sd_ * ceil, lm_)
            worst = max(worst, abs(want - x["value_dollars"]), abs(want_f - x["value_dollars_term_free"]))
            assert x["value_dollars"] >= x["league_min"] - 1e-6, "a season valued below the minimum"
            rows_checked += 1
    log(f"\n[3] {len(sample)} sampled contracts (first 2018-2025 season): {priced} priced, "
        f"{unpriced} with no xNPV 1 forecast on their page")
    log(f"    {rows_checked:,} seasons recomputed from forecast, line, cap path and floor: "
        f"largest gap ${worst:.2e}")
    # Most contracts have a forecast (2,759 of the skaters in the 2026-10-02 sweep);
    # fewer than half would mean the spine-to-forecast join has broken.
    assert priced >= 0.5 * len(sample), "under half the sampled contracts are priced: check the name join"
    assert worst < 1e-6, "priced seasons do not reproduce from their inputs"

    # ---- 4. spot demos ----------------------------------------------------------
    log("\n[4] spot demos:")
    for name, t0 in (("Connor McDavid", 2024), ("Brad Marchand", 2023), ("Matvei Michkov", 2025)):
        pid = sp.spine[(sp.spine["full_name"] == name)
                       & (sp.spine["season_start"] == t0)]["player_id"]
        if pid.empty:
            log(f"    {name}: no contract-season at {t0}")
            continue
        pr = sp.project_contract(int(pid.iloc[0]), t0)
        if pr.empty:
            log(f"    {name}: no xNPV 1 forecast at {t0}")
            continue
        log(f"    {name} from {t0} (age {pr.iloc[0]['age_at_valuation']}, "
            f"trailing total {pr.iloc[0]['anchor_war']:.2f} WAR):")
        for _, x in pr.iterrows():
            log(f"      {x['season_start']}-{str(x['season_start'] + 1)[2:]}  k={x['k']}  "
                f"WAR if plays {x['projected_war']:+.2f}  plays {x['p_play']:.3f}  "
                f"value ${x['value_dollars'] / 1e6:5.2f}M  cost ${x['cost_dollars'] / 1e6:5.2f}M  "
                f"surplus ${x['surplus_dollars'] / 1e6:+6.2f}M" + ("  [floor]" if x["floor_bound"] else ""))

    Path(OUT_LOG).write_text("\n".join(LOG), encoding="utf-8")
    log(f"\nrun log written: {OUT_LOG}")


if __name__ == "__main__":
    validate()
