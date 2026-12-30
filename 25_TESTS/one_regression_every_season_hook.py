"""one_regression_every_season_hook.py v1.0 (2026-12-29) -- TEST ONLY: one games-share and one chance-of-playing regression for every
valuation season, in place of a separate one estimated on the seasons before each valuation.

WHY (Thomas, 2026-12-29: "it's totally possible that this is a regression that's estimating something innate. I want to know if anything
throughout the project changes, if this is just a simple regression without separating by year").
WHAT IT DOES. Copied as `sitecustomize.py` into a folder on PYTHONPATH, with ONE_REG_TEST=1, it replaces both regressions of every valuation
season with the 2025-26 ones while keeping that season's own aging. It refuses any OUTPUT_DIR without "_trial_one_reg". Run:
  python 25_TESTS/lockout_sensitivity_run.py corrected --folder _trial_one_reg --restore-clauses
  (prospect_values.py's comparison with the current model's defence_terms_coefficients.csv must be set aside in that folder, and
  findings_numbers.py's check of the chapter's three slopes; both pin the current model, which this test moves.)
RESULT, against _model_2026-12-29b. Contracts: 2,460 of 3,196 change, +$0.14M on average, correlation 0.990; +$0.57M for 2018-19 valuations
and under $0.03M from 2023-24. The cause is the chance of playing: contract records begin in 2018-19, so an early valuation's own regression
has no contract status. Star value 19.12 -> 18.98% of the salary cap. Trades: slope 0.751 -> 0.751, favoured club 58.8 -> 57.9%, R-squared
0.309 -> 0.305. The three findings stay (clause -1.74 -> -1.64 on trade day,
aged 28 to 31 -1.16 -> -1.12, top-10 pick -1.99 -> -2.01), and TWO MORE characteristics narrowly pass the finding rule: receiving a defenceman
(trade day p = 0.0525 -> 0.049) and receiving any player (0.0501 -> 0.038). The defenceman loss does not recur after March 2022 (trade day
+0.38 $M, p = 0.20), where age 28 to 31 is still the only one of the three holding in both measures. NOT ADOPTED: Thomas's decision.
"""
import sys, os
if os.environ.get("ONE_REG_TEST") == "1":
    import importlib.util, importlib.abc
    class _L(importlib.abc.Loader):
        def __init__(s, l): s.l = l
        def create_module(s, spec): return s.l.create_module(spec)
        def exec_module(s, m):
            s.l.exec_module(m); patch(m)
        def __getattr__(s, k): return getattr(s.l, k)
    class _F(importlib.abc.MetaPathFinder):
        def find_spec(s, name, path, target=None):
            if name != "skater_forecast": return None
            sys.meta_path.remove(s)
            try: spec = importlib.util.find_spec(name)
            finally: sys.meta_path.insert(0, s)
            if spec is not None: spec.loader = _L(spec.loader)
            return spec
    def patch(SF):
        assert "_trial_one_reg" in os.environ.get("OUTPUT_DIR", ""), "the test may only write its own folder"
        orig = SF.XNPV1.fit; cache = {}
        def full():
            if not cache:
                import player_season_table as P, information_set as I
                bd, _ = P.birthdate_source(); T = P.build(birthdate_csv=bd, verbose=False)
                v = I.build(T, I.decision_date_for_page(2025), t0=2025)
                m = SF.XNPV1(); orig(m, v.seasons, before=2025); cache["m"] = m
                print("[ONE_REG_TEST] games share and chance of playing from the 2025-26 page", flush=True)
            return cache["m"]
        def fit(self, table, before):
            orig(self, table, before)
            if before != 2025 and type(self) is SF.XNPV1 or before != 2025:
                m = full(); own = self.gp_coef_
                self.gp_coef_ = {h: (m.gp_coef_.get(h) if own[h] is not None and m.gp_coef_.get(h) is not None else own[h]) for h in own}
                self.part_ = m.part_
            return self
        SF.XNPV1.fit = fit
    sys.meta_path.insert(0, _F())
