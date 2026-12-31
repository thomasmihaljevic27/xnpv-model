# Literature review: sources and a proposed shape

Researched 2026-12-31 for WORK_QUEUE item 4a. Nothing here is review text; the writing starts in a new session.

## Start here: Thomas's action items (read these to him when the session opens)

1. **Do (Thomas):** get the full text of Pinheiro and Szymanski through the university library (doi 10.1515/jqas-2024-0063).
2. **Do (Thomas):** run the EconLit and ProQuest searches below, and save whatever looks like a study that values trades.
3. **Decide (Thomas):** whether to ask Karl if a Master's thesis can be cited. Until he says otherwise, nothing that is not peer-reviewed is cited: Tulsky, Hockey Graphs, Rosternomics,
   PuckQL and Murto are out (Thomas, 2026-12-31: "I could ask Karl but I feel like I know the answer").
4. **Decide (Thomas):** the four take-aways under "Proposed shape", and whether the five pages include the reference list.
5. **Do (Claude), before drafting:** confirm Scully (1974), read the abstract of Idson and Kahane (2000), and confirm the year of Pinheiro and Szymanski.

Because work that is not peer-reviewed does exist, the claim in the review has to read "no **peer-reviewed** study was found that ...".

## Search terms

The same strings work in both databases. In EconLit, search abstracts (AB) as well as titles; in ProQuest, use "Anywhere except full text", and include Dissertations & Theses. A thesis that already
does this matters to the claim even if it is not cited.

1. Trades in any major sport (the main search):
   `("player trades" OR "traded players" OR "trade deadline" OR "trading players" OR "draft pick trades" OR "trading draft picks") AND (hockey OR NHL OR baseball OR MLB OR basketball OR NBA OR football OR NFL OR "professional sports")`
2. Hockey only, wider:
   `("National Hockey League" OR NHL) AND (trade OR trades OR traded OR trading) AND (valu* OR surplus OR efficien* OR mispric* OR overpa*)`
3. Pricing draft picks:
   `("draft pick*" OR "entry draft" OR "amateur draft") AND ("surplus value" OR "market efficiency" OR overvalu* OR "loser's curse" OR "pick value")`
4. Contract clauses:
   `("no-trade clause*" OR "no-movement clause*" OR "no-move clause*") AND (hockey OR baseball OR basketball OR sport*)`
5. If search 1 returns too much in EconLit, add the subject codes for sports economics: `AND (Z22 OR Z23 OR L83)`.
6. In Google Scholar, open "Cited by" under Massey and Thaler (2013), tick "Search within citing articles" and search `hockey trade`; then read everything that cites Pinheiro and Szymanski.

## The brief

- **Length:** five pages at most (Thomas, 2026-12-31). Taken here to mean the text without its reference list; confirm with Thomas.
- **Karl's brief (2026-12-29):** set the thesis beside similar work: have other academics tried to quantify trades in any major sport, how did they do it,
  and how does this approach fit in. Not the NHL's rules.

## The answer to Karl's question

Yes, but in pieces. Academics have tested whether trades of baseball players are efficient, whether trades of NFL draft picks are priced correctly, and how NHL and
soccer clubs bargain over players. No academic study found here values the players, draft picks and prospects in the same trades on one scale and then checks those values
against what the assets delivered. The closest attempts at that are on two websites, one for baseball and one for the NHL, and neither is peer-reviewed.

**How far that claim can go.** It rests on Crossref, OpenAlex and web searches on 2026-12-31, in English. Google Scholar, EconLit and ProQuest (theses) were not
searched. Write "no peer-reviewed study was found that ...", never "no study exists". Do before it is final: one search of EconLit and ProQuest through the university library.

## Proposed shape: four take-aways, about four and a half pages

Agree these with Thomas before drafting.

1. **Trades are a test of whether clubs price assets correctly, and few have used them.** Sports give observable performance and pay, so economists use them to test
   markets. Most of that work is on salaries and drafts. (About half a page: Kahn; Rosen and Sanderson; Hakes and Sauer.)
2. **Where trades have been valued, one kind of asset was valued at a time.** Players in baseball, draft picks in the NFL. (About a page and a half: Pinheiro and
   Szymanski; Massey and Thaler; Brill and Wyner; Hobbs and Singh.)
3. **In hockey the parts exist, but not the whole.** Draft pick values and salary studies. (About a page: Schuckers and Argeris;
   Moreau, Perera and Swartz; Jones and Walsh; Idson and Kahane; Hobbs and Singh, whose sample includes the NHL.)
4. **This thesis puts the three assets on one scale and checks the result twice.** Each trade is valued on the day it was made and again on what was delivered, so a
   mispricing must show in both. (About a page and a half, with one small table: study, sport, assets, how valued, checked against outcomes.)

## Core sources (cite these)

"Checked" says what was read. An abstract is enough to describe what a paper did and found; it is not enough to criticize its method.

### Trades valued directly

| Source | What it did and found | How this thesis differs | Checked |
|---|---|---|---|
| Pinheiro, R., and S. Szymanski, "On the efficiency of trading intangible fixed assets in Major League Baseball," *Journal of Quantitative Analysis in Sports* 21(1), 23-36. doi 10.1515/jqas-2024-0063 | Treats an MLB team as a portfolio of players, each with an expected run contribution and a variance, and tests trades from 1995 to 2021 on values known before the trade. Trades became more efficient over time, which it links to data-driven front offices. **The closest academic study.** | Players only, no draft picks, prospects or contract cost in the abstract. The thesis finds no change in the size of the gap from 2017-18 to 2021-22, a much shorter period. | Abstract, both versions. **Get the full text through the library before drafting.** Online 2024; volume 21 is probably dated 2025, so check the year |
| Massey, C., and R. Thaler (2013), "The Loser's Curse: Decision Making and Market Efficiency in the National Football League Draft," *Management Science* 59(7), 1479-1495. doi 10.1287/mnsc.1120.1657 | Estimates the price of NFL draft picks from trades (407, of which 313 involve current-year picks only) and compares it with each pick's surplus value: performance priced from the veteran labour market, less pay. Top picks are overvalued. Clubs discount next year's picks at 136% a year. Clubs whose pick trades gained surplus later won more games, which the authors say may only reflect good management. **The closest method.** | Draft picks only, NFL. The thesis uses the same idea of value (performance at the market's price, less cost) for all three assets, and tests which characteristics are mispriced. | Main sections and the trade appendix |
| Brill, R., and A. Wyner, "The Loser's Curse and the Critical Role of the Utility Function," *The American Statistician* 80(1), 15-30. doi 10.1080/00031305.2025.2505512 | Argues that Massey and Thaler's result depends on assuming clubs maximize expected surplus value. If clubs want a chance at an elite player, the same trades look rational. **The main objection to this kind of study, including this one.** | xNPV is also an expected value, so the objection applies. The star value in Valuing Draft Picks puts part of the answer in the price; the rest is a limitation. | Abstract and introduction. The outline lists it as a 2024 working paper: it is now published |
| Hobbs, J., and V. Singh (2022), "The endowment effect and the trading of draft picks in major professional U.S. sports," *Economic Inquiry* 60(4), 1929-1942. doi 10.1111/ecin.13102 | Studies draft pick trades in the NBA, NFL **and NHL**. Clubs trade their own picks less readily than picks they acquired. | About which picks are traded, not whether the price was right. | Abstract |

### Bargaining and why clubs trade

| Source | What it did and found | Use | Checked |
|---|---|---|---|
| Murto, I. (2010), "Bargaining for Players: Player Trade in the National Hockey League," Master's thesis, Turku School of Economics | Applies Nash and Rubinstein bargaining to NHL trades, with counts of trades from 2000 to 2008. **Its abstract asks for later work on how to value players and on comparing their value before and after a trade**, which is what this thesis does. | The only academic work found on NHL trades as such. **Left out unless Karl allows a Master's thesis.** | Abstract, contents and first two chapters (12 of 69 pages) |
| Marburger, D. (2009), "Why Do Player Trades Dominate Sales?" *Journal of Sports Economics* 10(4), 335-350. doi 10.1177/1527002508329865 | Explains why clubs swap players instead of selling them: with equally risk-averse owners, more trades than sales are acceptable to both sides. | One sentence: a trade has no price, so its value has to be estimated. | Abstract |
| Carmichael, F., and D. Thomas (1993), "Bargaining in the Transfer Market: Theory and Evidence," *Applied Economics* 25(12), 1467-1476. doi 10.1080/00036849300000150 | English soccer transfer fees, 1990-91, fit a Nash bargaining model. | The contrast: soccer clubs pay cash, so the price is seen. In the NHL it is not. | Abstract |

### Mispricing in sports labour markets

| Source | What it did and found | Use | Checked |
|---|---|---|---|
| Hakes, J., and R. Sauer (2006), "An Economic Evaluation of the Moneyball Hypothesis," *Journal of Economic Perspectives* 20(3), 173-185. doi 10.1257/jep.20.3.173 | Some baseball skills were underpaid from 1999 to 2004, and the gap closed as the knowledge spread. | A mispricing can be found and can disappear. Compare with no change over time in Findings. | Abstract |
| Pedace, R., and C. Hall (2012), "Home Safe: No-Trade Clauses and Player Salaries in Major League Baseball," *Industrial Relations* 51(3), 627-644. doi 10.1111/j.1468-232x.2012.00693.x | Players give up some salary for a no-trade clause, 2003 to 2008, though some obtain both a clause and higher pay. | Beside the contract clause finding. It is about the price of the clause at signing; Findings is about the club that later acquires the player. | Abstract |
| Kahn, L. (2000), "The Sports Business as a Labor Market Laboratory," *Journal of Economic Perspectives* 14(3), 75-94. doi 10.1257/jep.14.3.75 | Survey: why sports are useful for testing labour economics. | Opening. | Citation |
| Rosen, S., and A. Sanderson (2001), "Labour Markets in Professional Sports," *The Economic Journal* 111(469), F47-F68. doi 10.1111/1468-0297.00598 | Survey of pay, drafts and league rules. | Opening. | Citation |

### Hockey: the parts

| Source | What it did and found | Use | Checked |
|---|---|---|---|
| Schuckers, M., and S. Argeris (2015), "You Can Beat the 'Market': Estimating the Return on Investment for NHL Team Scouting Using a Draft Value Pick Chart for the NHL," *Journal of Sports Analytics* 1(2), 111-119 (arXiv 1411.5754) | Values NHL picks on games played, ice time and goals versus threshold over seven seasons (1998 to 2002 drafts). Clubs' scouting beats the league's own rankings; no club beats the others. | Pick value from performance, before cost. | Abstract and introduction |
| Moreau, Perera and Swartz (2025), "Valuation of NHL draft picks using functional data analysis," *Journal of Sports Analytics* 11. doi 10.1177/22150218251324875 | A falling value curve by pick number; salary predicts best out of sample. | The current NHL pick curve. | Abstract |
| Jones, J. C. H., and W. Walsh (1988), "Salary Determination in the National Hockey League," *ILR Review* 41(4), 592-604. doi 10.1177/001979398804100408 | Skill is the main determinant of NHL pay, 1977-78. | What clubs pay for. | Abstract |
| Idson, T., and L. Kahane (2000), "Team Effects on Compensation," *Economic Inquiry* 38(2), 345-357 | NHL pay and teammates. | One clause, or leave out. | Citation: read the abstract first |

## Practitioner work: the nearest attempts at the whole question

Not peer-reviewed, so **not cited** (Thomas, 2026-12-31) unless Karl says otherwise. Kept here as background, and because it limits what the claim can say.

- **Tulsky, E. (2013), "NHL draft: What does it cost to trade up?"** (Broad Street Hockey, https://broadstreethockey.com/post/nhl-draft-pick-value-trading-up). The market price of NHL picks, fitted to 46 pick-only trades from
  2006 to 2012; it left out trades with players because their value would have to be estimated first, which is the step this thesis takes. Zou, Kervin and Schuckers (2026) cite it as the seminal trade-based NHL chart.
  Search excerpt and that citation read, not the whole article. Tulsky later became Carolina's general manager.
- **Hockey Graphs (2015), "When the Trade Market and Draft Market Intersect"** (https://hockey-graphs.com/2015/05/06/when-the-trade-market-and-draft-market-intersect-and-how-to-exploit-them). Sets Tulsky's price curve beside Schuckers's performance curve: the top four picks cost more in trades than
  they deliver, the NHL's version of Massey and Thaler. Search excerpt read; find the author before citing.

- **Rosternomics, "Grading Trades"** (MLB, https://rosternomics.com/resources/grading-trades). Values each player at the trade date (expected wins priced at the market, less salary) and compares
  it with what he produced. For 7,387 acquired players from 1985 to 2018 the expected values are unbiased, but explain only 8% of the variation, and the favoured side came out ahead in
  53% of trades. It concludes that trades are an efficient market. *Beside this thesis:* 62.3% of 515 trades, and 76.7% in the largest third of predicted gaps. Its 8% is per player, while the
  thesis's R-squared of 0.299 is per side of a trade, so do not compare those two.
- **PuckQL, "How much of a contract does a trade count?"** (NHL, December 2026, https://puckql.com/studies/contract-cost-in-trades). About 40 two-team trades; asks what share of a player's cap cost makes
  trades balance, and finds a quarter to a half. Prospects count as zero, and nothing is checked against outcomes.
- **PuckQL, "What a playoff race does to trade prices"** (https://puckql.com/studies/deadline-prices). 275 in-season NHL trades, 46 of them priced. Sellers with better playoff odds accept less; the effect of the
  buyer's odds is not established. Relevant to the deadline variables, none of which is a finding.

## Use only if there is room

- Burger and Walters (2009), "Uncertain Prospects," *JSE* 10(5), 485-501: returns in the baseball draft are high, and uneven in ways an efficient market would not allow. Abstract read.
- Tuck and Richards (2019), *PLOS ONE*, doi 10.1371/journal.pone.0217151: risk when players are traded for picks. Abstract read. The only other paper found that puts players and picks together.
- Chandrakumaran and others (2024), *PLOS ONE*, doi 10.1371/journal.pone.0311240: how far Australian football clubs discount future picks. Abstract read.
- Nong and Huang (2026), "Bargaining with a Deadline," *JSE* 27(3), 283-308: NBA deadline trades have no systematic effect on later team results. Abstract read.
- Lehn (1984), *Economic Inquiry* 22(1), 37-44: clubs know more about their own players than others do. Abstract read. Fits the discussion better than the review.
- Tingling, Masri and Martell (2011), *Sport, Business and Management* 1(2), 155-171: after about the first 100 NHL picks, order stops mattering. Abstract read.
- Lapré and Palazzolo (2024), *JSE*, doi 10.1177/15270025241264238: draft picks held after trades, not before, predict NFL playoff berths. Abstract read.
- Haugen (2006), *JSE* 7(3), 309-318: a theoretical model of player trade and competitive balance. Abstract read.
- Citations confirmed, content not read: Romer (2006), *JPE* 114(2), 340-365 (abstract read); Rottenberg (1956), *JPE* 64(3), 242-258; Kahane (2005), *Review of Industrial Organization* 27(1), 47-71; Kahane
  (2024), *Economics Letters* 241, 111831; Schuckers (2011), *JQAS* 7(2); Staw and Hoang (1995), *ASQ* 40(3), 474.
- Scully (1974), "Pay and Performance in Major League Baseball": **not confirmed**, the search did not return it. Check before citing.

## Do not use

Four studies cited in The Hockey Writers, "Does Being a Buyer at the Trade Deadline Really Help Teams?" (March 2, 2023,
https://thehockeywriters.com/does-being-a-buyer-at-the-trade-deadline-really-help-teams). Checked 2026-12-31 in Crossref against each journal issue: none is in the issue cited, and
other papers fill those pages. Neither DOI exists.

| Cited as | What the journal printed there |
|---|---|
| Kahane, L. H., and S. Shmanske (2018), "Do trades help sports teams improve? The impact of midseason player acquisitions on performance in the National Hockey League," *Journal of Sports Economics* 19(8), 1118-1140 | Roach on NFL position groups (1093-1121); Dagaev and Sonin, "Winning by Losing" (1122-1146) |
| Maxwell, J. P., and J. R. Steele (2015), "Roster turnover and team performance in the National Hockey League: a longitudinal investigation," *International Journal of Sports Science and Coaching* 10(2-3), 411-426 | Breiger and others on young athletes (395-411); Thomas and Wilson on rugby union (413-423); Anderson and Campbell on rowing (425-437) |
| Ma, J., and J. B. Taylor (2020), "In-season player acquisitions and team performance in the National Hockey League," *Journal of Quantitative Analysis in Sports* 16(3), 115-132, doi 10.1515/jqas-2019-0134 | The issue runs from page 183 to 269, so pages 115-132 are not in it |
| Dobson, S., and J. Goddard (2019), "The impact of trades on individual National Hockey League player performance," *Journal of Sports Economics* 20(8), 1042-1056, doi 10.1177/1527002518815719 | Duvinage and Jost on referees (1014-1050); Thrane on Norwegian soccer pay (1051-1065) |

## Corrections to our own older notes

- `Thesis_Outline.md`, Section 1.2: Brill and Wyner is published, not a 2024 working paper.
- `NHL_Trade_Market_Efficiency__Research_Brief.pdf` says there is no published estimate of what a no-trade clause is worth. For baseball there is: Pedace and Hall (2012). Claim it for the NHL only.
