"""
=============================================================================
 rfa_terminal_value.py   v2.10                      Phase 1c

 v2.10 (2026-12-29, Thomas: "Yes, switch it"): arbitration eligibility is counted from his professional games known at the
 valuation (arb_count.py, CBA 12.1(a), NHL + AHL + ECHL). PuckPedia's mark (v2.4 below) stands only for a player who
 cannot be counted: it is made when the contract ends and appears to follow what the club then did with him.

 v2.9 (2026-10-20, Thomas: "Fix the QO look ahead"): PuckPedia's expiry "UFA no QO" records the club's decision not to
 qualify, made at the qualifying-offer deadline after the contract's last season. A valuation dated before free agency
 opens that summer reads it as "RFA" (expiry_known): the control years are valued, and the D14(c) qualify-or-walk gate
 prices the chance the club walks away, as for every RFA expiry. From that day the label is known and stands. Was: zero
 control years whatever the valuation's date (706 contracts end "UFA no QO").

 v2.7 (2026-10-18): the CBA age on the calendar (cba_age), not floor(days / 365.25). v2.6: rights (expired_contract_id).
 v2.5 (2026-10-14, Thomas): the arbitration price's WAR is "consistent with the forecast"
 (reading (a)): skater_forecast.ContractForecaster.arbitration_war, xNPV 1's own start rebuilt at each
 control season from the page's information (observed seasons before the page, the page's forecast
 from it on) times its games share; it replaces the raw 50/30/20 of season totals (arb_trailing,
 removed). Every RFA-expiring contract in the export carries the flag (2,759 of 2,759), so the
 signing age below is not read for any priced contract today.
 Also (Thomas: "all aging checks should be consistent"): where PuckPedia has no
 eligibility flag, the CBA 12.1(a) need reads his age on September 15 of the year he SIGNED his
 entry-level contract (elc_signing_dates.csv; signing_year()), his first NHL season standing in
 only without a date.

 v2.4 (2026-10-13) ADOPTED (Thomas: "I say adopt. I say use PuckPedia's
 flag"): the arbitration cost is the HEADLINE (tv_adjusted). Eligibility
 comes from PuckPedia's `arbitration_eligible` on the contract whose expiry
 he faces: 1 = eligible from the first control season, 0 = from the second
 (92.4% of 225 such players were eligible a one-year deal later); the CBA
 12.1(a) count only where a contract has no flag. STATED LIMITATION: the flag
 is set at the contract's expiry, so a valuation dated earlier reads
 eligibility as of a later date (Thomas chose it knowing this). The QO chain
 without arbitration, the headline until now, is reported beside it as
 tv_adjusted_qo. The term-free sensitivity prices the arbitration cost on the
 term-free line too.

 v2.3 (2026-10-13) THE ARBITRATION COST, beside the headline (agreed with the
 supervisor 2026-10-13 to build and compare; rule set by Thomas: "Use NPV1
 price line, floor it at the QO, same rule for picks and players"). Once a
 player is eligible for salary arbitration (CBA 12.1(a)), a control season
 costs the higher of the qualifying offer and the contract line's price (one
 year of term) of his 50/30/20 trailing WAR; the next qualifying offer is
 computed on what he was paid. Seasons before the valuation season enter at
 what he did; seasons from it on at the forecast's WAR if he plays, each
 counted as a played season toward eligibility (Thomas, 2026-10-13). Its own
 D13 truncation and the same control-year weights; reported as tv_adjusted_arb.
 The headline (tv_adjusted) is unchanged. See arb_* below; the pick curve
 (pick_curve.py v1.3) applies the same rule to drafted players.

 v2.2 (2026-10-05) open decision 1 (Thomas): P(plays | qualified) is measured on
 players who played one NHL game or more in the contract's final season (the
 event the chain starts from), not 10+ games in one of the three seasons before.

 v2.1 (2026-10-05) open decision 1 (Thomas): each control year is weighted by
 P(qualified) x P(plays | qualified), both by bucket and measured on every run
 (TerminalValuer.control_weight), and the chain starts from his chance of
 playing the contract's final season instead of 1.0.
 v2.1 (2026-10-05) directive 4, detail 3: a control year is a one-year
 qualifying offer, so it is priced on the term-in line at ONE year of term
 (CONTROL_TERM); the term-free line is priced beside it (its own D13
 truncation), and the summary carries tv_adjusted_term_free.

 v2.0 (2026-10-02) xNPV 0 archived. Control years are valued on xNPV 1 only:
 its WAR if he plays for each control season, priced on xNPV 1's line
 (skater_forward_projection.price_constants), and the D14(c) qualify rates
 are bucketed on xNPV 1's forecast. The anchor-and-ratio branch, the
 price-rate adapter that read whatever constants the projection exported,
 and price_for()'s two-model dispatch are removed; the file as it stood is
 in git at 7f91f0e. The validation battery now runs on xNPV 1.

 v1.5 (2026-10-02) xNPV 1's control years are priced on xNPV 1's price line
 (skater_forward_projection.price_constants: XNPV1_RATE once locked, Stage 3
 until then), and the D14(c) qualify rates are calibrated on the quantity they
 are applied to: under xNPV 1 each observed qualify-or-walk decision is
 bucketed on xNPV 1's forecast of WAR if he plays for the season after the
 contract ends (page = that season), not on the trailing 60/40 total. A
 decision with no forecast enters the negative bucket, as a decision with no
 trailing total always has (Stage 4 fix). xNPV 0 is unchanged.

 v1.4 (2026-10-02) under xNPV 1 (skater_forward_projection.SKATER_MODEL,
 the default) each control year's WAR is xNPV 1's WAR if he plays for that
 season, from the same page fit as the contract seasons. The D14(c)
 qualify-rate chain, the qualifying-offer costs, the D13 truncation and the
 D10 floor are unchanged. Under "xNPV 0" the anchor-and-ratio walk runs as
 before; this file's validation battery runs on it.

 v1.3 (2026-09-13) the control years attach to the END of the contracts
 the team holds on the as-of date, not to the contract being played. With
 no signed extension that is the same contract as before, so nothing else
 moves. With one, the extension's own expiry decides: a player extended
 into his UFA years carries no RFA control value (he was being valued at
 the qualifying offer for years he had already signed away), and a player
 extended as an RFA carries control years after the extension, costed
 off the extension's final salary. Chain rule and as-of window live in
 skater_forward_projection.contract_chain / check_as_of.

 v1.2 (2026-07-28) rebuilt from the verified 2026-07-06 Drive copy, with:
   * a position-split price adapter (Stage 3) that detects what the
     projection module exports and fails loudly if it recognises neither
     shape,
   * item 1.10, the qualifying-offer salary fallback, as option 3: prefer a
     real salary anywhere on the contract, tag and report the substitute,
   * the Stage 4 retention-calibration fix: a player with no recent NHL
     games is treated as below replacement rather than dropped from the
     sample, with the pre-fix table computed alongside for comparison.
 NOT VERIFIED against the local post-review copy. Run it and compare.
=============================================================================
 WHAT THIS DOES (plain English)
 ------------------------------
 When a contract ends, the asset doesn't always end with it. If the player
 exits into UNRESTRICTED free agency, the team keeps nothing -- terminal
 value is zero (locked). But if he exits into RESTRICTED free agency, the
 team still owns his negotiating rights for every season until he reaches
 UFA eligibility. Those "control years" have real value: the team can
 retain the player by extending a QUALIFYING OFFER (QO) -- a CBA-formula
 one-year offer -- which is typically far below what his production is
 worth on the open market. This module prices that.

 THE LOCKED METHODOLOGY (from Resolved Decisions, coded here for the
 first time): re-run the player model over the expected RFA-control years
 at projected qualifying-offer cost, using the WAR-only rate (which under
 D7 is simply THE locked skater rate -- one market, no length terms, so
 the original reason for insisting on WAR-only, that remaining control
 years are not "expected contract length", is honored automatically).

 HOW A TERMINAL VALUE IS BUILT
 -----------------------------
 For a contract valued from season t0 (same standpoint as Layer 2):
   1. Contract end + expiry status from the spine. UFA or "UFA no QO"
      (team already declined to qualify) -> terminal value = 0. Done.
   2. RFA -> control seasons run from (end + 1) to (ufa_year - 1).
   3. VALUE side: the Layer 2 projection simply keeps walking -- same
      trailing anchor at t0, same aging-curve decay path (D3), same
      replacement-reversion for negative anchors (D12 v3), same ex-ante
      cap path (D11), same league-minimum floor (D10). A control year is
      just another future season of the same player.
   4. COST side: the CBA qualifying-offer formula, iterated year over
      year (each QO is a one-year deal; the next QO escalates off it),
      floored at the league minimum. Era-aware bands -- see QO RULES.
   5. D13 (flagged for the end-of-session batch): control is a RIGHT,
      not an obligation. The team qualifies while the player is worth
      it and walks away when he isn't -- and once they walk away, the
      remaining control years vanish (you cannot skip a year and
      re-qualify later). So the terminal value TRUNCATES at the first
      control year whose projected surplus goes negative. The untruncated
      raw sum is also reported so the choice is visible in the output.

 QO RULES (verified against PuckPedia / CBA summaries, 2026-07-05)
 -----------------------------------------------------------------
 QOs are computed on BASE SALARY (excluding signing bonuses), one year:
   Offseasons through summer 2026 (the 2013/2020 CBA):
     salary <= $660K            -> 110%
     $660K < salary < $1.0M     -> 105%, capped at $1.0M
     salary >= $1.0M            -> 100%
     PLUS, for contracts signed after July 2020: the QO cannot exceed
     120% of the contract's CAP HIT (anti-front-loading rule). Signing
     date is not in the spine, so "contract starts 2020+" is the proxy
     (documented approximation; the rule only ever binds on heavily
     front-loaded deals, which are rare among RFA-expiring contracts).
   Offseasons from summer 2026 (the 2026 CBA):
     salary <= $1.25M           -> 110%
     $1.25M < salary < $1.75M   -> 105%, capped at $1.75M
     salary >= $1.75M           -> min(100% of salary, 120% of cap hit)
   Every QO is floored at that season's league minimum.
 EX-ANTE CAVEAT (same class as the league-min schedule note in D11): the
 2026 bands were unknown before Sept 2025, so early-dated valuations
 technically could not have known them. Third-order -- the band change
 moves QOs of sub-$1.75M players by <= 10% -- documented, not modeled.

 DATA NOTES
 ----------
 * Final-year base salary: cs_nhl_salary where the clause pipeline matched
   the season (66% of RFA-expiring contracts), else pp_aav as a documented
   fallback (aav ~= salary for non-front-loaded deals; source flagged).
 * 6 contracts (of 1,973) carry pp_expiry = RFA but zero computed control
   years (ufa_year inconsistency) -- terminal value 0, flagged in output.
=============================================================================
"""

import os
from pathlib import Path

import numpy as np
import pandas as pd

import arb_count
import skater_forward_projection as _sfp
from skater_forward_projection import (SkaterProjector, cap_path,
                                       league_min_path, contract_chain,
                                       check_as_of)

# ---------------------------------------------------------------------------
# THE PRICE LINE (v2.0)
# ---------------------------------------------------------------------------
# One definition in the project: skater_forward_projection.price_constants(),
# which returns xNPV 1's locked line (XNPV1_RATE). A control year is priced on
# the same line as the contract seasons before it, so the two cannot drift.
# v2.1 (directive 4, detail 3, Thomas 2026-10-05): a control year is a one-year
# qualifying offer, so it is priced on the term-in line at ONE year of term;
# the term-free line is priced beside it as the sensitivity.
ALPHA, BETA_F, BETA_D, GAMMA_TERM, _RATE_MODE = _sfp.price_constants()
ALPHA_TF, BETA_F_TF, BETA_D_TF, _G_TF, _RATE_MODE_TF = _sfp.price_constants(term_free=True)
CONTROL_TERM = 1


def price(projected_war, posgrp, ceiling, term_free=False):
    """Value of one control season, in dollars, before the league-minimum
    floor: the term-in line at CONTROL_TERM years, or the term-free line.
    posgrp is 'F' or 'D' (the flat amount for a defenceman applies to 'D')."""
    if term_free:
        beta = BETA_D_TF if str(posgrp).upper().startswith("D") else BETA_F_TF
        return (ALPHA_TF + _sfp.defence_intercept(posgrp, True) + beta * projected_war) * ceiling
    beta = BETA_D if str(posgrp).upper().startswith("D") else BETA_F
    return (ALPHA + _sfp.defence_intercept(posgrp) + beta * projected_war + GAMMA_TERM * CONTROL_TERM) * ceiling


# ---------------------------------------------------------------------------
# THE ARBITRATION COST (v2.3, Thomas 2026-10-13), reported BESIDE the headline.
# Shared with contract_npv.py's goalie branch; pick_curve.py v1.3 states the same rule.
# ---------------------------------------------------------------------------
# CBA 2013 Section 12.1(a) (text read 2026-10-13, media.nhl.com/site/asset/public/ext/CBA.pdf p.57):
# first-contract signing age 18-20 needs 4 years of professional experience, 21 needs 3, 22-23
# need 2, 24 and older 1; a year is 10+ NHL games at 18-19, 10+ professional games under a contract
# at 20+; 12.1(c) age is as of September 15 of the year he first signs. PROXIES (ours): signing age
# = his age on September 15 of his first NHL season; a professional year = 10+ NHL games (no AHL
# data, so eligibility comes later than in fact), pro-rated in the short seasons.
ARB_NEED = lambda age: 4 if age <= 20 else 3 if age == 21 else 2 if age <= 23 else 1
ARB_GP = {2012: 6, 2019: 9, 2020: 7}            # 10 games x 48/82, 70/82, 56/82, rounded up
SEP15_BEFORE_FEB1 = 0.0                        # 2026-10-14: the season table's age is on September 15


def cba_age(birth, year):
    """v2.7 (2026-10-18, the bug sweep): his age on September 15 of `year` (CBA 9.2, 12.1(c)), counted on the calendar:
    the years completed by that date. Replaces floor(days / 365.25), which came out a year low for a player born on
    September 15 itself (three drafted players 2007-2017; no entry-level length or arbitration need changed)."""
    b = pd.Timestamp(birth)
    return int(year) - b.year - int((9, 15) < (b.month, b.day))


def expiry_known(expiry, end, on):
    """v2.9: the expiry label as known on `on` for a contract whose last season starts in `end`. "UFA no QO" is the
    club's choice at the qualifying-offer deadline after that season; before free agency opens that summer
    (contract_source.free_agency_opens) it is not yet made, and he is an RFA the club may qualify."""
    from contract_source import free_agency_opens
    if expiry == "UFA no QO" and (on is None or pd.Timestamp(on) < free_agency_opens(int(end) + 1)):
        return "RFA"
    return expiry


def arb_eligible(season, t0, need, observed_gp):
    """CBA 12.1(a): his professional seasons before `season` reach `need`. A season before
    the valuation season t0 counts when he played 10+ NHL games in it (pro-rated); every
    season from t0 to season-1 counts as played. need None (age unknown): never eligible."""
    if need is None:
        return False
    pro = sum(1 for z, g in observed_gp.items() if z < t0 and g >= ARB_GP.get(z, 10))
    return pro + max(0, season - t0) >= need


_SIGNED = None


def signing_year(nhl_id):
    """v2.5: the calendar year he signed his entry-level contract (CBA 9.2, 12.1(c): age is read on
    September 15 of it), from OUTPUT_DIR/elc_signing_dates.csv (elc_signing_dates.py), or None."""
    global _SIGNED
    if _SIGNED is None:
        f = Path(os.environ["OUTPUT_DIR"]) / "elc_signing_dates.csv"
        e = pd.read_csv(f).dropna(subset=["nhl_id", "signing_year"])
        _SIGNED = dict(zip(e["nhl_id"].astype("int64"), e["signing_year"].astype(int)))
    if nhl_id is None or pd.isna(nhl_id):
        return None
    return _SIGNED.get(int(nhl_id))


def load_arbitration_flags():
    """v2.4: contract_id -> PuckPedia's `arbitration_eligible` (0/1): whether the player is
    eligible for salary arbitration when the contract expires. Same export the signing dates
    come from (skater_forward_projection.F_PP_CONTRACTS; confidential, read only)."""
    pp = pd.read_excel(_sfp.F_PP_CONTRACTS, usecols=["contract_id", "arbitration_eligible"])
    assert pp["contract_id"].is_unique, "PuckPedia export: duplicate contract_id"
    pp = pp.dropna(subset=["arbitration_eligible"])
    return dict(zip(pp["contract_id"].astype(int), pp["arbitration_eligible"].astype(int)))


def price_for(model, projected_war, posgrp, ceiling):
    """Kept for callers written when two models ran: refuses any model but
    xNPV 1, then prices exactly as price()."""
    assert model in (None, _sfp.MODEL_NAME), f"unknown skater model {model!r}"
    return price(projected_war, posgrp, ceiling)

from dotenv import load_dotenv

load_dotenv()

OUTPUT_DIR = Path(os.environ["OUTPUT_DIR"])   # generated logs land here
OUT_LOG = OUTPUT_DIR / "rfa_terminal_value_run_log.txt"

LOG = []
def log(msg=""):
    print(msg)
    LOG.append(str(msg))


log(f"[rate] control years priced on: {_RATE_MODE}  "
    f"alpha={ALPHA:.8f}  beta_F={BETA_F:.8f}  beta_D={BETA_D:.8f}")


# ---------------------------------------------------------------------------
# QUALIFYING-OFFER MECHANICS (era-aware)
# ---------------------------------------------------------------------------
def qualifying_offer(prior_salary, prior_cap_hit, offseason_year,
                     signed_2020_plus):
    """The CBA QO formula for a single offseason. `offseason_year` is the
    calendar summer (= season_start of the season the QO covers).
    Returns the QO salary (= its cap hit; QOs are one-year deals)."""
    if offseason_year >= 2026:                     # 2026 CBA bands
        if prior_salary <= 1_250_000:
            qo = prior_salary * 1.10
        elif prior_salary < 1_750_000:
            qo = min(prior_salary * 1.05, 1_750_000)
        else:
            qo = min(prior_salary, 1.20 * prior_cap_hit)
    else:                                          # 2013/2020 CBA bands
        if prior_salary <= 660_000:
            qo = prior_salary * 1.10
        elif prior_salary < 1_000_000:
            qo = min(prior_salary * 1.05, 1_000_000)
        else:
            qo = prior_salary
            if signed_2020_plus:                   # 120%-of-cap-hit rule
                qo = min(qo, 1.20 * prior_cap_hit)
    return max(qo, league_min_path(offseason_year))


def _qo_self_test():
    """Mechanics asserts -- run on import so a band typo can never ship."""
    # old bands
    assert abs(qualifying_offer(600_000, 600_000, 2022, False) - 750_000) < 1  # 110% -> 660K, floored to 2022 min 750K
    assert abs(qualifying_offer(900_000, 900_000, 2022, False) - 945_000) < 1  # 105%
    assert abs(qualifying_offer(980_000, 980_000, 2022, False) - 1_000_000) < 1  # 105% capped at 1M
    assert abs(qualifying_offer(4_000_000, 4_000_000, 2022, False) - 4_000_000) < 1  # 100%
    # 120% rule: front-loaded deal, final salary 6M on a 4M AAV, signed 2020+
    assert abs(qualifying_offer(6_000_000, 4_000_000, 2022, True) - 4_800_000) < 1
    # new bands
    assert abs(qualifying_offer(1_200_000, 1_200_000, 2027, True) - 1_320_000) < 1  # 110%
    assert abs(qualifying_offer(1_700_000, 1_700_000, 2027, True) - 1_750_000) < 1  # 105% capped
    assert abs(qualifying_offer(5_000_000, 5_000_000, 2027, True) - 5_000_000) < 1  # 100%
    # league-min floor
    assert qualifying_offer(500_000, 500_000, 2024, False) == 775_000
_qo_self_test()


# ---------------------------------------------------------------------------
# TERMINAL VALUE
# ---------------------------------------------------------------------------
def final_year_salary(crows, final):
    """Base salary used to start the qualifying-offer chain (item 1.10).

    THE PROBLEM, IN PLAIN ENGLISH. A qualifying offer is capped at 120% of
    the contract's cap hit, and that cap only bites when the final-year
    SALARY sits well above the cap hit. Average annual value is, by
    definition, the number that erases that gap. So substituting the average
    when a real salary is missing switches the cap off exactly where it was
    meant to apply.

    THE FIX (Stage 1 item 1.10, option 3). Prefer the real final-year
    salary. Failing that, use the highest real salary recorded anywhere on
    the same contract, which is strictly better than the average and costs
    nothing. Only if the contract carries no real salary at all do we fall
    back to the average, and that case is now TAGGED rather than silent.

    Why it is a limitation and not a repair: of the contracts with no
    final-year salary, only 11 have a salary on any season. The feed covers
    a whole contract or none of it, so there is nothing else to recover.
    """
    if pd.notna(final["cs_nhl_salary"]):
        return float(final["cs_nhl_salary"]), "cs_nhl_salary"
    real = crows["cs_nhl_salary"].dropna()
    if len(real):
        return float(real.max()), "max_contract_salary"
    return float(final["pp_aav"]), "pp_aav_fallback"


def _anchor_bucket(w):
    """Talent buckets used for the D14(c) qualify-rate calibration."""
    if w < 0:   return "negative"
    if w < 1:   return "fringe"
    if w < 3:   return "regular"
    return "star"


class TerminalValuer:
    def __init__(self, projector=None):
        self.sp = projector or SkaterProjector()
        self._calibrate_qualify_rates()
        self.arb_flag = load_arbitration_flags()     # v2.4: contract_id -> 0/1

    def _calibrate_qualify_rates(self):
        """D14(c), locked 2026-07-05. The intercept convention makes nearly
        every control year look worth qualifying (predicts only 18% of real
        walk-aways), while a net-of-replacement frame over-corrects (wrongly
        zeroes 44% of players teams kept). Resolution: neither theoretical
        extreme -- use REALITY. From every observable qualify-or-walk
        decision in the spine (contracts ending 2018-2024 with pp_expiry of
        RFA = qualified or 'UFA no QO' = walked), estimate P(qualified) by
        talent bucket, and weight each projected control year by the
        compounded survival of those gates. Fully data-driven: the table is
        re-estimated from the spine on every run, no hardcoded rates."""
        sp = self.sp
        last = (sp.spine.sort_values("season_start")
                .groupby("contract_id").tail(1))
        elig = last[last["season_start"].between(2018, 2024)
                    & last["pp_expiry"].isin(["RFA", "UFA no QO"])]
        # ---- STAGE 4 FIX (2026-07-28) -----------------------------------
        # THE BUG, IN PLAIN ENGLISH. Sorting a player into a talent bucket
        # needs a production figure. A player with no recent NHL games has
        # none, so the original code SKIPPED him. But a player who could not
        # hold an NHL job is exactly the player a club walks away from, so
        # the sample was fitted with the departures removed. That made the
        # reasoning circular: exit risk was switched off because these
        # retention rates were supposed to cover departure, and the rates
        # were then fitted without the departures in them.
        #
        # THE FIX. A missing production figure is INFORMATIVE, not missing.
        # It means below replacement. Those players now enter the negative
        # bucket rather than vanishing.
        #
        # Expected effect, from the review: overall walk-away rate moves
        # from 21.3% (n=1,231) to 27.0% (n=2,270), and the star, regular and
        # fringe rates DO NOT MOVE. That last part is the check that the fix
        # landed where it was supposed to. Both tables are computed below so
        # the comparison is visible in the run log instead of asserted.
        tab, tab_old = {}, {}
        # OPEN DECISION 1 (Thomas, 2026-10-05): the July method. Among QUALIFIED
        # decisions, the share who played the next season (one NHL game or more,
        # forecast_config.PARTICIPATION_GP), by the same bucket. A control year's
        # weight is P(qualified) x P(plays | qualified): a qualified player who
        # leaves the league anyway is no longer counted as delivering, and each
        # departure is counted once (a walked player is already zeroed by the gate).
        # PLAYERS WHO WERE THERE AT THE DECISION (the July method's condition, as
        # Thomas set it 2026-10-05: one NHL game or more in the contract's FINAL
        # season). It is the same event the chain starts from (his chance of
        # playing the final season), so an absence is charged once: by the chain
        # start, not again here. History: the first build had no condition (an AHL
        # player on an NHL contract counted as a departure; negative bucket 43%);
        # the second used 10+ games in one of the three seasons before, which
        # still charged a final-season absence twice (25_TESTS/control_weight_check.py:
        # July's own figures come back with 20+ games in the final season). The
        # qualify rate itself is unchanged (D14(c), Stage 4).
        import forecast_config as _FC
        _tbl = sp.forecaster.table
        _played = set(map(tuple, _tbl.loc[_tbl["GP"] >= _FC.PARTICIPATION_GP, ["career_key", "syr"]]
                          .to_numpy()))
        tab_r = {}
        # v1.5: the bucket is read off the same quantity the gate is later
        # applied to: xNPV 1's forecast of WAR if he plays in the first season
        # after the contract (page = that season, h = 0). It runs about
        # two-thirds as wide as the trailing total, so a trailing-total table
        # would put forecast-3-WAR players among trailing-3-WAR ones. None (no
        # forecast) is treated as missing, and so enters the negative bucket.
        self.qualify_basis = "xNPV 1 forecast, WAR if he plays"
        for _, r in elig.iterrows():
            t_dec = int(r["season_start"]) + 1      # the summer the decision is made
            f = sp.forecaster.forecast(r["nk"], t_dec, 0)
            a = np.nan if f is None else float(f.iloc[0]["war_if_plays"])
            q = 1 if r["pp_expiry"] == "RFA" else 0
            if pd.isna(a):
                b = "negative"                     # no NHL games -> below replacement
            else:
                b = _anchor_bucket(a)
                tab_old.setdefault(b, []).append(q)   # the pre-fix sample
            tab.setdefault(b, []).append(q)
            ck = sp.forecaster.career_of.get(r["nk"])
            if q == 1 and (ck, t_dec - 1) in _played:   # he played the final season (see above)
                tab_r.setdefault(b, []).append(1 if (ck, t_dec) in _played else 0)
        self.qualify_p = {b: float(np.mean(v)) for b, v in tab.items()}
        self.plays_given_q = {b: float(np.mean(v)) for b, v in tab_r.items()}
        self.plays_given_q_n = {b: len(v) for b, v in tab_r.items()}
        self.qualify_n = {b: len(v) for b, v in tab.items()}
        self.qualify_p_prefix = {b: float(np.mean(v)) for b, v in tab_old.items()}
        self.qualify_n_prefix = {b: len(v) for b, v in tab_old.items()}
        # structural guards: the fix must ADD decisions and must not disturb
        # the three buckets that were already being measured correctly.
        assert sum(self.qualify_n.values()) >= sum(self.qualify_n_prefix.values()), \
            "Stage 4 fix removed decisions; it should only add them"
        for b in ("star", "regular", "fringe"):
            if b in self.qualify_p and b in self.qualify_p_prefix:
                assert abs(self.qualify_p[b] - self.qualify_p_prefix[b]) < 1e-9, \
                    f"Stage 4 fix moved the {b} bucket, which it must not"

    def _arb_history(self, pkey, t0, nhl_id=None, bd=None):
        """(observed {season: (games, WAR)} before t0, the CBA 12.1(a) need) for one skater,
        from the season table the forecast reads (WAR is the D20 season total). Signing age
        (v2.5): his age on September 15 of the year he signed his entry-level contract
        (signing_year), from his birthdate `bd` when given; without a signing date, of his first
        NHL season (t0 if none before it). None if no age is known."""
        fc = self.sp.forecaster
        if not hasattr(self, "_arb_groups"):
            t = fc.table
            self._arb_groups = {k: g.groupby("syr").agg(GP=("GP", "sum"), WAR=("WAR", "sum"),
                                                         age_exact=("age_exact", "first"))
                                for k, g in t.groupby("career_key")}
        g = self._arb_groups.get(fc.career_of.get(pkey))
        if g is None:
            return {}, None
        obs = g[g.index < t0]
        observed = {int(z): (float(r.GP), float(r.WAR)) for z, r in obs.iterrows()}
        played = obs[obs["GP"] > 0]
        first = int(played.index.min()) if len(played) else int(t0)
        sy = signing_year(nhl_id)
        year = sy if sy is not None else first
        if bd is not None and pd.notna(bd):
            age = cba_age(bd, year)                                      # v2.7: on the calendar
        else:
            aged = g["age_exact"].dropna()
            if aged.empty:
                return observed, None
            age = float(aged.iloc[0]) - (int(aged.index[0]) - year) - SEP15_BEFORE_FEB1
        return observed, ARB_NEED(int(np.floor(age)))

    def control_weight(self, projected_war):
        """One control year's weight (open decision 1, the July method):
        P(qualified) x P(plays | qualified) for his projected quality bucket;
        a bucket with no qualified decisions keeps P(plays | qualified) = 1."""
        b = _anchor_bucket(projected_war)
        return self.qualify_p.get(b, 1.0) * self.plays_given_q.get(b, 1.0)

    def terminal_value(self, player_id, valuation_season, as_of=None, expired_contract_id=None, label_as_of=None):
        """RFA terminal value at the end of the contracts held for this
        player on `as_of` (v1.3; default July 1 of `valuation_season`), from
        that season's standpoint (same information set as Layer 2). With no
        signed extension this is the contract active at t0, as before.
        Returns (per-control-year DataFrame, summary dict).

        v2.6 (2026-10-14, Thomas: "Value restricted free agents' rights as their control years from the next
        page"): `expired_contract_id` values the RIGHTS to a player whose contract ended before t0 (a trade after
        the regular season, valued on the next page, of a player with no contract for it): the control seasons
        run from that contract's end + 1 (= t0) to his UFA year - 1, on page t0's forecast, the first at k = 0;
        the chain starts at 1.0 (he is the acquiring club's to qualify), not at his chance of playing the
        contract's final season, which is already played. Left out (None), nothing changes.

        v2.9: the expiry label is read as known on `label_as_of` (default as_of): expiry_known. rights_values passes
        the trade date, which can come before the qualifying-offer deadline although the page is July 1."""
        sp = self.sp
        as_of = check_as_of(valuation_season, as_of)
        if expired_contract_id is not None:
            chain = [int(expired_contract_id)]
        else:
            chain = contract_chain(sp.spine, player_id, valuation_season,
                                   sp.signed, as_of)
        empty = pd.DataFrame()
        if not chain:
            return empty, {"status": "no_contract"}
        # v1.3: expiry status, UFA year, final salary and the 2020+ proxy
        # all come from the LAST contract in the chain -- the one whose
        # expiry the team actually faces.
        cid = chain[-1]
        crows = (sp.spine[sp.spine["contract_id"] == cid]
                 .sort_values("season_start"))
        if expired_contract_id is None:
            # v2.8 (2026-10-19): the last contract's seasons as known on as_of (chain_rows): a deal valued before its
            # buyout runs to its signed end, its final season a copy of its last played one at PuckPedia's cap hit
            from skater_forward_projection import chain_rows
            crows = chain_rows(sp.spine, player_id, [cid], 0, sp.signed, as_of)
        end = int(crows["season_start"].max())
        # v2.9: "UFA no QO" only once the club's decision is known (expiry_known)
        expiry = expiry_known(crows.iloc[0]["pp_expiry"], end, label_as_of if label_as_of is not None else as_of)
        ufa_year = crows.iloc[0]["ufa_year"]

        # --- locked rule: UFA expiry (incl. team-declined "no QO", once known: v2.9) -> zero --
        if expiry != "RFA":
            return empty, {"status": "ufa_expiry", "tv_raw": 0.0,
                           "tv_truncated": 0.0, "n_control": 0}

        ctrl_seasons = [s for s in range(end + 1, int(ufa_year))]
        if not ctrl_seasons:
            return empty, {"status": "rfa_no_control_years_DATA_FLAG",
                           "tv_raw": 0.0, "tv_truncated": 0.0, "n_control": 0}

        # --- VALUE side: extend the Layer 2 walk through the control years -
        nk = crows.iloc[0]["nk"]
        horizon = (end - valuation_season) + len(ctrl_seasons)
        # The control years' WAR is xNPV 1's WAR IF HE PLAYS (rate x games
        # share) for those seasons, from the same page fit as the contract
        # seasons. The qualify-rate chain below (D14(c)) is the only survival
        # term here: it is fitted on observed qualify-or-walk decisions, which
        # already carry the players who left (bucketed on this same forecast).
        # `anchor` in the summary is xNPV 1's trailing total, for reporting.
        fc = sp.forecaster.forecast(nk, valuation_season, horizon, as_of)
        if fc is None:
            return empty, {"status": "no_anchor"}
        a, path = float(fc.iloc[0]["tw_WAR"]), sp.model
        war_k = fc.set_index("h")["war_if_plays"].to_dict()

        # --- COST side: final contract-year base salary -> iterated QOs ----
        final = crows[crows["season_start"] == end].iloc[0]
        sal, sal_src = final_year_salary(crows, final)
        # guard: never take the average-annual-value substitute while a real
        # salary sits on the contract. If this fires, the helper regressed.
        assert not (sal_src == "pp_aav_fallback"
                    and crows["cs_nhl_salary"].notna().any()), (
            f"contract {cid}: fell back to AAV while a real salary exists")
        cap_hit = float(final["cost"])
        signed_2020_plus = int(crows["season_start"].min()) >= 2020  # proxy
        posgrp = crows.iloc[0]["posgrp"]           # 'F' or 'D', for the rate

        # OPEN DECISION 1: the chain starts from his chance of playing the
        # contract's FINAL season (xNPV 1, dated as the valuation is), not 1.0:
        # no control years for a player who is not there to be qualified.
        p_final = (1.0 if expired_contract_id is not None          # v2.6: rights, his final season played
                   else float(fc.set_index("h").loc[end - valuation_season, "p_play"]))
        out, tv_raw, tv_trunc, tv_adj = [], 0.0, 0.0, 0.0
        truncated, survival = False, p_final
        tv_adj_f, truncated_f, survival_f = 0.0, False, p_final  # term-free sensitivity
        tv_adj_q, truncated_q, survival_q = 0.0, False, p_final  # v2.4: the QO chain, the alternative
        # v2.4 (Thomas, 2026-10-13: "I say adopt. I say use PuckPedia's flag"): the arbitration
        # rule is the headline. Eligibility from PuckPedia's flag on the contract whose expiry he
        # faces (chain end); the CBA 12.1(a) count where the contract has no flag.
        observed, need = self._arb_history(nk, valuation_season, crows.iloc[0].get("nhl_id"),
                                           crows.iloc[0].get("bd"))
        ck = sp.forecaster.career_of.get(nk)
        obs_gp = {z: v[0] for z, v in observed.items()}
        flag = self.arb_flag.get(int(cid))
        sal_f, cap_f = sal, cap_hit                # the term-free arm's own chain
        sal_q, cap_q = sal, cap_hit                # the QO-chain alternative's own chain
        for j, season in enumerate(ctrl_seasons, start=1):
            k = (end - valuation_season) + j
            pw = float(war_k[k])
            ceil = cap_path(valuation_season, k)
            lm = league_min_path(season)
            val = max(price(pw, posgrp, ceil), lm)             # D10 floor
            w_year = self.control_weight(pw)
            # ELIGIBILITY, v2.10: his professional seasons counted from games (arb_count). What follows is the fallback
            # for a player who cannot be counted. Flag 1: from the first control season. Flag 0: from the second
            # (PuckPedia: of 225 flag-0 expiries followed by a one-year RFA deal, 92.4% were
            # eligible at its end; once eligible, 99.5% stay so). No flag: the CBA count, with
            # seasons from the valuation season on counted as played.
            if flag is None:
                elig = arb_eligible(season, valuation_season, need, obs_gp)
            else:
                elig = flag == 1 or j >= 2
            elig = arb_count.eligible(crows.iloc[0].get("nhl_id"), season, valuation_season, elig)    # v2.10: the count decides
            # v2.5: the arbitration price's WAR is the forecast's own start rebuilt at this season
            # (reading (a)); None when the page has no anchor for him
            r_arb = (sp.forecaster.arbitration_war(ck, valuation_season, season)
                     if elig and ck is not None else None)
            tw = None if r_arb is None else r_arb[0]
            # HEADLINE COST: the qualifying offer (computed on what he was paid the season
            # before), or once eligible the higher of it and the line's price (one year of term)
            # of that WAR, floored at the league minimum
            qo = qualifying_offer(sal, cap_hit, season, signed_2020_plus)
            cost = max(qo, max(price(tw, posgrp, ceil), lm)) if tw is not None else qo
            surplus = val - cost
            tv_raw += surplus
            if not truncated and surplus < 0:
                truncated = True                    # D13: walk away, rights end
            if not truncated:
                tv_trunc += surplus
            # D14(c): each control year passes a qualify-or-walk gate; the
            # chance of passing is the OBSERVED qualify rate for players of
            # this year's projected quality, and gates compound (a player
            # let go in year 2 cannot be re-qualified in year 3). Open decision
            # 1: times the observed chance he then plays, given qualified.
            survival *= w_year
            if truncated:
                survival = 0.0                     # hard walk dominates
            tv_adj += survival * surplus
            # the term-free sensitivity: the term-free line on both the value and the
            # arbitration price, its own chain, same gates, its own D13 truncation
            val_f = max(price(pw, posgrp, ceil, term_free=True), lm)
            qo_f = qualifying_offer(sal_f, cap_f, season, signed_2020_plus)
            cost_f = (max(qo_f, max(price(tw, posgrp, ceil, term_free=True), lm))
                      if tw is not None else qo_f)
            surplus_f = val_f - cost_f
            if not truncated_f and surplus_f < 0:
                truncated_f = True
            survival_f *= w_year
            if truncated_f:
                survival_f = 0.0
            tv_adj_f += survival_f * surplus_f
            # the QO chain without arbitration (the headline until 2026-10-13), reported beside
            qo_q = qualifying_offer(sal_q, cap_q, season, signed_2020_plus)
            surplus_q = val - qo_q
            if not truncated_q and surplus_q < 0:
                truncated_q = True
            survival_q *= w_year
            if truncated_q:
                survival_q = 0.0
            tv_adj_q += survival_q * surplus_q
            out.append({
                "player_id": player_id, "full_name": final["full_name"],
                "contract_id": cid, "control_season": season, "j": j,
                "valuation_season": valuation_season, "path": path,
                "projected_war": pw, "value_dollars": val,
                "qo_cost": qo, "cost": cost, "qo_salary_source": sal_src,
                "arb_flag": flag, "arb_eligible": tw is not None, "arb_market_war": tw,
                "surplus_dollars": surplus, "qualify_survival": survival,
                "control_weight_year": w_year, "chain_start_p_play": p_final,
                "surplus_adjusted": survival * surplus,
                "value_dollars_term_free": val_f,
                "surplus_adjusted_term_free": survival_f * surplus_f,
                "counted_after_truncation": not truncated,
                "qo_chain_cost": qo_q, "surplus_adjusted_qo": survival_q * surplus_q,
            })
            # next year's QO is computed on what he was paid this year (CBA: prior salary)
            sal, cap_hit = cost, cost
            sal_f, cap_f = cost_f, cost_f
            sal_q, cap_q = qo_q, qo_q
        return pd.DataFrame(out), {
            "status": "ok", "n_control": len(ctrl_seasons),
            "tv_raw": tv_raw, "tv_truncated": tv_trunc,
            "tv_adjusted": tv_adj,                 # D14(c), arbitration cost -- the headline TV
            "tv_adjusted_term_free": tv_adj_f,
            "tv_adjusted_qo": tv_adj_q,            # v2.4: the QO chain, the alternative
            "arb_need": need, "arb_flag": flag,
            "anchor": a, "path": path, "qo_salary_source": sal_src}


# ---------------------------------------------------------------------------
# VALIDATION BATTERY
# ---------------------------------------------------------------------------
def validate():
    # v2.0: runs on xNPV 1. "anchor" below is xNPV 1's trailing total (the
    # summary's reporting field), used only to group the table.
    tv = TerminalValuer(SkaterProjector())
    sp = tv.sp
    log("=" * 74)
    log("PHASE 1c VALIDATION BATTERY  (QO mechanics self-test passed on import)")
    log("=" * 74)

    # ---- 1. expiry accounting: every contract ending 2018-2025 -------------
    last = (sp.spine.sort_values("season_start")
            .groupby("contract_id").tail(1))
    ending = last[last["season_start"].between(2018, 2025)]
    log(f"\n[1] skater contracts ending 2018-2025: {len(ending):,}")
    for st, n in ending["pp_expiry"].value_counts().items():
        rule = "TV = 0 (locked)" if st != "RFA" else "TV computed"
        log(f"    {st:10s} {n:5,d}   -> {rule}")

    # ---- 2. realized comparison: projected QO vs what players ACTUALLY ----
    # signed next. QO is the team's option cost; real re-signings should sit
    # at or above it. The gap quantifies how conservative pricing control at
    # QO is -- a paper-ready limitation statistic.
    log("\n[2] projected first-control-year QO vs the player's ACTUAL next contract:")
    n, gaps, salary_sources = 0, [], []
    rfa_end = ending[ending["pp_expiry"] == "RFA"]
    for _, r in rfa_end.iterrows():
        end = int(r["season_start"])
        if end >= 2025:
            continue                                   # no next season observed
        # actual next contract = the spine row for this player in end+1
        nxt = sp.spine[(sp.spine["player_id"] == r["player_id"])
                       & (sp.spine["season_start"] == end + 1)
                       & (sp.spine["contract_id"] != r["contract_id"])]
        if nxt.empty or pd.isna(nxt.iloc[0]["cost"]):
            continue
        crows_v = sp.spine[sp.spine["contract_id"] == r["contract_id"]]
        sal, sal_src_v = final_year_salary(crows_v, r)
        salary_sources.append(sal_src_v)
        qo = qualifying_offer(sal, float(r["cost"]), end + 1,
                              int(end) >= 2020)
        gaps.append(float(nxt.iloc[0]["cost"]) - qo)
        n += 1
    gaps = np.array(gaps)
    log(f"    n = {n:,} RFA-expiring contracts with an observed next deal")
    log(f"    actual cap hit >= projected QO: {(gaps >= -1).mean()*100:.1f}% of cases")
    log(f"    median (actual - QO) = ${np.median(gaps)/1e6:+.2f}M   "
        f"mean = ${gaps.mean()/1e6:+.2f}M")
    log("    Reading: at the MEDIAN, real re-signings land almost exactly at the")
    log("    QO -- so QO-cost pricing is approximately right for the typical")
    log("    (fringe) RFA. The positive MEAN gap is concentrated in good players,")
    log("    who really do cost more than their QO to retain -- for them, QO")
    log("    pricing is the team-favourable upper bound on surplus. [paper note]")
    # item 1.10 exposure: how often is the substitute actually in use?
    _sub = sum(1 for x in salary_sources if x == "pp_aav_fallback")
    _real = len(salary_sources) - _sub
    if salary_sources:
        log(f"    [1.10] qualifying-offer salary source: {_real:,} real vs "
            f"{_sub:,} substitutes ({100*_sub/len(salary_sources):.0f}% "
            f"substituted) -- documented limitation, not a repair")

    # ---- 3. terminal-value distribution over RFA-expiring contracts --------
    log("\n[3] terminal values, valued from each contract's FINAL season:")
    res = []
    for _, r in rfa_end.iterrows():
        _, s = tv.terminal_value(int(r["player_id"]), int(r["season_start"]))
        if s.get("status") == "ok":
            s["anchor_bucket"] = ("negative" if s["anchor"] < 0 else
                                  "fringe 0-1" if s["anchor"] < 1 else
                                  "regular 1-3" if s["anchor"] < 3 else "star 3+")
            res.append(s)
    df = pd.DataFrame(res)
    log(f"    D14(c) calibration table (estimated from the spine this run; bucketed on {tv.qualify_basis}):")
    log(f"      {'bucket':9s} {'P(qual) FIXED':>14s} {'n':>7s}   "
        f"{'P(qual) PRE-FIX':>16s} {'n':>7s}")
    for b in ["star", "regular", "fringe", "negative"]:
        if b in tv.qualify_p:
            po = tv.qualify_p_prefix.get(b)
            no = tv.qualify_n_prefix.get(b)
            old = f"{po*100:15.1f}% {no:7,d}" if po is not None else f"{'--':>16s} {'--':>7s}"
            log(f"      {b:9s} {tv.qualify_p[b]*100:13.1f}% {tv.qualify_n[b]:7,d}   {old}")
    log("    open decision 1: P(plays next season | qualified), one-game bar, players who played the"
        " contract's final season, and the yearly weight:")
    for b in ["star", "regular", "fringe", "negative"]:
        if b in tv.qualify_p:
            r_ = tv.plays_given_q.get(b)
            log(f"      {b:9s} P(plays | qualified) "
                + (f"{r_ * 100:5.1f}% (n {tv.plays_given_q_n[b]:,})" if r_ is not None else "   --  (no qualified decisions)")
                + f"   weight a year {tv.qualify_p[b] * (1.0 if r_ is None else r_):.3f}")
    _nn = sum(tv.qualify_n.values())
    _no = sum(tv.qualify_n_prefix.values())
    _wn = sum(tv.qualify_n[b]*(1-tv.qualify_p[b]) for b in tv.qualify_p)
    _wo = sum(tv.qualify_n_prefix[b]*(1-tv.qualify_p_prefix[b])
              for b in tv.qualify_p_prefix)
    log(f"    [Stage 4] overall walk-away rate: {100*_wo/max(_no,1):.1f}% "
        f"(n={_no:,}, pre-fix) -> {100*_wn/max(_nn,1):.1f}% (n={_nn:,}, fixed)")
    log("    [Stage 4] review expected 21.3% (n=1,231) -> 27.0% (n=2,270), "
        "with star/regular/fringe unchanged. Compare the table above.")
    log(f"    computed for {len(df):,} contracts "
        f"(status ok; others: no anchor / data flags)")
    log(f"    truncation (D13) binds on {(df['tv_truncated'] < df['tv_raw']).mean()*100:.1f}% "
        f"of contracts (raw sum > truncated)")
    log(f"    {'bucket':14s} {'n':>5s}  {'median TV':>10s}  {'mean TV':>10s}  (truncated)")
    for b in ["star 3+", "regular 1-3", "fringe 0-1", "negative"]:
        d = df[df["anchor_bucket"] == b]
        if d.empty:
            continue
        log(f"    {b:14s} {len(d):5,d}  ${d['tv_truncated'].median()/1e6:8.2f}M  "
            f"${d['tv_truncated'].mean()/1e6:8.2f}M   -> adjusted: "
            f"${d['tv_adjusted'].median()/1e6:6.2f}M med, "
            f"${d['tv_adjusted'].mean()/1e6:6.2f}M mean")
    log("    NOTE (D14c, resolved): under the intercept convention alone, fringe")
    log("    and negative players carried inflated TVs (the model predicted only")
    log("    18% of real walk-aways). The adjusted column applies the empirical")
    log("    qualify-rate survival chain above, calibrated from 1,200+ observed")
    log("    team decisions -- reality-weighted, not theory-picked.")

    # ---- 4. spot demos ------------------------------------------------------
    log("\n[4] spot demos (valued from the contract's final season):")
    for name in ["Matvei Michkov", "Lane Hutson", "Wyatt Johnston"]:
        prow = sp.spine[sp.spine["full_name"] == name]
        if prow.empty:
            continue
        pid = int(prow.iloc[0]["player_id"])
        # find his current/latest contract's final season
        cid = prow.sort_values("season_start").iloc[-1]["contract_id"]
        end = int(sp.spine[sp.spine["contract_id"] == cid]["season_start"].max())
        t0 = min(end, 2025)                       # anchor needs observed WAR
        det, s = tv.terminal_value(pid, t0)
        if s.get("status") != "ok":
            log(f"    {name}: {s.get('status')}")
            continue
        log(f"    {name} (valued from {t0}, anchor {s['anchor']:+.2f} WAR, "
            f"{s['n_control']} control years, path={s['path']}):")
        for _, r in det.iterrows():
            log(f"      {r['control_season']}-{str(r['control_season']+1)[2:]}  "
                f"WAR {r['projected_war']:+.2f}  value ${r['value_dollars']/1e6:5.2f}M  "
                f"QO ${r['qo_cost']/1e6:4.2f}M  surplus ${r['surplus_dollars']/1e6:+6.2f}M"
                + ("" if r["counted_after_truncation"] else "  [past truncation]"))
        log(f"      TERMINAL VALUE: ${s['tv_adjusted']/1e6:.2f}M adjusted (D14c) "
            f"| ${s['tv_truncated']/1e6:.2f}M unadjusted | ${s['tv_raw']/1e6:.2f}M raw")

    Path(OUT_LOG).write_text("\n".join(LOG), encoding="utf-8")
    log(f"\nrun log written: {OUT_LOG}")


if __name__ == "__main__":
    validate()
