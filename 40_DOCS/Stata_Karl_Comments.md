# Valuing Players: the regressions and calculations in Stata

The figures of "Valuing Players" that come from a regression or a calculation on the data, in the order they appear,
with the commands that reproduce them and what each command prints. Every CSV named below is in the same folder as
this file, and `karl_comments.do` holds every command in order. Start Stata in that folder:

```stata
cd "C:\path\to\this\folder"
```

Money in the CSVs is in $ millions at the 2025-26 salary cap ($95.5 million). The contract regressions below are run
on the cap hit as a percent of that cap (each block creates it), so that their coefficients read as Tables 10 to 12
print them. Stata's p-values for least squares use the t distribution and the document's use the normal, so a third
decimal can differ. The commands were written and their results computed in Python; they have not been run in Stata.

---

## 1. Table 6: how much a player plays

### Data

```stata
import delimited using "skater_forecast_pairs.csv", clear
```

The file holds one row for every skater, valuation season and season ahead that the forecast is estimated on, for
every valuation season from 2010-11 to 2025-26. Table 6 is the regression for the valuation season itself
(`seasons_ahead == 0`) as estimated for the 2025-26 valuation, which uses only seasons before 2025-26
(`season < 2025`). A season he did not play has no games share and drops out.

| Variable | What it is |
|---|---|
| `player_id` | The player; standard errors are clustered on it |
| `season` | The season forecast (2024 = 2024-25) |
| `seasons_ahead` | Seasons ahead of the valuation season (0 = the valuation season) |
| `gp_share` | Share of his team's 82 games he played that season (the outcome) |
| `gp_share_trail` | His games share over the three seasons before, weighted 50/30/20 |
| `seasons_since_debut` | NHL seasons since his debut |
| `age_minus27`, `age_minus27_sq` | Age less 27.22 (the mean age in the sample), and its square |
| `war_trail` | His WAR over the three seasons before, weighted 50/30/20 |

### The four columns of Table 6

```stata
count if seasons_ahead == 0 & season < 2025 & !missing(gp_share)
regress gp_share gp_share_trail if seasons_ahead == 0 & season < 2025, vce(cluster player_id)
regress gp_share gp_share_trail seasons_since_debut if seasons_ahead == 0 & season < 2025, vce(cluster player_id)
regress gp_share gp_share_trail seasons_since_debut age_minus27 age_minus27_sq if seasons_ahead == 0 & season < 2025, vce(cluster player_id)
regress gp_share gp_share_trail seasons_since_debut age_minus27 age_minus27_sq war_trail if seasons_ahead == 0 & season < 2025, vce(cluster player_id)
```

Stata prints (coefficient, clustered standard error):

1. gp_share_trail 0.6716 (0.0119), _cons 0.2160 (0.0099); R2 0.2758; N 11,844
2. gp_share_trail 0.6797 (0.0121), seasons_since_debut -0.0016 (0.0007), _cons 0.2165 (0.0098); R2 0.2761; N 11,844
3. gp_share_trail 0.6952 (0.0120), seasons_since_debut 0.0060 (0.0009), age_minus27 -0.0114 (0.0008), age_minus27_sq 0.0006 (0.0001), _cons 0.1656 (0.0103); R2 0.2894; N 11,844
4. gp_share_trail 0.6247 (0.0132), seasons_since_debut 0.0049 (0.0009), age_minus27 -0.0101 (0.0008), age_minus27_sq 0.0006 (0.0001), war_trail 0.0376 (0.0024), _cons 0.1936 (0.0106); R2 0.3030; N 11,844

Leaving out `season < 2025` adds the 2025-26 season's rows and moves every coefficient; leaving out
`seasons_ahead == 0` pools all the seasons ahead into one regression.

## 2. Table 7: whether he plays at all

Same data. The outcome is `played`, 1 if he played at least one NHL game that season; the sample keeps the seasons he
did not play.

| Variable | What it is |
|---|---|
| `played` | 1 if he played an NHL game that season (the outcome) |
| `age_minus27_season` | His age in the season forecast, less 27.22 |
| `defence` | 1 for a defenceman |
| `under_contract` | 1 if a contract signed by the valuation date covers that season |
| `pre_2018` | 1 for a season before 2018-19, which the contract records do not cover |

```stata
logit played age_minus27_season if seasons_ahead == 0 & season < 2025, vce(cluster player_id)
logit played age_minus27_season war_trail gp_share_trail defence if seasons_ahead == 0 & season < 2025, vce(cluster player_id)
logit played age_minus27_season war_trail gp_share_trail defence under_contract pre_2018 if seasons_ahead == 0 & season < 2025, vce(cluster player_id)
```

Stata prints (coefficients on the log odds):

1. age_minus27_season -0.1708, _cons 1.2507; pseudo R2 0.1040; N 16,420
2. age_minus27_season -0.2828, war_trail 0.9105, gp_share_trail 4.6037, defence 0.4066, _cons -1.6989; pseudo R2 0.3375; N 16,420
3. age_minus27_season -0.2746, war_trail 0.8307, gp_share_trail 4.4733, defence 0.3560, under_contract 2.0880, pre_2018 1.0528, _cons -2.6103; pseudo R2 0.3795; N 16,420

The model's own logistic regression adds a very small penalty against perfectly predicted outcomes, so its
coefficients differ from these in the third or fourth decimal.

## 3. Appendix A: the same two regressions for each season ahead

Same data. The regressions of Tables 6 and 7 are estimated separately for the valuation season and each of the
following seasons; Tables A1 and A2 report them up to five seasons ahead.

```stata
forvalues s = 0/5 {
    regress gp_share gp_share_trail seasons_since_debut age_minus27 age_minus27_sq war_trail if seasons_ahead == `s' & season < 2025, vce(cluster player_id)
}
forvalues s = 0/5 {
    logit played age_minus27_season war_trail gp_share_trail defence under_contract pre_2018 if seasons_ahead == `s' & season < 2025, vce(cluster player_id)
}
```

Stata prints, for the games share (the valuation season is Table 6's last column):

- one season ahead: gp_share_trail 0.4724 (0.0176), seasons_since_debut 0.0072 (0.0012), age_minus27 -0.0130 (0.0010), age_minus27_sq 0.0010 (0.0001), war_trail 0.0415 (0.0029), _cons 0.2887 (0.0142); R2 0.2117; N 9,812
- two: gp_share_trail 0.3990 (0.0201), seasons_since_debut 0.0110 (0.0014), age_minus27 -0.0149 (0.0011), age_minus27_sq 0.0012 (0.0002), war_trail 0.0391 (0.0033), _cons 0.3248 (0.0165); R2 0.1744; N 8,030
- three: gp_share_trail 0.3400 (0.0226), seasons_since_debut 0.0148 (0.0017), age_minus27 -0.0157 (0.0013), age_minus27_sq 0.0012 (0.0002), war_trail 0.0375 (0.0036), _cons 0.3551 (0.0188); R2 0.1532; N 6,490
- four: gp_share_trail 0.2899 (0.0250), seasons_since_debut 0.0213 (0.0020), age_minus27 -0.0185 (0.0016), age_minus27_sq 0.0013 (0.0003), war_trail 0.0348 (0.0040), _cons 0.3687 (0.0213); R2 0.1477; N 5,153
- five: gp_share_trail 0.2724 (0.0286), seasons_since_debut 0.0054 (0.0025), age_minus27 -0.0124 (0.0019), age_minus27_sq 0.0012 (0.0003), war_trail 0.0384 (0.0043), _cons 0.4615 (0.0246); R2 0.1147; N 4,021

and for the chance of playing (the valuation season is Table 7's last column):

- one season ahead: age_minus27_season -0.3077, war_trail 0.8834, gp_share_trail 4.2042, defence 0.4574, under_contract 1.5664, pre_2018 0.4605, _cons -2.1644; pseudo R2 0.3728; N 15,407
- two: age_minus27_season -0.3371, war_trail 0.9078, gp_share_trail 3.9644, defence 0.4867, under_contract 1.2669, pre_2018 0.2537, _cons -1.9833; pseudo R2 0.3771; N 14,405
- three: age_minus27_season -0.3645, war_trail 0.8823, gp_share_trail 3.8202, defence 0.5104, under_contract 1.0683, pre_2018 0.1490, _cons -1.8739; pseudo R2 0.3849; N 13,392
- four: age_minus27_season -0.3908, war_trail 0.8314, gp_share_trail 3.7249, defence 0.5162, under_contract 1.1165, pre_2018 0.0276, _cons -1.7321; pseudo R2 0.3928; N 12,406
- five: age_minus27_season -0.4273, war_trail 0.7937, gp_share_trail 3.7247, defence 0.5345, under_contract 1.2854, pre_2018 -0.1521, _cons -1.5469; pseudo R2 0.4069; N 11,412

## 4. The 58.3%: team Game Value and team goal differential

```stata
import delimited using "gv_team_seasons.csv", clear
regress goal_diff_gv_games game_value
```

| Variable | What it is |
|---|---|
| `season`, `team` | The team-season, 2017-18 to 2025-26 |
| `goal_diff_gv_games` | The team's goal differential in the games that have Game Value (the outcome) |
| `game_value` | The sum of the team's skaters' Game Value over the season |

Stata prints: game_value 1.1321 (0.0570); R-squared 0.5833; N 284. The R-squared is the 58.3%; it was computed from the play-by-play data, not taken from
elsewhere.

## 5. Table 9: the forecast and trailing WAR against Game Value

```stata
import delimited using "gv_player_seasons.csv", clear
```

| Variable | What it is |
|---|---|
| `player_id` | The player |
| `season` | The season (2017 = 2017-18) |
| `defence` | 1 for a defenceman |
| `war_trail` | His WAR over the three seasons before, weighted 50/30/20 |
| `war_fcst` | The forecast of his WAR for that season if he plays, from that season's valuation |
| `gv_adj` | His GV-adj that season, in wins |
| `war_fcst_next`, `gv_adj_next` | The forecast for the season after, and his GV-adj in it |
| `same_season` | 1 for the rows of Table 9's first three columns |
| `next_season` | 1 for the rows of its last column |

```stata
correlate gv_adj war_trail war_fcst if same_season == 1
correlate gv_adj war_trail war_fcst if same_season == 1 & defence == 0
correlate gv_adj war_trail war_fcst if same_season == 1 & defence == 1
correlate gv_adj_next war_trail war_fcst_next if next_season == 1
```

Stata prints, in the first column of each matrix, the correlation of each measure with Game Value:

- all skaters: trailing WAR 0.5883, forecast 0.6255 (N 6,027)
- forwards: trailing WAR 0.6617, forecast 0.6822 (N 3,937)
- defencemen: trailing WAR 0.3070, forecast 0.3328 (N 2,090)
- one season further: trailing WAR 0.5518, forecast 0.6029 (N 4,793)

## 6. Table 10: the price line, in percent of the cap

```stata
import delimited using "price_line_skaters.csv", clear
generate cap_pct = cap_hit / 95.5 * 100
generate min_pct = league_min / 95.5 * 100
```

| Variable | What it is |
|---|---|
| `player_id` | The player; standard errors are clustered on it |
| `cap_hit`, `cap_pct` | Cap hit as a share of the cap in the contract's first season, in $M at the 2025-26 cap and in percent (the outcome) |
| `league_min`, `min_pct` | The league minimum in the same units, the lower limit of the Tobit regression |
| `war_fcst` | The forecast of his WAR in the contract's first season, dated at the signing |
| `defence` | 1 for a defenceman |
| `term` | Contract length in years |

```stata
tobit cap_pct war_fcst, ll(min_pct)
estimates store wins
tobit cap_pct war_fcst c.war_fcst#c.defence, ll(min_pct)
estimates store defence
tobit cap_pct war_fcst c.war_fcst#c.defence term, ll(min_pct) vce(cluster player_id)
tobit cap_pct war_fcst c.war_fcst#c.defence term, ll(min_pct)
estimates store adopted
lrtest wins defence
lrtest defence adopted
```

Stata prints:

- wins alone: war_fcst 3.2680, _cons 0.8755; sigma 2.2206; log-likelihood -4,412.39
- with the defenceman term: war_fcst 3.1183, c.war_fcst#c.defence 1.4377, _cons 0.8170; sigma 2.1826; log-likelihood -4,375.86
- the adopted price line (coefficient, clustered standard error): war_fcst 1.7509 (0.0820), c.war_fcst#c.defence 0.4079 (0.1624), term 0.8910 (0.0270), _cons -0.4309 (0.0652); sigma 1.5588; log-likelihood -3,729.67; N 2,336, 521 left-censored
- the defenceman term against wins alone: LR chi2(1) = 73.06, p < 0.0001
- the term premium against no term: LR chi2(1) = 1292.37, p < 0.0001

Two things in the output need reading. First, the scale: the coefficients are in percentage points of the cap, as
Table 10 prints them. The equation in the text writes the same line in shares of the cap, which are the percentages
divided by 100: 1.75% of the cap per forecasted win is 0.0175. In dollars at the 2025-26 cap, a forecasted win is
`display 0.017509 * 95.5`, about $1.67 million.

Second, σ (Table 10's "Spread of the price"). The Tobit regression assumes each contract's cap hit is the price line's
price plus a normally distributed error, with any price below the league minimum paid at the minimum. σ is the
standard deviation of that error: about two-thirds of cap hits lie within one σ of the price line. Stata prints its
square, the variance, as `var(e.cap_pct)` under the coefficients (versions before Stata 15 print `/sigma` itself); σ is
its square root.

## 7. Table 11: the cap hit by years of term, and its graph

Same data, after the commands of Section 6. Each regression's average predicted cap hit, allowing for the league
minimum, against the average cap hit observed, by contract length:

```stata
quietly tobit cap_pct war_fcst c.war_fcst#c.defence, ll(min_pct)
predict e_free, ystar(min_pct, .)
quietly tobit cap_pct war_fcst c.war_fcst#c.defence term, ll(min_pct)
predict e_in, ystar(min_pct, .)
tabstat cap_pct e_free e_in, by(term) statistics(mean n)
preserve
collapse (mean) cap_pct e_free e_in, by(term)
twoway (connected cap_pct term) (connected e_free term) (connected e_in term), legend(order(1 "Observed" 2 "Price line without term" 3 "Adopted price line")) ytitle("Mean cap hit, % of the cap") xtitle("Years of term")
restore
```

Stata prints, by years of term (observed / price line without term / adopted price line, percent of the cap):
1: 1.47 / 2.29 / 1.56; 2: 2.07 / 2.67 / 2.32; 3: 3.55 / 3.43 / 3.51; 4: 4.87 / 3.77 / 4.56; 5: 6.24 / 4.69 / 6.05; 6: 6.46 / 4.25 / 6.63; 7: 8.22 / 5.27 / 8.10; 8: 9.53 / 6.53 / 9.73.

Without a term for contract length, the price line overprices one- and two-year contracts and underprices long
ones; with it, each length is priced close to what clubs pay.

## 8. Table 12: other forms of the price line, compared in sample

Same data. Each form adds terms to the adopted price line, except the last two, which replace the first-season
forecast with its average over the contract's term. The likelihood-ratio test asks whether a form's added terms
improve the fit; it exists only for forms that contain the adopted line. The Akaike and Bayesian information criteria
(AIC and BIC) compare any of the forms on the same contracts, with a penalty for each added term (BIC's penalty is the
larger); lower is better.

```stata
quietly tobit cap_pct war_fcst c.war_fcst#c.defence term, ll(min_pct)
estimates store adopted
quietly tobit cap_pct war_fcst c.war_fcst#c.defence term term_war0plus, ll(min_pct)
estimates store onestep
quietly tobit cap_pct war_fcst c.war_fcst#c.defence term term_war0to1 term_war1to2 term_war2plus, ll(min_pct)
estimates store groups
quietly tobit cap_pct war_fcst c.war_fcst#c.defence term c.term#c.war_fcst, ll(min_pct)
estimates store termxwar
quietly tobit cap_pct war_fcst c.war_fcst#c.defence term rfa c.rfa#c.war_fcst c.rfa#c.war_fcst#c.defence c.rfa#c.term, ll(min_pct)
estimates store rfa
quietly tobit cap_pct war_fcst c.war_fcst#c.defence term c.war_fcst#c.war_fcst, ll(min_pct)
estimates store squared
quietly tobit cap_pct war_fcst c.war_fcst#c.defence term war_fcst_over1, ll(min_pct)
estimates store bend
quietly tobit cap_pct war_fcst c.war_fcst#c.defence term start_2022plus c.start_2022plus#c.war_fcst c.start_2022plus#c.war_fcst#c.defence c.start_2022plus#c.term, ll(min_pct)
estimates store late
quietly tobit cap_pct war_fcst_term_avg c.war_fcst_term_avg#c.defence term, ll(min_pct)
estimates store termavg
quietly tobit cap_pct war_exp_term_avg c.war_exp_term_avg#c.defence term, ll(min_pct)
estimates store termexp
foreach m in onestep groups termxwar rfa squared bend late {
    lrtest adopted `m'
}
estimates stats adopted onestep groups termxwar rfa squared bend late termavg termexp
```

| Variable | What it is |
|---|---|
| `term_war0plus` | `term` when `war_fcst` is 0 or more, else 0 |
| `term_war0to1`, `term_war1to2`, `term_war2plus` | `term` when `war_fcst` is in that range, else 0 |
| `rfa` | 1 for a restricted free agent's contract |
| `war_fcst_over1` | `war_fcst` less 1 above one forecasted win, else 0 |
| `start_2022plus` | 1 for a contract starting in 2022-23 or later |
| `war_fcst_term_avg` | The forecast of his WAR averaged over every season of the contract, dated at the signing |
| `war_exp_term_avg` | The same, each season multiplied by his chance of playing it |

Stata prints (likelihood-ratio statistic with the number of added terms in brackets; lowest AIC and BIC marked):

| Form | Log-likelihood | LR against the adopted line | p | AIC | BIC | Lowest |
|---|---|---|---|---|---|---|
| Adopted price line | -3,729.67 |  |  | 7,469.34 | 7,498.12 |  |
| Term premium only from 0 WAR | -3,708.41 | 42.51 (1) | < 0.0001 | 7,428.83 | 7,463.37 | BIC |
| Term premium by forecast group | -3,705.51 | 48.33 (3) | < 0.0001 | 7,427.02 | 7,473.07 | AIC  |
| Term times forecast | -3,723.82 | 11.70 (1) | 0.0006 | 7,459.65 | 7,494.18 |  |
| Separate line for RFAs | -3,721.90 | 15.54 (4) | 0.0037 | 7,461.81 | 7,513.61 |  |
| Forecast squared | -3,725.93 | 7.48 (1) | 0.0063 | 7,463.87 | 7,498.41 |  |
| Bend at one win | -3,728.26 | 2.82 (1) | 0.0930 | 7,468.52 | 7,503.06 |  |
| Separate line from 2022-23 | -3,727.35 | 4.64 (4) | 0.3263 | 7,472.70 | 7,524.51 |  |
| Term average of the forecast | -3,750.52 |  |  | 7,511.05 | 7,539.83 |  |
| Term average x chance of playing | -3,734.21 |  |  | 7,478.41 | 7,507.20 |  |

## 9. Each season's cap hit on that season's forecast

A version of the price line not in the document: one row for each season of each contract, the cap hit regressed on
the forecast for that season (each dated at the signing), with the cap assumed to grow 3% a year. A cap hit is fixed
in dollars, so as a share of each season's cap it falls by 3% a year: the outcome is the first season's share divided
by 1.03 for each season after the first, and the league minimum is treated the same way.

```stata
import delimited using "contract_seasons.csv", clear
generate cap_pct = cap_hit_grown / 95.5 * 100
generate min_pct = league_min_grown / 95.5 * 100
tobit cap_pct war_fcst_season c.war_fcst_season#c.defence, ll(min_pct) vce(cluster player_id)
tobit cap_pct war_fcst_season c.war_fcst_season#c.defence term, ll(min_pct) vce(cluster player_id)
```

| Variable | What it is |
|---|---|
| `contract` | The contract (its row in `price_line_skaters.csv`) |
| `player_id` | The player; standard errors are clustered on it |
| `season_of_contract` | 1 for the contract's first season, 2 for its second, and so on |
| `first_season`, `term`, `defence` | As in `price_line_skaters.csv` |
| `cap_hit`, `league_min` | As in `price_line_skaters.csv` (the same on every row of a contract) |
| `cap_hit_grown`, `league_min_grown` | The same divided by 1.03 for each season after the first |
| `war_fcst_season` | The forecast of his WAR that season if he plays, dated at the signing |
| `p_play_season` | His chance of playing that season, from the same forecast |

Stata prints:

1. without term: war_fcst_season 2.8574 (0.1011), c.war_fcst_season#c.defence 1.3907 (0.2476), _cons 2.0671 (0.1062); sigma 2.5304; N 5,439 contract-seasons, 2,336 contracts, 612 left-censored
2. with term: war_fcst_season 1.5731 (0.0868), c.war_fcst_season#c.defence 0.3140 (0.2000), term 0.8750 (0.0259), _cons -0.2946 (0.0769); sigma 1.5864; N 5,439 contract-seasons, 2,336 contracts, 612 left-censored

The file has 5,439 contract-seasons; mean forecast 0.630 WAR over all seasons, 0.473 in the first. A long contract contributes a row for each of its seasons, so it carries more weight than in
the document's price line, where each contract is one row.

## 10. Table 13: the weights on control seasons

```stata
import delimited using "control_decisions.csv", clear
label define grp 1 "below 0, or no forecast" 2 "0 to 1" 3 "1 to 3" 4 "3 or more"
label values fcst_group grp
generate played_if_q = played_next if qualified == 1 & played_final == 1
collapse (count) decisions = qualified (mean) qualified played_if_q (count) n_q = played_if_q, by(fcst_group)
generate weight = qualified * played_if_q
list fcst_group decisions qualified played_if_q n_q weight
```

| Variable | What it is |
|---|---|
| `player` | The player |
| `final_season` | The contract's final season (2018 = 2018-19); the decision is made the summer after |
| `war_fcst` | The forecast of his WAR if he plays, for the season after the contract (blank if he has none) |
| `fcst_group` | Table 13's row: 1 below 0 or no forecast, 2 from 0 to 1, 3 from 1 to 3, 4 for 3 or more |
| `qualified` | 1 if his club tendered a qualifying offer, 0 if it let him go |
| `played_final` | 1 if he played an NHL game in the contract's final season |
| `played_next` | 1 if he played an NHL game the season after |

Each row of the listing is a row of Table 13. `qualified` is the share of decisions in which the club tendered the
offer. `played_if_q` is the share who played the next season, among the `n_q` players who were qualified and had
played the final season (so the two shares have different denominators). The weight on a control season is the
product: the chance the club keeps him, times the chance a kept player plays. Stata lists (group: decisions, qualified,
played if qualified, weight): 4: 10 decisions, qualified 1.0000, played if qualified 1.0000 (of 10), weight 1.0000; 3: 176 decisions, qualified 0.9602, played if qualified 1.0000 (of 166), weight 0.9602; 2: 904 decisions, qualified 0.7799, played if qualified 0.8804 (of 652), weight 0.6866; 1: 1,180 decisions, qualified 0.6542, played if qualified 0.6778 (of 329), weight 0.4434.

## 11. Goaltenders

### The age term

```stata
import delimited using "goalie_age_rows.csv", clear
regress war_minus_fcst age_minus27 if season < 2025
```

| Variable | What it is |
|---|---|
| `goalie`, `season` | The goaltender-season; `season < 2025` keeps those the 2025-26 valuation uses |
| `war_minus_fcst` | His season WAR less the forecast from his record (35% of his 50/30/20 WAR, 65% the league average) |
| `age_minus27` | His age less 27.22 |

Stata prints: age_minus27 -0.0886 (0.0223), _cons 0.2493 (0.0991); p 0.0001; N 865. Each year of age lowers the forecast by the age coefficient (the version of the document
dated before 2026-11-26 rounds it to 0.10; it is 0.09).

### The chance of playing

```stata
import delimited using "goalie_play_rows.csv", clear
logit played age_minus27_season war_fcst gp_share_recent if seasons_ahead == 0 & season < 2025
forvalues s = 0/12 {
    logit played age_minus27_season war_fcst gp_share_recent age_minus27_season_sq if seasons_ahead == `s' & season < 2025
}
```

| Variable | What it is |
|---|---|
| `played` | 1 if he played an NHL game that season (the outcome) |
| `seasons_ahead`, `season` | As in Section 1 |
| `age_minus27_season`, `age_minus27_season_sq` | His age in the season forecast less 27.22, and its square |
| `war_fcst` | The forecast from his record |
| `gp_share_recent` | His games in the most recent season, over 82 |

Stata prints, for the valuation season: age_minus27_season -0.1299, war_fcst 1.1328, gp_share_recent 6.4638, _cons -1.9755; N 1,390. The loop adds age squared for each season ahead; its p-value is
the one the text reports.

### The price line

```stata
import delimited using "price_line_goalies.csv", clear
generate cap_pct = cap_hit / 95.5 * 100
generate min_pct = league_min / 95.5 * 100
tobit cap_pct war_fcst term, ll(min_pct)
estimates store g_adopted
quietly tobit cap_pct war_fcst, ll(min_pct)
lrtest . g_adopted
```

The variables are as in Section 6; `war_fcst` is the forecast from his record, dated at the signing.

Stata prints: war_fcst 2.1383 (0.1572), term 0.8117 (0.0556), _cons -3.1707 (0.2583); sigma 1.2776; N 333, 57 left-censored; term LR chi2(1) = 159.23.
