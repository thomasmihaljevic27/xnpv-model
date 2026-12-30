# The Findings chapter in Stata

Two files go together, both in the `stata` folder of the model's output: `findings_data.csv` (the data) and
`findings_walkthrough.do` (the commands below, each with the figure it should print).

Every value is a share of the 2025-26 salary cap, in percent, so the commands print the chapter's figures. Stata's p-values use
the t distribution and the chapter's use the normal distribution, so a third decimal can differ.

The files do not cover Table 2, which has one row for each traded asset, or the confidence intervals in Table 1, which come from
resampling trades.

| In the command | What it means |
|---|---|
| `if ...` | Use only the rows where the condition holds |
| `noconstant` | No intercept |
| `vce(robust)` | Robust standard errors |
| `over(gap_third)` | A separate mean for each third |

## Load

Change the folder to the one that holds the CSV.

```stata
cd "C:\Users\thoma\Desktop\xNPV\30_OUTPUT\stata"
import delimited using "findings_data.csv", clear
```

## The variables

One row for each club in each trade, July 2017 to March 2026.

| Variable | What it is |
|---|---|
| `trade_id`, `club`, `trade_date`, `season` | The trade, the club, the date, and the season (2017 is 2017-18) |
| `tradeday_xnpv` | The club's trade-day xNPV: what it received less what it gave up |
| `realized_npv` | The club's realized NPV |
| `realized_npv_played_only` | Realized NPV on the seasons played through 2025-26 alone |
| `favoured_club` | 1 for the club with the higher trade-day xNPV in its trade |
| `had_net_gain` | 1 when the club's realized NPV is above zero |
| `gap_third` | Table 1's thirds, by the size of the predicted gap: 1 smallest, 2 middle, 3 largest |
| `gap_tradeday`, `gap_realized` | The size of the gap between the clubs in the trade, in trade-day xNPV and in realized NPV |

These columns pick the rows for each test:

| Variable | 1 for |
|---|---|
| `in_table1` | The 517 trades in Table 1 |
| `in_main_regression` | The 560 two-club trades in Tables 4 and A1 |
| `in_regression_after_2022` | The 357 two-club trades in Table 5 |
| `one_row_per_trade` | The first club alphabetically in a two-club trade, the row the regressions read |
| `in_trend_test` | One row for each of the 567 trades from July 2017 to March 2022 |

The 22 difference variables, in Table 3's order. Each is the club's value less the other club's: 1, 0, or -1 for a dummy variable, and
the difference for a continuous variable.

| Variable | In Table 3 |
|---|---|
| `main_age_28_31` | Aged 28 to 31 |
| `main_age_32_plus` | Aged 32 or over |
| `main_defenceman` | Defenceman |
| `main_goalie` | Goaltender |
| `main_clause` | A contract clause (no-trade or no-move) |
| `main_signed_as_ufa` | Signed as an unrestricted free agent |
| `main_two_seasons_left` | Two seasons left on his contract |
| `main_three_plus_seasons_left` | Three or more seasons left on his contract |
| `main_former_top10_pick` | Former top-10 draft pick |
| `main_war_most_recent_season` | WAR in his most recent season |
| `main_games_played_share` | Games share |
| `main_got_final_year_rfa` | A restricted free agent in his final contract season |
| `main_sold_for_just_picks` | Sold a player for just draft picks and prospects |
| `main_higher_at_deadline` | Higher in the standings than the other club, in the 14 days before the deadline |
| `main_higher_earlier_in_season` | Higher in the standings than the other club, earlier in the season |
| `main_got_rental` | Received a rental |
| `main_retained_salary` | Retained salary |
| `main_got_one_for_two_or_more` | Received one asset for two or more |
| `main_took_cap_dump` | Was paid to take on a contract to clear cap |
| `main_new_gm_sold_old_contract` | A new general manager sold a player signed by his predecessor |
| `main_got_only_late_picks` | Received only draft picks in rounds 6 and 7 |
| `main_got_a_player` | Received any player |

## 1. Trade-day xNPV compared with realized NPV (Table 1)

The first two commands give the share of trades in which the favoured club had a net gain, for all trades and by third. The four
regressions give the slope and R-squared, for all trades and then for each third.

Equation: `realized_npv = b*tradeday_xnpv + e`

```stata
mean had_net_gain if in_table1 == 1 & favoured_club == 1
mean had_net_gain if in_table1 == 1 & favoured_club == 1, over(gap_third)
regress realized_npv tradeday_xnpv if in_table1 == 1, noconstant
regress realized_npv tradeday_xnpv if in_table1 == 1 & gap_third == 1, noconstant
regress realized_npv tradeday_xnpv if in_table1 == 1 & gap_third == 2, noconstant
regress realized_npv tradeday_xnpv if in_table1 == 1 & gap_third == 3, noconstant
```

## 2. The main regression (Tables 4 and A1)

Each trade once, with each value regressed on the 22 difference variables. A characteristic is a finding when it is statistically
significant at the 5% level, with the same sign, in the first two regressions. The third is the check on the seasons played.

Equation: `tradeday_xnpv = sum over k of b_k*main_k + e` (the same for each value)

```stata
regress tradeday_xnpv main_sold_for_just_picks main_higher_at_deadline main_higher_earlier_in_season main_got_rental main_retained_salary main_got_one_for_two_or_more main_took_cap_dump main_new_gm_sold_old_contract main_got_final_year_rfa main_got_only_late_picks main_age_28_31 main_age_32_plus main_defenceman main_clause main_signed_as_ufa main_two_seasons_left main_three_plus_seasons_left main_former_top10_pick main_war_most_recent_season main_games_played_share main_goalie main_got_a_player if in_main_regression == 1 & one_row_per_trade == 1, noconstant vce(robust)
regress realized_npv main_sold_for_just_picks main_higher_at_deadline main_higher_earlier_in_season main_got_rental main_retained_salary main_got_one_for_two_or_more main_took_cap_dump main_new_gm_sold_old_contract main_got_final_year_rfa main_got_only_late_picks main_age_28_31 main_age_32_plus main_defenceman main_clause main_signed_as_ufa main_two_seasons_left main_three_plus_seasons_left main_former_top10_pick main_war_most_recent_season main_games_played_share main_goalie main_got_a_player if in_main_regression == 1 & one_row_per_trade == 1, noconstant vce(robust)
regress realized_npv_played_only main_sold_for_just_picks main_higher_at_deadline main_higher_earlier_in_season main_got_rental main_retained_salary main_got_one_for_two_or_more main_took_cap_dump main_new_gm_sold_old_contract main_got_final_year_rfa main_got_only_late_picks main_age_28_31 main_age_32_plus main_defenceman main_clause main_signed_as_ufa main_two_seasons_left main_three_plus_seasons_left main_former_top10_pick main_war_most_recent_season main_games_played_share main_goalie main_got_a_player if in_main_regression == 1 & one_row_per_trade == 1, noconstant vce(robust)
```

## 3. The regression with an intercept (Section 3)

The same regressions with an intercept added. Read `_cons`: it is not statistically significant in either.

```stata
regress tradeday_xnpv main_sold_for_just_picks main_higher_at_deadline main_higher_earlier_in_season main_got_rental main_retained_salary main_got_one_for_two_or_more main_took_cap_dump main_new_gm_sold_old_contract main_got_final_year_rfa main_got_only_late_picks main_age_28_31 main_age_32_plus main_defenceman main_clause main_signed_as_ufa main_two_seasons_left main_three_plus_seasons_left main_former_top10_pick main_war_most_recent_season main_games_played_share main_goalie main_got_a_player if in_main_regression == 1 & one_row_per_trade == 1, vce(robust)
regress realized_npv main_sold_for_just_picks main_higher_at_deadline main_higher_earlier_in_season main_got_rental main_retained_salary main_got_one_for_two_or_more main_took_cap_dump main_new_gm_sold_old_contract main_got_final_year_rfa main_got_only_late_picks main_age_28_31 main_age_32_plus main_defenceman main_clause main_signed_as_ufa main_two_seasons_left main_three_plus_seasons_left main_former_top10_pick main_war_most_recent_season main_games_played_share main_goalie main_got_a_player if in_main_regression == 1 & one_row_per_trade == 1, vce(robust)
```

## 4. The trades after March 2022 (Table 5)

The same regression on the trades it was not estimated on. Read `main_clause`, `main_age_28_31`, and `main_former_top10_pick`.

```stata
regress tradeday_xnpv main_sold_for_just_picks main_higher_at_deadline main_higher_earlier_in_season main_got_rental main_retained_salary main_got_one_for_two_or_more main_took_cap_dump main_new_gm_sold_old_contract main_got_final_year_rfa main_got_only_late_picks main_age_28_31 main_age_32_plus main_defenceman main_clause main_signed_as_ufa main_two_seasons_left main_three_plus_seasons_left main_former_top10_pick main_war_most_recent_season main_games_played_share main_goalie main_got_a_player if in_regression_after_2022 == 1 & one_row_per_trade == 1, noconstant vce(robust)
regress realized_npv main_sold_for_just_picks main_higher_at_deadline main_higher_earlier_in_season main_got_rental main_retained_salary main_got_one_for_two_or_more main_took_cap_dump main_new_gm_sold_old_contract main_got_final_year_rfa main_got_only_late_picks main_age_28_31 main_age_32_plus main_defenceman main_clause main_signed_as_ufa main_two_seasons_left main_three_plus_seasons_left main_former_top10_pick main_war_most_recent_season main_games_played_share main_goalie main_got_a_player if in_regression_after_2022 == 1 & one_row_per_trade == 1, noconstant vce(robust)
```

## 5. Change over time (Section 4)

The size of the gap between the two clubs regressed on the season. Read `season`, the change in the gap each season.

Equation: `gap_tradeday = a + b*season + e`

```stata
regress gap_tradeday season if in_trend_test == 1, vce(robust)
regress gap_realized season if in_trend_test == 1, vce(robust)
```
