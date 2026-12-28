// prospect_doc.js v1.0 -- builds "Valuing Prospects.docx" (40_DOCS/), the third of the four write-up chunks (WORK_QUEUE 0a).
//
// v1.0 (2026-11-27; Thomas: "Agreed, build it", on the outline agreed that day). Sections 7 and 8 and Appendix B of
// "Valuing Players, Draft Picks, and Prospects" v5.0 (model_doc.js v5.0) made into a document of their own, built as
// "Valuing Players" and "Valuing Draft Picks" are (player_doc.js, pick_doc.js): no glossary, each term defined where it
// first appears, the remaining-NPV formula in full, each limit said once, under the writing-style skill v2.0.
//   - Thomas's comments on v5.0's prospect sections (his copy, commit 1026401): 93 (the paragraph on how candidates are
//     judged cut; each caption says it), 94 (out-of-sample RMSE, never held-out error), 95 (no first person), 96 (what age
//     measures, rewritten), 97 (D+2 named as the example season), 98 (each age form named adopted or alternative), 99
//     ("not nested" said in words), 100 ("the median forward scores").
//   - The trade, added up, closes the document (Thomas's choice); its rules are cited from "Valuing Players"; the D+2
//     build-up table joins the other seasons in Appendix A.
//   - Figures: OUTPUT_DIR/model_doc/numbers.json (model_doc_figures.py v4.5: the prospect outputs of 2026-11-24 on today's
//     model; nhl_arrival_timing.py re-run 2026-11-27, its summary unchanged).
//
// v1.1 (2026-11-27; Thomas: "made a few notes and changes"). His edits to his copy (64933c8) carried in; cap* defined after
// the formula (his edit removed its definition); his notes: the age equation beside the explanation of age, "no prospect's
// xNPV", "of the cap", "the 2019 second-round pick", the traded-prospects section cut (its total kept in the limitation).
//
// v1.2 (2026-11-27; Thomas, an outside review): Suzuki's three parts named so they add up; "each player is valued by exactly
// one model"; "share of the cap" for "dollars"; the Suzuki inputs in two sentences; Section 9's alternative named rejected;
// "the current version" of the NHLe table; five colons joining sentences made periods.
//
// v1.3 (2026-11-27; Thomas: "Build it", the companion): unchanged text; a hook collects each titled table and
// figure for companion_doc.js, and the chunk is written only when this file is run.
//
// v1.4 (2026-11-29; Thomas: the combined thesis draft): the thesis hook: when thesis_doc.js requires this file, each string is renumbered for its chapter and each heading gets its thesis level and number (global.XNPV_THESIS); the paragraphs are exported as `kids`. Run on its own it writes
// the same document byte for byte (word/document.xml compared with the committed file).
//
// v1.5 (2026-12-16; Thomas: "Restructure first", after the review against the writing-style skill): the document follows
// the prospect column of the method flow chart (xNPV_All_Files/0 Method Flow.pdf): 1. Remaining NPV; 2. The Prospect Model
// (draft position, production, age, defencemen and the adopted model as its subsections); 3. Goaltenders and Undrafted
// Players; 4. Prospect xNPV (Suzuki); 5. The Trade on One Scale. The opening states the problem and a roadmap of the steps;
// each section opens on a hand-off. The data sources join Section 1. The closing limitations list is gone: the NHLe
// factors' later seasons with the sources, the regression containing its own outcomes with the sample, the goaltender and
// undrafted limits in Section 3. Tables and figures keep their numbers. The overwrite guard added (as pick_doc.js).
//
// v1.6 (2026-12-16; the review's fixes, the opening and Section 1): the prospect boundary stated by what it is, with its
// reason (the player model's forecast windows, prospect_values.py: SKATER_BACK = 3, GOALIE_BACK = 6); the remaining-NPV
// formula written as Valuing Draft Picks writes NPV (divided by each season's salary cap; market price for V); Section 1's
// opener no longer repeats the opening; the sample built step by step (players, prospect-seasons, goaltenders, skaters);
// the D+1 rule given its reason; "draft pick", "controlled his rights", "salary cap".
//
// v1.7 (2026-12-16): Thomas's saved edits to v1.6 (commit d07bf67) carried in verbatim ("final asset class", "similar
// qualities", his boundary sentences, plain minus signs in three equations); his note: the roadmap as three steps, Section 4
// the worked regression and Section 5 the trade, and an author's note that Section 5 will become its own section (left out
// of the thesis draft); his comments in chat: Section 1 opens on what a club acquires with a prospect and why the NPV is
// remaining (control seasons left, where he stands in that timeline), and the scoring paragraph says why scoring outside
// the NHL matters before where it comes from.
//
// v1.8 (2026-12-16): Thomas's saved edits to v1.7 (commit 53f00ff) carried in verbatim (the author's note added to the
// roadmap; "a hockey player"); Section 1's second paragraph split (Thomas: "Yes, split it that way"): what is known about a
// prospect and why it changes goes to the introduction before the roadmap; the control period, which makes the NPV remaining,
// joins Section 1's first paragraph.
//
// v1.9 (2026-12-16): Thomas's saved edits to v1.8 (commit ca7af03) carried in verbatim: "For example,"; "Section 5" in the
// roadmap's note; Section 1's first paragraph, scoring paragraph and sample paragraph in his words; the NHLe later-seasons
// sentence and the own-outcome paragraph cut.
//
// v1.10 (2026-12-16; Thomas: "leave the look ahead points out, fix the smaller points"): "it acquires" for a club; the
// scoring information "comes from" Elite Prospects; NHLe scoring "must be put in NHL terms" (no first person).
//
// v1.11 (2026-12-16; editing notes Thomas passed on): the boundary's closing sentence tightened (an undrafted player on a
// minor-league contract is in neither model); the introduction's second paragraph without "says"/"tells" or a colon joining
// sentences; the scoring paragraph's opener; "draft pick models"; "totalling 14,598 prospect-seasons".
//
// v1.12 (2026-12-16): Thomas's saved edits to v1.11 (commit 887b900) carried in verbatim: how Bacon estimates NHLe cut;
// "the draft pick model" for "Valuing Draft Picks" twice; the D+1 rule cut.
//
// v1.13 (2026-12-16; Thomas: "Cut it"): the sentence on the draft records, star probabilities and pricing cut from the
// scoring paragraph (each part is said where it is used).
//
// v1.14 (2026-12-16; Thomas signed off Section 1; the review's fixes to Section 2): "draft pick" and "Nth overall"; the three
// simpler decline shapes in two sentences, their table to the appendix (Table A1), their figure cut; production's opener
// no longer repeats Section 1, the 50/30/20 weights given a reason, the dropped no-record dummy cut, its results paragraph
// split, Table 3's traded column explained; age's expectation stated with its reason, the D+2 worked number from the
// adopted model (0.72%, was 0.65% from the model before the defenceman term), its p-values split over two paragraphs;
// the defencemen's expectation stated; late production kept on its hockey reason (out-of-sample RMSE dropped from the text);
// "percent of the salary cap". thesis_doc.js: the trade's tables are now 7 and 8, its figure 3.
//
// v1.15 (2026-12-16): Thomas's saved edits to v1.14 (commit c19f58b) carried in verbatim (Section 2's opening sentence;
// Figure 1 back before the regression paragraph); the opening of "Draft position and how its value fades" rewritten on his
// direction: a transition from remaining NPV (what changes from season to season includes how informative his draft
// position is), the draft-day value, then Figure 1 as the reason the weight of draft position should fade.
//
// v1.16 (2026-12-16): Thomas's saved edits to v1.15 (commit 5b6956a) carried in verbatim (Section 2's opening, the draft-
// position paragraphs, Figure 1's caption, the regression set-up, the shorter decline-shapes paragraph); his note on Table A1
// ("This has to go"): its out-of-sample RMSE column and caption sentence removed; the production subsection opens on why
// production should matter (his reasons: it changes while draft position is fixed; draft-day evaluation may carry errors or
// biases; it is the only way to tell apart prospects drafted at the same position), then the expected sign.
//
// v1.17 (2026-12-16; Thomas: "make it impersonal ... You really should do another scan for section 2"): his draft-position
// paragraph made impersonal; a full pass of Section 2: "his D+4 season"; the dummy set's one-per-row and the estimator with
// clustered standard errors (N3); Table 1 walked through in numbers; "no longer separates" (contradicted by Table 1's
// significant D+4 star value) made "a much weaker guide"; the 10-game cutoff's reason and the zero-for-no-record cost; the
// goaltender sentence no longer repeats Section 1; the production equation's symbols defined after it, theta to a explained;
// age opens on what production alone leaves out; the age-adjusted points paragraph without out-of-sample RMSE; defencemen
// open on what the model so far assumes.
//
// v1.18 (2026-12-16): Thomas's saved edits to v1.17 (commit fd27cea, up to Age) carried in verbatim, Table 2's traded-
// prospects column removed with them; his notes: Table 2 names its sample (the 2007-2017 drafted skaters, every season from
// D+1 on, in one regression) and its adopted row; the NHLe chart of the earlier draft back, in Section 1 where NHLe is
// introduced (prospect_doc_figures.py v3.0's fig_nhle.png and leagues). One symbol standard (Thomas): the star value is
// beta throughout (no theta, no a), the defenceman dummy is Def (D names the seasons, D0, D+1).
//
// v1.19 (2026-12-16): Thomas's saved edits to v1.18 (commit cac97fc) carried in verbatim ("variables", "prospect’s", the
// NHLe sentence without the 84% and the OHL example); the age opening reordered on his direction: the question (how age
// affects what production reveals, to control for it), the reason (an older prospect has had more time to develop and is
// often physically more mature), then the conclusion (18 versus 20); the definition of age joins the next paragraph.
//
// v1.20 (2026-12-16): Thomas's saved edits to v1.19 (commit 785232e) carried in verbatim (the discount's D+5 clause, the
// age-adjusted points paragraph, Table 4's row (13) and the defenceman worked example cut); the age passage simplified on
// his note ("tough to read ... redundancy"): September 15 said once, why age has a coefficient per season in one sentence,
// 18 given its reason where the discount is defined, the worked number without restating the discount; defencemen open on
// whether position changes what production is worth.
// v1.21 (2026-12-16): Thomas's saved edits to v1.20 (commit 217bde0) carried in (the draft-bias sentence, the weighting's
// reason and the star-probability clause cut; his age opening, with "as is in", "a prospects" and "they were" fixed); the
// age definition on his note: the season dummies group prospects by seasons since the draft, so a draft moves through the
// groups together, and age separates prospects within a group by draft age (D+1 range and the 0.96 pooled correlation
// from prospect_doc_figures' age_corr); why age and the season dummies are not collinear. "Age enters as a discount" cut
// (his opening says it).
// v1.22 (2026-12-16): Thomas's saved edits to v1.21 (commit 2c58b12) carried in (the age definition trimmed; "It also
// measures" and the starting-age test cut; Tables 3 and 4 without the traded-prospects column; the defenceman result moved
// into its opening paragraph; Section 4's opening, with "shows" and "a prospects" fixed, and the Suzuki paragraph cut;
// Section 5's opening). On his notes: Tables 2-4 in Table 5's style, one panel per regression (his choice of layout), from
// prospect_table_coefs.py; (5) and (8) shown once; Table A2 (the build-up) cut, since Tables 2-5 show every regression.
// Section 3 names where goaltenders' and undrafted players' values come from, with Tables A2 (goaltenders by draft
// position) and A3 (undrafted forwards by production level) (his choice of an appendix). Section 5 without what its tables
// show: the cap paragraph shortened, the closing paragraph to its one point, guarded.
// v1.23 (2026-12-16, Thomas: the panels in the text were too large): the introduction says a table comparing regressions
// shows D+2 (Suzuki's season); Tables 2-4 show each regression's D+2 coefficients and D+2 R-squared, no test column (each
// cell's p-value is its D+2 test); (5) and (10), which differ only in later seasons, stay in the appendix; the text labels
// the tests across seasons as joint, adds the squared term's, (6)'s and (12)'s; the panels moved to Tables A4-A6.
// v1.24 (2026-12-16): Gemini's review, the points Thomas agreed: "salary cap" throughout (the Section 5 paragraph no longer
// says picks and prospects are in 2025-26 dollars, which contradicted Section 1); the age example from regression (8), as
// Table 3 shows (0.65%, not the adopted model's 0.72%); 32nd; Bacon (2026) and Elite Prospects (2026) with a References
// list; "pick model", "draft pick", small phrasing; Section 4's repeat of "example"; Table 6 without the own-draft row (its
// look-ahead caveat is cut, Thomas's choice). N1: the results paragraphs after Tables 1, 3 and 4. Not taken (Thomas): the
// look-ahead caveats, a Suzuki or Table 5 walkthrough, 50/30/20 named, the author's notes removed.
// v1.25 (2026-12-17; Thomas: "Apply them all"): his saved edits (commit e1c4432) carried in, with the fixes he agreed:
// the introduction without the filler, the model acting, the casual register and the two broken sentences; the roadmap's
// steps named as in Picks, Sections 4 and 5 in it, Section 3's real reasons, the D+2 sentence back; the boundary rule moved
// to Section 1's sample paragraph (his comment); the scoring paragraph split; Section 2 without its mini-roadmap; NHL (2026)
// on the arrival figures; his Table 5 walkthrough with units, guarded, its untested cause cut; the linear-production
// paragraph shortened; the undrafted paragraph split, "in this currency" cut; his Suzuki walkthrough; Appendix B, a glossary.
// v1.35 (2026-12-23; Thomas: "fix the CapFriendly citation"): the trade cited as CapFriendly (2024), as Findings, with its
// reference; in his copy as tracked changes.
// v1.32 (2026-12-17): his saved edits on v1.31 (commit 1e9786c) carried in (the adopted-model paragraphs merged, Section 3's
// paragraphs and Section 4's opener tightened, Section 5's cap subsection, its retained-salary sentence and Table 8 cut, the
// appendix lead-ins cut), then the final sweep as triaged: where production starts to raise value (guarded); Table A1's tests and
// what rules the simpler shapes out; the undrafted direction restored (a club chose to sign them); Suzuki's sentence; the trade's
// net positions; how age is separated from the time since the draft; the 0.65% case; 0.0014%; the trade named in the opening;
// the window's reason; "a public database"; OHL spelled out; the production opener split; "retained share" throughout; PuckPedia
// cited for the cap hits (the trade record is CapFriendly's, so not for the trade).
// v1.31 (2026-12-17): Tables 2-4 gain a column with each regression's test across all seasons together (Thomas: "Add the column"),
// so every p-value the text quotes is in a table; dropping draft position from D+4 on (0.653) in Table 2's note, production from
// D+5 on (0.137) in Table 5's, extending the discount to D+5 on (0.079) in Table 3's; tables of three rows or fewer kept on one page.
// v1.30 (2026-12-17): four wording fixes Thomas approved: "regression (4)" for "specification 4"; "the draft position
// coefficients ... are"; one "and" dropped from the age-forms list; "flat penalty" in Table 3 and its appendix panel, as in the text.
// v1.33 (2026-12-21): "market price" renamed "market value" as Thomas accepted it (his copies, 65fc5ae).
//
// v1.29 (2026-12-17): his saved edits to v1.28 (commit b910d82) carried in verbatim (the adoption sentence his way, the draft-position
// paragraph merged with the lead-in to the equation, the age opener rewritten and the collinearity sentences cut, the age worked
// example cut, the age results and defenceman paragraphs rewritten); his note on Table 4: the table note says the bracketed p-values
// test the D+2 coefficient alone and the text's test a term's coefficients in several seasons together; his note on Figure 4: cut.
// v1.28 (2026-12-17): his saved edits to v1.27 (f89c725) carried in (measurement folded into the raw-pattern opener, his paragraph
// before Table 2, the results paragraph rewritten, (4) labelled adopted, the (6) sentence cut); 50/30/20 and the 10-game reason back;
// (4) adopted on the highest D+2 R-squared and every term significant (guarded); regressions renumbered (1)-(10) with no gaps, the
// two appendix-only variants named instead of numbered.
// v1.27 (2026-12-17): his saved edits to v1.26 (commit f8c0e4d) carried in verbatim (the production opening, the draft-position
// subsection reworded, the roadmap's Suzuki sentence, the goaltender sentence cut from the sample paragraph); his raw-pattern paragraph
// with its placeholders filled from prospect_production_pattern.py and Figure 3 (D+2 skaters by production quartile and round group);
// Table 2 before the paragraph on how production is measured (his order); Bacon (2026a) out of the References (no longer cited).
// v1.26 (2026-12-17): his saved edits to v1.25 (commit 8d9ea8f) carried in (the example paragraph folded into the roadmap's
// end; Section 1's opening reordered; the discount sentence shortened), "therefore a prospects" fixed; his comment: scoring
// outside the NHL, Elite Prospects, NHLe and their figure move from Section 1 to the production subsection, where production
// is introduced (the known-player paragraph's one new point joins "Higher production is expected..."); Section 1's sample
// paragraph no longer names NHLe before it is defined; figures renumbered in order (arrival 1, NHLe 2).
// v1.34 (2026-12-23): six paragraphs from his saved copy of 2026-12-21 carried in, as he has them.
//
// Run:  NODE_PATH=<folder with docx> node 25_TESTS/prospect_doc.js   (DOC_OUT=<file> to write elsewhere; LINT_OUT=<file.md>)

const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, WidthType, AlignmentType, HeadingLevel,
  BorderStyle, ShadingType, Footer, PageNumber, Math: OMath, MathRun, MathSuperScript, MathSubScript,
  MathFraction, MathSum, MathRoundBrackets,
} = require("docx");

// v1.37 (2026-12-28): Section 2 on Karl's comments, signed off by Thomas (numbered betas, equations before their tables, table notes in
// sentences, the intercept test from prospect_intercept_check.py), and his edit to the opening.
// v1.36 (2026-12-27): the introduction and Section 1 on Karl's comments, signed off by Thomas; D, not D0, for the draft season.
// v1.35 (2026-12-23): the corrected model's figures (2012-13 on its 48-game schedule); no wording changed.
const VERSION = "prospect_doc.js v1.37";
const ROOT = path.resolve(__dirname, "..");
const FIG = path.join(ROOT, "30_OUTPUT", "model_doc");
const N = JSON.parse(fs.readFileSync(path.join(FIG, "numbers.json"), "utf8"));
// v1.18: the leagues and NHLe factors behind the NHLe figure (prospect_doc_figures.py, which also drew fig_nhle.png)
const NPF = JSON.parse(fs.readFileSync(path.join(ROOT, "30_OUTPUT", "prospect_doc", "numbers.json"), "utf8"));
if (!String(NPF.script).startsWith("prospect_doc_figures.py v4.")) throw new Error(`prospect figures from ${NPF.script}`);
const LG = (lg) => NPF.leagues.find((r) => r.league === lg);
if (!/^model_doc_figures\.py v4\.([5-9]|\d\d)/.test(String(N.script))) throw new Error(`model_doc numbers from ${N.script}`);
const OUTFILE = process.env.DOC_OUT || path.join(ROOT, "40_DOCS", "Valuing Prospects.docx");
const TEXT = [];
// the thesis hook (thesis_doc.js v1.0): when the combined thesis draft requires this file it first sets
// global.XNPV_THESIS, which renumbers each string for its chapter and sets each heading's level and number. Unset (this
// file run on its own, or required by companion_doc.js), every string and heading is exactly as before.
const TH = global.XNPV_THESIS || null;
const XT = (s) => (TH ? TH.text(s) : s);
const HL = (lvl, text) => (TH ? TH.heading(lvl, text) : { level: lvl === 1 ? HeadingLevel.HEADING_1 : HeadingLevel.HEADING_2, text });

// ---- formatting helpers (as model_doc.js v5.0) ---------------------------------------------------------------------------
const FONT = "Calibri";
const fx = (x, d) => Number(x).toFixed(d);
const f0 = (x) => fx(x, 0), f1 = (x) => fx(x, 1), f2 = (x) => fx(x, 2), f3 = (x) => fx(x, 3), f4 = (x) => fx(x, 4);
const comma = (x) => Number(x).toLocaleString("en-US");
const shareOf = (x, capM, d = 2) => `${x < 0 ? "-" : ""}${fx(Math.abs(100 * x / capM), d)}%`;
// a p-value that rounds to 0.050 is printed to four decimals, so the reader sees its side of the 5% line (2026-12-23)
const near5 = (p) => p >= 0.0495 && p < 0.0505 + 1e-9;
const pfmt = (p) => (p === null || p === undefined || Number.isNaN(p) ? "–" : (p < 0.001 ? "<0.001" : near5(p) ? f4(p) : f3(p)));
const pq = (p) => (p < 0.0005 ? "p < 0.001" : `p = ${p < 0.01 ? f4(p) : f3(p)}`);
const pr = (p) => (p < 0.0005 ? "<0.001" : (p < 0.01 ? f4(p) : f3(p)));
const z = (x, d) => (Math.abs(x) < 0.5 * 10 ** -d ? (0).toFixed(d) : Number(x).toFixed(d));
const pct = (x, d = 1) => `${fx(100 * x, d)}%`;
const cc = (t, d = 3, scale = 1) => (t ? `${z(t.b * scale, d)} (${t.se === null || Math.abs(t.se) < 1e-12 ? "–" : fx(t.se * scale, d)})\n[${t.se === null || Math.abs(t.se) < 1e-12 ? "–" : pfmt(t.p)}]` : "");
const listAnd = (xs) => (xs.length < 3 ? xs.join(" and ") : `${xs.slice(0, -1).join(", ")}, and ${xs[xs.length - 1]}`);

function runs(text, base = {}) {
  text = XT(text);
  const out = [];
  const re = /(\*\*[^*]+\*\*|(?<![A-Za-z0-9])\*[^*\s][^*]*\*|_\{[^}]+\}|\^\{[^}]+\})/g;
  let last = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...base }));
    const t = m[0];
    if (t.startsWith("_{") || t.startsWith("^{")) out.push(new TextRun({ text: t.slice(2, -1), font: FONT, ...base, [t[0] === "_" ? "subScript" : "superScript"]: true }));
    else out.push(new TextRun({ text: t.replace(/\*/g, ""), font: FONT, ...base, bold: t.startsWith("**") || base.bold, italics: !t.startsWith("**") }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), font: FONT, ...base }));
  return out;
}
const P = (text) => { TEXT.push(text); return new Paragraph({ children: runs(text), spacing: { before: 60, after: 120, line: 276 } }); };
const H1 = (text) => { const h = HL(1, text); TEXT.push(`## ${h.text}`); const p = new Paragraph({ heading: h.level, keepNext: true, children: [new TextRun({ text: h.text, font: FONT })], spacing: { before: 280, after: 120 } }); p.__h1 = text; return p; };
const H2 = (text) => { const h = HL(2, text); TEXT.push(`### ${h.text}`); return new Paragraph({ heading: h.level, keepNext: true, children: [new TextRun({ text: h.text, font: FONT })], spacing: { before: 200, after: 80 } }); };
const CAPTION_ = (text) => { TEXT.push(text); return new Paragraph({ spacing: { before: 40, after: 220 }, children: runs(text, { size: 18, color: "52514E" }) }); };
const TITLE = (text) => new Paragraph({ spacing: { before: 180, after: 60 }, keepNext: true, children: runs(text, { size: 20, bold: true }) });
const BULLET = (text) => { TEXT.push(`- ${text}`); return new Paragraph({ numbering: { reference: "bullets", level: 0 }, children: runs(text), spacing: { before: 20, after: 60, line: 276 } }); };

function mathKids(pieces) {
  const L = (x) => (Array.isArray(x) && !["_", "^", "/", "sum", "()"].includes(x[0]) ? x : [x]);
  return pieces.map((x) => {
    if (!Array.isArray(x)) return new MathRun(x);
    if (x[0] === "^") return new MathSuperScript({ children: mathKids(L(x[1])), superScript: mathKids(L(x[2])) });
    if (x[0] === "_") return new MathSubScript({ children: mathKids(L(x[1])), subScript: mathKids(L(x[2])) });
    if (x[0] === "/") return new MathFraction({ numerator: mathKids(x[1]), denominator: mathKids(x[2]) });
    if (x[0] === "sum") return new MathSum({ children: mathKids(x[2]), subScript: mathKids(L(x[1])) });
    if (x[0] === "()") return new MathRoundBrackets({ children: mathKids(x[1]) });
    throw new Error(`EQ piece ${x[0]}`);
  });
}
function mathText(pieces) {
  const L = (x) => (Array.isArray(x) && !["_", "^", "/", "sum", "()"].includes(x[0]) ? x : [x]);
  return pieces.map((x) => {
    if (!Array.isArray(x)) return x;
    if (x[0] === "^") return `${mathText(L(x[1]))}^${mathText(L(x[2]))}`;
    if (x[0] === "_") return `${mathText(L(x[1]))}_${mathText(L(x[2]))}`;
    if (x[0] === "/") return `(${mathText(x[1])}) / (${mathText(x[2])})`;
    if (x[0] === "sum") return `Σ_${mathText(L(x[1]))} ${mathText(x[2])}`;
    return `(${mathText(x[1])})`;
  }).join("");
}
function EQ(pieces) {
  TEXT.push(mathText(pieces));
  return new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 100, after: 140 }, children: [new OMath({ children: mathKids(pieces) })] });
}
const SUB = (b, i) => ["_", b, i];
const DISC = (i) => [["^", "1.03", i]];

// tables and figures numbered from one list each
const TABS = ["pstar", "prod", "age", "def", "adopted", "suzuki", "trade"];   // v1.32: Table 8 cut (Thomas)
const APPX = { fade: "A1", goalie: "A2", undrafted: "A3", prodAll: "A4", ageAll: "A5", defAll: "A6" };   // v1.23: the panels moved here   // v1.22: the build-up table cut (Tables 2-5 show each regression); A2 and A3 for Section 3   // v1.14: the decline shapes moved here from Section 2
const FIGS = ["arrival", "nhle", "pattern", "trade"];   // v1.29: the adopted model's curve cut (Thomas: the Suzuki section shows it)   // v1.27: the raw production pattern (Thomas)   // v1.26: the NHLe figure moves to production (Thomas)   // v1.18: the NHLe figure (Thomas)   // v1.14: the figure of the rejected decline shapes cut
const tn = (k) => { if (APPX[k]) return APPX[k]; const i = TABS.indexOf(k); if (i < 0) throw new Error(`table ${k}`); return String(i + 1); };
const T = (k) => `Table ${tn(k)}`;
const F = (k) => { const i = FIGS.indexOf(k); if (i < 0) throw new Error(`figure ${k}`); return `Figure ${i + 1}`; };
const TT = (k, title) => tag(TITLE(`${T(k)}. ${title}`), "start");
function FIGURE_(key, file, title, caption, width = 600) {
  const b = fs.readFileSync(path.join(FIG, file));
  const w = b.readUInt32BE(16), h = b.readUInt32BE(20);
  return [TITLE(`${F(key)}. ${title}`), new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true,
    children: [new ImageRun({ type: "png", data: b, transformation: { width, height: Math.round(width * h / w) } })] }), CAPTION(caption)];
}
const border = { style: BorderStyle.SINGLE, size: 4, color: "C9C8C3" };
const borders = { top: border, bottom: border, left: border, right: border };
function TABLE_(header, rows, widths, numeric = [], bold = new Set(), size = 17, keep = true) {
  const tot = widths.reduce((a, b) => a + b, 0);
  if (tot > 9660) throw new Error(`table too wide: ${tot}`);
  rows.forEach((r) => { if (typeof r !== "string" && r.length !== header.length) throw new Error(`row of ${r.length} cells under ${header.length} headers: ${r[0]}`); });   // v1.22: a string row spans the table
  const cell = (text, i, j, head, kp) => new TableCell({
    borders, width: { size: widths[i], type: WidthType.DXA },
    shading: head ? { fill: "EFEEEA", type: ShadingType.CLEAR, color: "auto" } : undefined,
    margins: { top: 40, bottom: 40, left: 70, right: 70 },
    children: String(text).split("\n").map((line) => new Paragraph({ keepNext: kp,
      alignment: numeric.includes(i) ? AlignmentType.RIGHT : AlignmentType.LEFT,
      children: runs(line, { size, bold: !!head || bold.has(`${j},${i}`) }) })),
  });
  return new Table({ width: { size: tot, type: WidthType.DXA }, columnWidths: widths,
    rows: [new TableRow({ tableHeader: true, children: header.map((t, i) => cell(t, i, -1, true, true)) }),
      ...rows.map((r, j) => new TableRow({ cantSplit: true, children: typeof r === "string"
        ? [new TableCell({ borders, columnSpan: header.length, width: { size: tot, type: WidthType.DXA }, margins: { top: 60, bottom: 40, left: 70, right: 70 },
            children: [new Paragraph({ keepNext: true, children: runs(r, { size }) })] })]
        : r.map((t, i) => cell(t, i, j, false, keep && j < rows.length - 1)) }))] });
}
// the lowest number in each listed column, at the precision shown; each tie bold
function bestKeys(rows, cols, dp = 4) {
  const keys = new Set();
  cols.forEach((c) => {
    const vals = rows.map((r) => { const v = parseFloat(String(r[c]).replace(/[^0-9.-]/g, "")); return Number.isFinite(v) ? Number(v.toFixed(dp)) : null; });
    const ok = vals.filter((v) => v !== null);
    if (!ok.length) return;
    const best = Math.min(...ok);
    vals.forEach((v, j) => { if (v === best) keys.add(`${j},${c}`); });
  });
  return keys;
}

// ---- numbers -------------------------------------------------------------------------------------------------------------
function erf(x) { const s = Math.sign(x); x = Math.abs(x); const t = 1 / (1 + 0.3275911 * x);
  return s * (1 - t * Math.exp(-x * x) * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429))))); }
const p2 = (b, se) => 2 * (1 - 0.5 * (1 + erf(Math.abs(b / se) / Math.SQRT2)));   // two-sided normal p
function bestHigh(rows, col, dp = 4) {   // the highest number in a column, at the precision shown; each tie bold
  const vals = rows.map((r) => { const v = parseFloat(String(r[col])); return Number.isFinite(v) ? Number(v.toFixed(dp)) : null; });
  const best = Math.max(...vals.filter((v) => v !== null));
  return new Set(vals.map((v, j) => (v === best ? `${j},${col}` : null)).filter(Boolean));
}
const H = N.heavy;
const CAP = H.cap, CAP25 = CAP["2025"], CAP18 = CAP["2018"], CAP25M = CAP25 / 1e6;
const M = (x) => x / 1e6;
const money = (x) => shareOf(x, CAP25M);                 // x in $M at the 2025-26 cap
const mil = (x) => `${shareOf(x, CAP25M)} of the salary cap`;   // v1.6: "salary cap", as Valuing Draft Picks
const K25 = 100 / CAP25M;                                 // $M at the 2025-26 cap -> percent of it
const PK = N.picks, PS = PK.p_star;
const PR = N.prospects, TRD = N.trade;
const PD = PR.doc, PM = PD.models, PTS = PD.tests, PMT = PD.model_traded, PC = PD.coefs, PW = PD.worked;
const pdr = (nm) => PMT[nm].drafted;
const SEAS = { "0": "D+1", "1": "D+2", "2": "D+3", "3": "D+4", "4+": "D+5 and later" };
const G5 = ["0", "1", "2", "3", "4+"];
const ARR = PR.arrival;
const cumA = (grp, upto) => { let s = 0; for (let i = 1; i <= upto; i++) s += (ARR[grp][`D+${i}`] || { share_of_all: 0 }).share_of_all; return 100 * s; };
const everA = (grp) => 100 * (1 - ARR[grp].never.share_of_all);
const FS = Object.fromEntries(PR.fade.scores.map((r) => [r.rule, r]));
const FC = PR.fade.curves;
if (PW.name !== "Nick Suzuki" || Math.abs(PW.value - PR.suzuki.value) > 1e-9) throw new Error("the worked prospect is not Suzuki at this trade");
// v1.22 (Thomas: Tables 2-4 in Table 5's style, one panel per regression): each season's coefficients for every
// regression, from prospect_table_coefs.py, guarded against the coefficients stored with the document's numbers
const TC_PREVIEW = !!process.env.TABLE_COEFS_PREVIEW;
const TC_PATH = path.join(ROOT, "30_OUTPUT", "prospect_doc", TC_PREVIEW ? "table_coefs_preview.json" : "table_coefs.json");
if (!fs.existsSync(TC_PATH)) throw new Error(`${TC_PATH} is missing: run python 25_TESTS/prospect_table_coefs.py where numbers.json was built (the laptop) and copy it here`);
const TC = JSON.parse(fs.readFileSync(TC_PATH, "utf8"));
if (!/^prospect_table_coefs\.py v1\./.test(TC.script)) throw new Error(`table_coefs from ${TC.script}`);
if (TC.guard !== "strict" && !(TC_PREVIEW && process.env.DOC_OUT)) throw new Error("table_coefs is a preview (another machine's outputs): build it only with DOC_OUT");
if (TC.rows !== PR.rows) throw new Error(`table_coefs on ${TC.rows} prospect-seasons, the document on ${PR.rows}`);
if (TC.guard === "strict") Object.entries(PC).forEach(([nm, tab]) => { if (TC.models[nm]) Object.entries(tab).forEach(([g, terms]) => Object.entries(terms).forEach(([k, v]) => {
  if (Math.abs(TC.models[nm].coefs[g][k].b - v.b) > 1e-9 || Math.abs(TC.models[nm].coefs[g][k].se - v.se) > 1e-9) throw new Error(`table_coefs ${nm} ${g} ${k} differs from numbers.json`); })); });
const PTERMS = [["S", "Star probability (β_{1})", 3], ["P", "Production (β_{2})", 3], ["Q", "Production squared (β_{3})", 4], ["F", "Age − 18, a flat penalty", 3],
  ["A", "Production × (age − 18) (β_{4})", 3], ["D", "Defenceman × production (β_{5})", 3], ["DQ", "Defenceman × production squared", 4]];
function PANELS(spec) {   // one Table 5-style block per regression: its title and test, its terms by season, its R-squared
  const rows = [];
  spec.forEach(([lab, nm, t]) => {
    const m = TC.models[nm];
    if (!m) throw new Error(`no coefficients for ${nm}`);
    rows.push(`**${lab}**${t === "-" ? "" : `. Test of the added terms, ${t}`}`);
    PTERMS.forEach(([k, l, d]) => { if (G5.some((g) => m.coefs[g][k])) rows.push([l, ...G5.map((g) => cc(m.coefs[g][k], d, K25))]); });
    rows.push([`R-squared (${f4(m.r2)} over all seasons)`, ...G5.map((g) => f3(m.season_r2[g]))]);
  });
  return TABLE(["Term", ...G5.map((g) => SEAS[g])], rows, [2440, 1440, 1440, 1440, 1440, 1440], [1, 2, 3, 4, 5], new Set(), 15, false);   // v1.23: 7.5 pt in the appendix
}
const D2SYM = { S: "Star probability (β_{1})", P: "Production (β_{2})", Q: "Production squared (β_{3})", F: "Age − 18", A: "Production × (age − 18) (β_{4})", D: "Defenceman × production (β_{5})", DQ: "Defenceman × production squared" };
function D2TABLE(spec, tests) {   // v1.23 (Thomas): tables in the text show each regression's D+2 season; Appendix A has every season
  // v1.31: tests[i] is row i's test across all seasons together (the Wald test the text quotes), "–" where nothing is added
  if (tests.length !== spec.length) throw new Error("one test cell per row");
  const used = PTERMS.filter(([k]) => spec.some(([, nm]) => TC.models[nm].coefs["1"][k]));
  const rows = spec.map(([lab, nm], i) => { const m = TC.models[nm]; return [lab, ...used.map(([k, , d]) => cc(m.coefs["1"][k], d, K25)), f3(m.season_r2["1"]), tests[i]]; });
  const TW = 950, RW = 760, w = Math.min(1250, Math.floor((9600 - TW - RW - 1250) / used.length)), lw = 9600 - used.length * w - RW - TW;
  return TABLE(["Regression", ...used.map(([k]) => D2SYM[k]), "R-squared, D+2", "Test, all seasons (p)"], rows, [lw, ...used.map(() => w), RW, TW],
    [...used.map((_, i) => i + 1), used.length + 1, used.length + 2], new Set(), 15, spec.length <= 3);   // v1.31: three rows or fewer kept on one page; longer may break, header repeated
}
const VS = (ref, p) => `vs ${ref}\n${pr(p)}`;
// v1.27: the raw production pattern (Figure 3), from prospect_production_pattern.py, run where numbers.json was built
const PP_PREVIEW = !!process.env.TABLE_COEFS_PREVIEW;
const PP_PATH = path.join(ROOT, "30_OUTPUT", "prospect_doc", PP_PREVIEW ? "production_pattern_preview.json" : "production_pattern.json");
if (!fs.existsSync(PP_PATH)) throw new Error(`${PP_PATH} is missing: run python 25_TESTS/prospect_production_pattern.py on the laptop and copy it here`);
const PP = JSON.parse(fs.readFileSync(PP_PATH, "utf8")), PPQ = PP.quartiles, PPR = PP.by_round;
if (!/^prospect_production_pattern\.py v1\./.test(PP.script)) throw new Error(`production_pattern from ${PP.script}`);
if (PP.guard !== "strict" && !(PP_PREVIEW && process.env.DOC_OUT)) throw new Error("production_pattern is a preview: build it only with DOC_OUT");
if (PP.n_d2 !== TC.models.slot.rows["1"]) throw new Error(`production_pattern on ${PP.n_d2} D+2 rows, the tables on ${TC.models.slot.rows["1"]}`);
for (const [rg, q] of Object.entries(PPR)) { const v = ["Bottom", "Second", "Third", "Top"].map((k) => q[k].reached_pct);   // 'rises with each quartile'
  if (!v.every((x, i) => i === 0 || x > v[i - 1])) throw new Error(`the share reaching the NHL does not rise with each quartile in ${rg}`); }
const D2_NOTE = () => `The dependent variable is remaining NPV, in percent of the salary cap. Each row is one regression on all ${comma(PR.rows)} prospect-seasons of the skaters drafted from 2007 to 2017, with separate coefficients for each season group and no intercept. The table shows the coefficients for D+2, which has ${comma(TC.models.slot.rows["1"])} prospect-seasons. Each cell gives the coefficient, its standard error clustered by player in parentheses, and its two-sided p-value in brackets. The R-squared is for D+2 and is measured from zero, since the regressions have no intercept. The final column gives the p-value of a Wald test that the terms by which the regression differs from the one named are zero in all seasons together. A blank cell means that the term is not in the regression, and a dash marks a regression that is not tested. ${T("prodAll")} gives every season of each regression, with draft position excluded from D+4 on in regression (4).`;
const PANEL_NOTE = `Each panel is one regression on the same ${comma(PR.rows)} prospect-seasons of the skaters drafted from 2007 to 2017, with separate coefficients for each season group and no intercept. The dependent variable is remaining NPV, in percent of the salary cap. Each cell gives the coefficient, its standard error clustered by player in parentheses, and its two-sided p-value in brackets. A blank cell means that the term is not in that season's regression. R-squared is measured from zero, within each season group and over all seasons. The test beside each regression's name is a Wald test, with standard errors clustered by player. It tests that the terms by which the regression differs from the one named are zero in every season in which they appear.`;

// the companion hook (vv1.3): each table and figure is tagged as it is made; add() collects a titled table or figure
// with its caption, for companion_doc.js ("Figures and Regression Results")
const tag = (x, t) => { x.__cap = t; return x; };
const CAPTION = (text) => tag(CAPTION_(text), "body");
const FIGURE = (...a) => { const r = FIGURE_(...a); tag(r[0], "start"); r.slice(1).forEach((x) => tag(x, "body")); return r; };
const TABLE = (...a) => tag(TABLE_(...a), "body");
const COMPANION = [];
let capOn = false;
const kids = [];
const add = (...xs) => xs.flat().forEach((x) => {
  kids.push(x);
  if (x && x.__cap === "start") capOn = true;
  else if (!(x && x.__cap === "body")) capOn = false;
  if (capOn) COMPANION.push(x);
});
add(tag(new Paragraph({ spacing: { after: 40 }, children: [new TextRun({ text: "Valuing Prospects", bold: true, size: 40, font: FONT })] }), "title"));

// =====================================================================================================================
// OPENING AND DATA
// =====================================================================================================================
add(P("After players and draft picks, prospects are the final asset class to value. A prospect is a player whose NHL rights a club holds but who has not yet established himself in the NHL. Until he does, he usually plays in junior, college, European, or minor-league hockey. His performance there may help the club he plays for, but it is of no direct value to the NHL club that holds his rights. Prospects are valuable to that club because they may become NHL players, and a club that trades a prospect gives up that potential before he has shown whether he will reach the league. A prospect's value must, therefore, be inferred from what earlier prospects with similar traits went on to deliver."));
add(P("Draft picks and prospects are both claims on future NHL players, but a draft pick traded before its draft is valued only on its draft position, whereas a prospect is a known player. How many seasons have passed since his draft, how old he is, and how he has performed outside the NHL all add information beyond his draft position. Each of these changes from season to season, so a prospect's value changes as he develops."));
add(P("As with players and draft picks, a prospect is valued as his expected net present value (xNPV), stated as a share of the salary cap. A prospect's value is calculated in three steps. First (Section 1), each drafted player's remaining net present value (NPV) is calculated for every season in which he was a prospect. Only the seasons still to come are counted because those are what a club acquires in a trade. Second (Section 2), to determine what each of his traits predicts, that remaining NPV is regressed on his draft position, his production outside the NHL, his age, and his position. Separate coefficients are estimated for each season since the draft because draft position becomes a weaker predictor as seasons pass. A prospect's xNPV is the remaining NPV the regression predicts for him. Third (Section 3), goaltenders, whose performance scoring does not measure, and undrafted players, who have no draft position, are valued."));
add(P("The adopted regression is then worked through for one prospect, Nick Suzuki (Section 4), drafted 13th overall by the Vegas Golden Knights (NHL, 2026) and traded to Montreal in September 2018 with Tomas Tatar and a 2019 second-round draft pick for Max Pacioretty (CapFriendly, 2024). Finally, all assets of that trade are added on one scale (Section 5). Suzuki was traded in his D+2 season, the second season after his draft, so when a table compares regressions, it shows their D+2 results. Appendix A gives regression results for every season."));

// =====================================================================================================================
// 1. REMAINING NPV (the flow chart's first box)
// =====================================================================================================================
add(H1("1. Remaining NPV"));
add(P("As with a draft pick, a club controls a prospect's rights only for the period the CBA sets, until he can become an unrestricted free agent (NHL and NHLPA, 2013; CBA Section 10.1). When a club acquires a prospect, it acquires his rights for the seasons of club control he has left, and with them whatever he goes on to deliver in those seasons. Unlike a draft pick traded before its draft, which has all of its seasons of control ahead of it, a prospect is already part of the way through that period. How much of that period is left differs from one prospect to the next; therefore, a prospect's value depends on that remaining stretch of control."));
add(P("The outcome to be predicted is a prospect's remaining NPV, the net present value he will deliver from a given season to the end of club control. For the drafted players the model is estimated on, nearly all of those seasons have been played, so their remaining NPV is calculated from the performance they delivered. It is measured for each drafted player in each season in which he was a prospect:"));
add(EQ([SUB("remaining NPV", "it"), " = ", ["sum", "s ≥ t", [["/", [["()", [SUB("V", "s"), " - ", SUB("C", "s")]]], [SUB("cap", "s")]]]]]));
add(P("Here t is the valuation season, V_{s} and C_{s} are season s's market value and cost in that season's dollars, calculated as for a drafted player in Valuing Draft Picks, and cap_{s} is that season's salary cap. As with draft picks, dividing each season by its own salary cap states the season as a share of the salary cap, and it discounts the season at the rate the salary cap grew. Seasons are named from the draft: D is the season of the player’s draft, D+1 the season starting after it, and so on."));
add(P(`The model is estimated on the ${comma(PK.n)} players drafted from 2007 to 2017 that the draft pick model uses, the drafts whose club control is observed almost in full. Each player is observed in every season from D+1 on in which he was still a prospect and his club still controlled his rights, totalling ${comma(FS.separate.rows)} prospect-seasons. A drafted player is valued as a prospect until he has an NHL season of 10 or more games in the three seasons before the valuation season, or, for a goaltender, an NHL game in the six seasons before it. Those are the seasons the player model's forecasts are built from, so each drafted or NHL-contracted player is valued by exactly one model at a given valuation date.`));
const TR_ = PR.traded;

// =====================================================================================================================
// 2. THE PROSPECT MODEL (the flow chart's second box): draft position, production, age, defencemen, the adopted model
// =====================================================================================================================
add(H1("2. The Prospect Model"));
add(P("With each drafted player's remaining NPV recorded in every season he was a prospect, the next step in creating the prospect valuation model is to find what other information about that prospect predicts his remaining NPV. This section examines the four variables used to predict remaining NPV: draft position, non-NHL production, age, and position."));
add(H2("Draft position and how its value fades"));
const A10 = "picks 1-10", A37 = "rounds 3-7", AALL = "all drafted players";
add(P("The first variable examined is draft position. Because a prospect's outlook changes as seasons pass without an NHL appearance, the effect of draft position may not remain constant over time. The regression must, therefore, determine how informative draft position remains in each season after the draft."));
add(P(`${F("arrival")} illustrates why the predictive power of draft position is expected to decline over time. Of the ${comma(PK.n)} drafted players, ${f1(everA(AALL))}% played an NHL season of 10 or more games (for a goaltender, an NHL game) before their club's control ended (NHL, 2026). Among the 110 players selected in the first ten draft positions, however, ${f1(cumA(A10, 3))}% had reached the NHL by their D+3 season. A player selected in the top ten who remains a prospect in D+4 is, therefore, an outlier. Because most successful top-ten selections have already graduated by that point, draft position is expected to become a weaker predictor of remaining NPV in later seasons.`));
add(FIGURE("arrival", "fig_arrival.png", "When drafted players reach the NHL",
  "Drafted players of 2007 to 2017. Each line is the share of a draft group's players who had reached the NHL by each season.", 470));   // v1.15: back before the regression paragraph (Thomas's edit)
add(P(`Each prospect's remaining NPV is regressed on the star probability of his draft position, as in the draft pick model, with a separate coefficient for each season group:`));
add(EQ([SUB("remaining NPV", "it"), " = ", ["sum", "n", [SUB("β", "1n"), SUB("I", "nt"), SUB("S", "i")]], " + ", SUB("ε", "it")]));
add(P(`S_{i} is the star probability of player i's draft position. It is the probability that a player selected there becomes a star, a player among the league's best by career wins above replacement (WAR) per 82 games (Bacon, 2026b). I_{nt} is a set of five dummy variables, one for each season group n: D+1 through D+5 or later. Exactly one of the five equals 1 in each prospect-season. Interacting the set with S_{i} gives the star probability a separate, estimated coefficient β_{1n} in each season group, so no group is left out as a base. This coefficient is the star value for that group, the remaining NPV of a prospect whose star probability is 100%. The regression has no intercept because draft position is assumed to matter only through the chance of becoming a star. A star probability of zero, therefore, gives a fitted remaining NPV of zero. The regression is estimated by ordinary least squares, with standard errors clustered by player, because the same player appears in several seasons.`));
const S_ = PR.star;
add(TT("pstar", "The star value for a player still a prospect, by season"));
add(TABLE(["Season", "Prospect-seasons", "Star value (s.e.)", "p-value", "1st overall", "13th overall", "32nd overall"],
  G5.map((g) => [SEAS[g], comma(S_[g].rows), `${money(S_[g].b)} (${f2(S_[g].se * K25)})`, pfmt(p2(S_[g].b, S_[g].se)), money(S_[g].b * PS["1"]), money(S_[g].b * PS["13"]), money(S_[g].b * PS["32"])]),
  [2000, 1600, 1600, 900, 1100, 1100, 1100], [1, 2, 3, 4, 5, 6]));
add(CAPTION(`The estimates are obtained from one regression on the players drafted from 2007 to 2017, in every season in which they were still prospects within club control. The star value is the coefficient on star probability in that season group, in percent of the salary cap, with its standard error in parentheses. Standard errors are clustered by player because one player appears in several seasons. Each p-value is two-sided and tests that the star value is zero. The last three columns give the xNPV at the 1st, 13th, and 32nd overall draft positions, which is the star value multiplied by the star probability of that draft position.`));
add(P(`The regression results show a prospect keeps most of his draft position's value through D+3 before it begins to decline sharply (${T("pstar")}). By D+4, the prospects left are mostly players selected in later rounds and top-ten selections who did not develop, and among them draft position is a much weaker indicator of who will succeed.`));
const SV5 = (k) => FC[k][4] * K25, BZ = (k) => FS[`traded total: ${k}`].below_zero;   // v1.32: Table A1's figures in the text
if (!(PD.fade_wald_one.p < 0.05 && PD.fade_wald_steps.p > 0.05 && PD.fade_wald_ratio.p > 0.05)) throw new Error("Table A1's tests no longer split as the text says");
if (![SV5("straight line"), SV5("same percentage")].every((v) => v / SV5("separate") > 2.5 && v / SV5("separate") < 3.5) || BZ("same percentage") !== 0) throw new Error("the D+5 star values are no longer about three times the separate value");
add(P(`Three simpler shapes to model this decline were tested and not adopted (${T("fade")}): one value for all seasons, a straight-line decline, and the same percentage decline each season. One value for all seasons is rejected at the 5% level (${pq(PD.fade_wald_one.p)}). The straight-line and percentage declines are not (p = ${f3(PD.fade_wald_steps.p)} and p = ${f3(PD.fade_wald_ratio.p)}), but each raises the D+5 star value to about three times the ${f2(SV5("separate"))}% estimated directly (${f2(SV5("straight line"))}% and ${f2(SV5("same percentage"))}%). On draft position alone, the straight-line decline also values ${BZ("straight line")} of the ${PR.traded.drafted} traded drafted prospects below zero. A separate value for each season is retained because it imposes no shape on the decline, and its estimates hold through D+3 and then decline, which matches when top-ten draft selections reach the NHL.`));
if (!(FS["straight line"].rmse_M > FS.separate.rmse_M && FS["same percentage"].rmse_M > FS.separate.rmse_M)) throw new Error("an alternative has the lower out-of-sample RMSE");

// =====================================================================================================================
// 3. PRODUCTION
// =====================================================================================================================
add(H2("Production"));
add(P("With the fading effect of draft position established, the next variable examined is non-NHL production. While draft position is fixed on draft day, a prospect continues to develop after he is selected. Players selected at the same draft position follow different trajectories, and late-round selections who break out after the draft may outperform earlier selections who stall. Post-draft scoring outside the NHL captures that development, so higher production is expected to raise a prospect's remaining NPV."));
add(P(`That scoring information is obtained from Elite Prospects (2026), a public database of player statistics across junior, college, and professional leagues worldwide. Because scoring rates vary by league, each non-NHL league’s scoring must be converted to NHL terms. That translation uses the NHL equivalency (NHLe) factors of Bacon (2026b). A league's NHLe factor is the number of NHL points that one point in that league and season is worth, recalculated each year. ${F("nhle")} shows the factors for the ten leagues in which the most 2007-2017 draftees played their draft season.`));
add(FIGURE("nhle", "../prospect_doc/fig_nhle.png", "NHLe factors over time for the leagues most draftees came from",
  "Bacon's NHLe factor for each league and season (NHL points per point scored in the league). Leagues are the ten in which the most 2007-2017 draftees played their draft season, by games played; the count of draftees is in the legend. The Ontario Hockey League (OHL) is drawn thicker.", 520));
// v1.27: the raw pattern before the regression (Thomas's paragraph, his placeholders filled from
// prospect_production_pattern.py; the 'generating' clause split, since the mean is the whole quartile's, not only theirs who reached)
add(P(`Each prospect's production is measured as his NHLe points per 82 games over his prior three seasons, weighted as the player model does (50/30/20, minimum 10 games). On this measure, the data confirm that higher non-NHL production is associated with stronger NHL outcomes (${F("pattern")}). Among D+2 skaters with a production record, ${f1(PPQ.Top.reached_pct)}% of those in the top quartile of NHLe production reached the NHL, compared with ${f1(PPQ.Bottom.reached_pct)}% of those in the bottom quartile. The top quartile's average remaining NPV was ${f2(PPQ.Top.rem_pct_cap)}% of the salary cap, compared with ${f2(PPQ.Bottom.rem_pct_cap)}% for the bottom quartile. Within each round group, the share reaching the NHL rises with each production quartile.`));
add(FIGURE("pattern", "../prospect_doc/fig_production_pattern.png", "Reaching the NHL and remaining NPV by production quartile, D+2 skaters",
  `Data. The ${comma(PP.n_record)} of ${comma(PP.n_d2)} D+2 skater prospects with a production record, grouped by quartile of production (NHLe points per 82 games, weighted 50/30/20 over the three seasons before D+2). Left: the share who reached the NHL, with a season of 10 or more NHL games before club control ended. Right: mean remaining NPV, in percent of the salary cap. One line per draft round group; the dashed line is all rounds together. Vertical bars are 95% confidence intervals. They are wide for the round 1 bottom quartile because it holds only ${PPR["Round 1"].Bottom.n} prospects.`, 560));
const PROW = [["(1) Draft position alone", "slot", "-"], ["(2) Linear production alone", "lin_alone", "-"],
  ["(3) Draft position + linear production", "slot_lin", `vs (1): ${pr(PTS.lin_vs_slot.p)}`],
  ["(4) Draft position + linear and squared production", "slot_linsq", `vs (3): ${pr(PTS.sq_given_lin.p)}`],
  ["(4), draft position excluded from D+4 on (adopted)", "s2", `vs (4), without draft position in D+4 and later: ${pr(PTS.slot_late.p)}`],
  ["(5) Draft position + production squared alone", "s2_sq_alone", `vs (4), without linear production: ${pr(PTS.lin_s2.p)}`]];
const MROW = (rows) => rows.map(([lab, nm, t]) => [lab, f4(PM[nm].r2), t, money(pdr(nm))]);
const MHD = (first) => [first, "R-squared", "Test of the added terms (p)", `${PR.traded.drafted} traded drafted prospects`];
add(P(`With this positive relationship established in the raw data, weighted NHLe production is introduced to the regression one term at a time (${T("prod")}). Only seasons of 10 or more games are counted, because a scoring rate over a few games is too noisy to measure a player's ability. A prospect with no counted season of 10 or more games is assigned a production level of zero, so he is valued on his draft position alone. Because goaltenders are valued on draft position alone, the regressions from here on use the ${comma(PR.rows)} prospect-seasons of the ${comma(PR.players)} drafted skaters.`));
add(P(`With linear and squared production added to draft position, the regression becomes:`));
add(EQ([SUB("remaining NPV", "it"), " = ", ["sum", "n", [SUB("I", "nt"), ["()", [SUB("β", "1n"), SUB("S", "i"), " + ", SUB("β", "2n"), SUB("P", "it"), " + ", SUB("β", "3n"), ["^", SUB("P", "it"), "2"]]]]], " + ", SUB("ε", "it")]));
add(P(`Here P_{it} is his production level in NHLe points per 82 games in season t. β_{1n} is the star value for season group n, now estimated with production held constant. β_{2n} and β_{3n} are the coefficients on production and its square. The other regressions in ${T("prod")} each leave out one or more of these terms.`));
add(TT("prod", "Regressions of remaining NPV on draft position and production"));
add(D2TABLE([PROW[0], PROW[1], PROW[2], ["(4) Draft position + linear and squared production (adopted)", "slot_linsq"], PROW[5]],
  ["–", "–", VS("(1)", PTS.lin_vs_slot.p), VS("(3)", PTS.sq_given_lin.p), VS("(4)", PTS.lin_s2.p)]));
add(CAPTION(D2_NOTE()));
// v1.28: his rewrite; the adoption sentence his way (Thomas: (4) has the highest R-squared and every term significant)
const P4 = TC.models.slot_linsq, P4P = Object.values(P4.coefs["1"]).map((v) => v.p);
if (!["slot", "lin_alone", "slot_lin", "s2_sq_alone"].every((nm) => TC.models[nm].season_r2["1"] < P4.season_r2["1"])) throw new Error("(4) is not the highest D+2 R-squared in Table 2");
if (!P4P.every((x) => x < 0.05)) throw new Error("a term of (4) is not significant in D+2");
if (!(PTS.lin_s2.p < 0.05 && ["S", "P"].every((k) => TC.models.slot_lin.coefs["1"][k].p < 0.05))) throw new Error("the text on Table 2 no longer holds");
add(P(`Draft position alone (1) and production alone (2) each predict remaining NPV (${T("prod")}). When both are included (3), each remains statistically significant in D+2, so each adds information that the other does not. Adding production to draft position is also statistically significant across the five seasons together (regression (3) compared with regression (1), ${pq(PTS.lin_vs_slot.p)}). Because most of a prospect's value comes from the few players who become stars, a squared production term is also included (4) so that each additional NHLe point adds more value at higher scoring levels. This squared term is statistically significant across the five seasons together (${pq(PTS.sq_given_lin.p)}). Regression (5) tests whether the squared term is sufficient without the linear term. It is not, because dropping the linear term from regression (4) is rejected (${pq(PTS.lin_s2.p)}). Regression (4) is, therefore, adopted.`));
add(P(`Once production is included in the model, the draft position coefficients in D+4 and from D+5 on are together not statistically significant (p = ${f3(PTS.slot_late.p)}). Draft position is, therefore, retained from D+1 to D+3 and excluded afterwards (β_{1n} = 0 from D+4 on).`));

// =====================================================================================================================
// 4. AGE
// =====================================================================================================================
add(H2("Age"));
add(P("Although the season-group coefficients already allow the effects of draft position and production on remaining NPV to differ across seasons, age must be separated from time since the draft. Older prospects have had more time to develop and are often more physically mature, so equivalent production is expected to be worth less towards NPV at an older age. One way to account for this is to discount production by a prospect's age."));
const AR = NPF.age_corr;   // v1.21: age's correlation with the seasons since the draft, and its range in D+1 (prospect_doc_figures)
add(P(`The regression's dummy variables group prospects by the seasons since their draft. Every prospect in the same group shares the same coefficients, so the prospects of one draft move from one season group to the next together. Within a season group, every prospect is the same number of seasons past his draft, so ages differ only by how old each was when drafted. The age coefficients are, therefore, estimated from differences in draft age, which keeps age separate from the time since the draft.`));
add(P(`Age is measured on September 15 of the valuation season, the date the CBA uses (NHL and NHLPA, 2013). A_{it} is his age in season t. The term β_{4n}P_{it}(A_{it} − 18) changes the value of each of his points by β_{4n} for each year he is older than 18, the age at which players are first eligible for the draft. A negative β_{4n} means the same points are worth less when scored older:`));
add(EQ([SUB("remaining NPV", "it"), " = ", ["sum", "n", [SUB("I", "nt"), ["()", [SUB("β", "1n"), SUB("S", "i"), " + ", SUB("β", "2n"), SUB("P", "it"), " + ", SUB("β", "3n"), ["^", SUB("P", "it"), "2"], " + ", SUB("β", "4n"), SUB("P", "it"), ["()", [SUB("A", "it"), " - 18"]]]]]], " + ", SUB("ε", "it")]));
const AROW = [["(6) Plus a flat age penalty, D+1 to D+4", "s3_flat", `vs (4): ${pr(PTS.flat.p)}`],
  ["(7) Plus age discounting production, D+1 to D+4 (adopted)", "s3", `vs (4): ${pr(PTS.disc.p)}`],
  ["(8) Plus both", "s3_both", `vs (7), the flat penalty: ${pr(PTS.flat_given_disc.p)}`],
  ["(7), the discount from D+5 on as well", "s3_age_late", `vs (7): ${pr(PTS.age_late.p)}`]];
const d2_ = PC.s3["1"].A.b;   // v1.24: regression (8)'s D+2 coefficient, as Table 3 shows (Gemini: 0.72% was the adopted model's)
add(P(`Three forms of the age adjustment are tested in ${T("age")}: a flat penalty per year of age, an age discount on production, and both together.`));
add(TT("age", "Age terms added to the model with draft position and production"));
add(D2TABLE(AROW.slice(0, 3), [VS("(4)", PTS.flat.p), VS("(4)", PTS.disc.p), `Flat penalty\nvs (7): ${pr(PTS.flat_given_disc.p)}\nDiscount\nvs (6): ${pr(PTS.disc_given_flat.p)}`]));
add(CAPTION(`This table is read as ${T("prod")}. Age enters as years above 18. The added terms enter from D+1 to D+4 only, so their tests cover those four seasons. ${T("ageAll")} gives every season of each regression, and a version of regression (7) that extends the discount to D+5 and later.`));
add(P(`Across D+1 to D+4, each form is statistically significant on its own (${pq(PTS.flat.p)} for the flat penalty and ${pq(PTS.disc.p)} for the discount). When both are included in regression (8), however, the discount remains statistically significant (${pq(PTS.disc_given_flat.p)}) while the flat penalty does not (p = ${f3(PTS.flat_given_disc.p)}), so regression (7) is adopted. Because the discount is not statistically significant from D+5 on (p = ${f3(PTS.age_late.p)}), it is applied only from D+1 to D+4. Under regression (7), a D+2 prospect with 10 NHLe points per 82 games is worth ${mil(-10 * d2_)} less for each additional year of age.`));

// =====================================================================================================================
// 5. DEFENCEMEN
// =====================================================================================================================
add(H2("Defencemen"));
const MPP = PD.prod_median_pos, EC = PD.econ;
add(P(`The model so far values a point the same for every skater, but a prospect's position may also change what his production is worth. For example, among prospects with a production record in D+2, the median defenceman scores ${f1(MPP["1"].D)} NHLe points per 82 games and the median forward scores ${f1(MPP["1"].F)}. Because points are scarcer for defencemen, each point a defenceman scores may reveal comparatively more about his ability. To test this in ${T("def")}, production is interacted with a defenceman dummy variable Def_{i}, equal to 1 for a defenceman and 0 for a forward. The interaction term Def_{i} × P_{it} has its own coefficient β_{5n} in each season, so the regression becomes:`));
add(EQ([SUB("remaining NPV", "it"), " = ", ["sum", "n", [SUB("I", "nt"), ["()", [SUB("β", "1n"), SUB("S", "i"), " + ", SUB("β", "2n"), SUB("P", "it"), " + ", SUB("β", "3n"), ["^", SUB("P", "it"), "2"], " + ", SUB("β", "4n"), SUB("P", "it"), ["()", [SUB("A", "it"), " - 18"]], " + ", SUB("β", "5n"), SUB("Def", "i"), SUB("P", "it")]]]], " + ", SUB("ε", "it")]));
const DROW = [["(9) Plus defenceman × production (adopted)", "adopted", `vs (7): ${pr(PTS.def.p)}`],
  ["(10) As (9), plus defenceman × production squared", "adopted_dq", `vs (9): ${pr(PTS.dq.p)}`]];
add(TT("def", "Defenceman terms added to the model with age"));
add(D2TABLE(DROW, [VS("(7)", PTS.def.p), VS("(9)", PTS.dq.p)]));
add(CAPTION(`This table is read as ${T("prod")}. Regression (7) is in ${T("age")}. ${T("defAll")} gives every season of each regression.`));
add(P(`Across the five seasons together, the defenceman term is statistically significant (${pq(PTS.def.p)}), and it is positive in each season. Adding defenceman × production squared (10) is not statistically significant (p = ${f3(PTS.dq.p)}), so regression (9) is adopted.`));

// =====================================================================================================================
// 6. THE ADOPTED MODEL
// =====================================================================================================================
add(H2("The adopted model"));
add(P(`With each term settled, regression (9) is the adopted model. Draft position is excluded from D+4 on (β_{1n} = 0), and the age discount is excluded from D+5 on (β_{4n} = 0). ${T("adopted")} gives the coefficients in each season.`));
const BROW = [["S", "Star probability (β_{1})", 3], ["P", "Production (β_{2})", 3], ["Q", "Production squared (β_{3})", 4], ["A", "Production × (age − 18) (β_{4})", 3], ["D", "Defenceman × production (β_{5})", 3]];
add(TT("adopted", "The adopted prospect model, by season"));
add(TABLE(["Term", ...G5.map((g) => SEAS[g])],
  [...BROW.map(([k, lab, d]) => [lab, ...G5.map((g) => cc(PC.adopted[g][k], d, K25))]), ["Prospect-seasons", ...G5.map((g) => comma(PR.adopted[g].rows))], ["R-squared", ...G5.map((g) => f3(PD.season_r2.adopted[g]))]],
  [2440, 1440, 1440, 1440, 1440, 1440], [1, 2, 3, 4, 5], new Set(), 17, false));   // v1.20: may break across pages, header repeated (rendered)
if (!(PTS.late_prod.p > 0.05)) throw new Error("Table 5's note no longer holds");
add(CAPTION(`The dependent variable is remaining NPV, in percent of the salary cap. The coefficients are estimated in one regression on the skaters drafted from 2007 to 2017, with separate coefficients for each season group and no intercept. Each cell gives the coefficient, its standard error clustered by player in parentheses, and its two-sided p-value in brackets. A blank cell means that the term is not in that season's model. Production squared is measured in squared points, so 15 points enter as 225. R-squared is measured from zero within each season group, and it is ${f4(PM.adopted.r2)} over all prospect-seasons. It is low because outcomes are uneven, since most prospects deliver no NHL value. From D+1 to D+4, the production coefficient is the linear value of a forward's point at age 18. Measuring age from another starting age would change this coefficient and its p-value without changing any xNPV. From D+5 on, production and its square are not jointly statistically significant (p = ${f3(PTS.late_prod.p)}). They are retained because scoring is the only evidence of a late prospect's progress.`));
const AdS = (g) => PC.adopted[g].S.b * K25, AdQ = (g) => PC.adopted[g].Q.b * K25, AdA = (g) => PC.adopted[g].A.b * K25;
if (!(AdS("0") > AdS("1") && AdS("1") > AdS("2") && AdQ("0") > AdQ("4+") && AdA("0") < AdA("3") && AdA("3") < 0)) throw new Error("Table 5's walkthrough no longer holds");
add(P(`Across the five seasons, the adopted coefficients follow the expected pattern as prospects develop (${T("adopted")}). The star value declines from ${f2(AdS("0"))}% of the salary cap in D+1 to ${f2(AdS("2"))}% in D+3 before it is excluded from D+4 on. The coefficient on squared production declines from ${f3(AdQ("0"))}% of the salary cap per squared point in D+1 to ${f4(AdQ("4+"))}% from D+5 on. The age discount shrinks in magnitude from ${f3(-AdA("0"))}% of the salary cap per point for each year of age in D+1 to ${f3(-AdA("3"))}% in D+4.`));
// v1.32: where production starts to raise a D+2 forward's value above his draft position's, at age 20 (b + 2d + cP = 0)
const C2_ = PC.adopted["1"], P0_ = -(C2_.P.b + 2 * C2_.A.b) / C2_.Q.b;
if (!(C2_.P.b < 0 && C2_.A.b < 0 && Math.abs(P0_ - MPP["1"].F) < 1)) throw new Error(`the turning point (${P0_}) is no longer near the median forward's production`);
add(P(`Because the linear and age terms are negative in D+2, a prospect's production lowers his xNPV below his draft position's value until the squared term outweighs them. For a forward aged 20 in D+2, that point is ${f1(P0_)} NHLe points per 82 games, close to the median forward's production of ${f1(MPP["1"].F)}. A prospect with no production record is valued on draft position alone. The same terms give the negative values of undrafted forwards scoring 5 points in ${T("undrafted")}.`));
// v1.37: the intercept test, from prospect_intercept_check.py on the same outputs
const IC = JSON.parse(fs.readFileSync(path.join(ROOT, "30_OUTPUT", "prospect_doc", "intercept_check.json"), "utf8"));
if (IC.adopted.rows !== PR.rows || Math.abs(IC.adopted.r2_none - PM.adopted.r2) > 1e-9 || IC.slot.rows !== FS.separate.rows) throw new Error("the intercept test is not on the document's regressions");
if (!(IC.adopted.p_joint > 0.05 && IC.slot.p_joint > 0.05 && IC.slot.p_by_season["3"] < 0.05)) throw new Error("the intercept paragraph no longer holds");
add(P(`Leaving out the intercept assumes that a prospect with no star probability and no production has a remaining NPV of zero. To test this assumption, a separate intercept is added for each season group. In the adopted model, the five intercepts are not jointly statistically significant (p = ${f3(IC.adopted.p_joint)}). Adding them gives an average absolute change of ${f2(IC.adopted.mean_abs_change_pct_cap)+"%"} of the salary cap in a traded prospect's xNPV. In the regression on draft position alone (${T("pstar")}), the D+4 intercept is statistically significant on its own (p = ${f3(IC.slot.p_by_season["3"])}), but the five are not jointly statistically significant (p = ${f3(IC.slot.p_joint)}). The regressions are, therefore, estimated without an intercept.`));
if (!(PM.no_late.rmse_by_k["4+"] > PM.adopted.rmse_by_k["4+"])) throw new Error("dropping late production does not raise the RMSE");

// =====================================================================================================================
// 3. GOALTENDERS AND UNDRAFTED PLAYERS (the flow chart's third box)
// =====================================================================================================================
add(H1("3. Goaltenders and Undrafted Players"));
add(P("With the regression estimated on drafted skaters, two groups of prospects remain: goaltenders, whose performance NHLe does not convert, and undrafted players, who have no draft position."));
add(P(`Elite Prospects (2026) records goaltenders' save percentages, but no factor translates a save percentage from one league to another. A goaltender prospect is, therefore, valued on draft position alone, using the star values of ${T("pstar")}. ${T("goalie")} gives the resulting values by draft position and season.`));
add(P(`An undrafted player has no draft rights, so a club holds his NHL rights only through an NHL contract. An undrafted player on an NHL contract is valued with the adopted model of ${T("adopted")}, his star probability set to zero and his seasons counted from his first draft-eligible year. ${T("undrafted")} gives the values for an undrafted forward at several production levels. The regression is estimated on drafted players, including many whose rights lapsed without reaching the NHL, and undrafted players are assumed to convert scoring at the same rate as drafted ones. Undrafted players on NHL contracts are ones a club chose to sign, so their values are likely understated.`));

// =====================================================================================================================
// 4. PROSPECT xNPV (the flow chart's fourth box): Nick Suzuki
// =====================================================================================================================
add(H1("4. Prospect xNPV"));
add(P(`With the regression and its exceptions in place, a prospect's xNPV on the valuation date is the adopted model's value for his draft position, production, age, and position in that season. The Montreal and Vegas trade example continues with Nick Suzuki, to show how a prospect's xNPV is determined. Suzuki's scoring raises his xNPV from ${mil(PW.slot)} on draft position alone to ${money(PW.value)}, after his age lowers it by ${money(-PW.parts.A)} (${T("suzuki")}).`));
add(TT("suzuki", "Nick Suzuki's xNPV, term by term"));
add(TABLE(["Term", "His input", "Coefficient (D+2)", "Contribution"],
  [...BROW.map(([k, lab]) => [lab.replace(/ \(β_\{\d\}\)$/, ""), k === "S" ? f3(PW.inputs[k]) : f2(PW.inputs[k]), k === "Q" ? f4(PW.coefs[k] * K25) : f3(PW.coefs[k] * K25), money(PW.parts[k])]),
   ["xNPV, adopted model", "", "", `**${money(PW.value)}**`], ["xNPV on draft position alone", "", "", money(PW.slot)]],
  [3500, 1800, 2000, 2340], [1, 2, 3]));
add(CAPTION("Percent of the salary cap. Contributions are input times coefficient and sum to the adopted xNPV; as a forward, his defenceman input is zero."));

// =====================================================================================================================
// 5. THE TRADE ON ONE SCALE (the flow chart's shared box)
// =====================================================================================================================
add(H1("5. The Trade on One Scale"));
if (!TH) add(P("*[Author's note: this section will be expanded into its own section of one or two pages in the final document, since adding the assets of a trade is not a step in valuing a prospect.]*"));
const to25 = TRD.to_2025, A_ = TRD.assets, RET = TRD.retained, SD_ = TRD.sides;
add(P("With the prospect model complete and Nick Suzuki valued, each asset in the Pacioretty trade has a value at the trade date: Pacioretty and Tatar from the player model, the 2019 second-round draft pick from the draft pick model, and Suzuki from the prospect model."));
add(P(`${T("trade")} reports two values for each asset: its value to the receiving club (carrying the cap hit less any retained share) and its value to the trading club before the trade (carrying the full cap hit). The retained share is the difference between them. Each club's net position equals the assets it received, plus any retained salary it pays, minus the assets it gave up (${F("trade")}). Measured this way, a retained share transfers value from the retaining club to the acquirer once, and the two clubs' net positions sum to zero.`));
add(TT("trade", "The trade, each asset at the trade date"));
const before_ = (a) => a.value - ((RET[a.asset] && RET[a.asset].pv_2025) || 0);
add(TABLE(["Asset", "Traded by", "Received by", "Valued by", "Value to the receiving club", "Retained share, paid by the trading club", "Value to the trading club before the trade"],
  A_.map((a) => [a.asset.replace("second-round pick", "second-round draft pick"), a.to === "MTL" ? "Vegas" : "Montreal", a.to === "MTL" ? "Montreal" : "Vegas", a.kind === "player" ? "Player model" : (a.kind === "pick" ? "Draft pick model" : "Prospect model"), money(a.value), RET[a.asset] ? money(-RET[a.asset].pv_2025) : "", money(before_(a))]),
  [1900, 1000, 1000, 1500, 1400, 1500, 1340], [4, 5, 6], new Set(), 16));
add(CAPTION("xNPV in percent of the salary cap. Pacioretty's and Tatar's values are shares of the 2018-19 salary cap; the draft pick's and Suzuki's are expected sums of shares of each season's salary cap, as in Section 1; the retained share is a cost to the club that kept it. Cap hits from PuckPedia (2026)."));
const side = (c) => SD_[c];
add(FIGURE("trade", "fig_trade.png", "The trade on one scale", "Each club's net position at the trade date, in percent of the salary cap: what it received, what it gave up, and the difference."));
add(P(`At the trade date both players carried contracts priced above their forecasted performance, so each club took on a player with a negative xNPV. Montreal absorbed a larger negative xNPV value through Tatar's three seasons and the retained share of Pacioretty's cap hit, but Suzuki and the draft pick more than offset that difference. Montreal's net position is ${money(side("MTL").net_M)} of the salary cap, and Vegas's is ${money(side("VGK").net_M)}.`));
if (!(side("MTL").net_M > 0 && A_[1].value - RET["Max Pacioretty"].pv_2025 < side("MTL").given_M && A_[0].value < 0 && A_[1].value < 0)) throw new Error("the trade paragraph's claims no longer hold");
if (A_.map((a) => a.asset).join("|") !== "Max Pacioretty|Tomas Tatar|Nick Suzuki|2019 second-round pick") throw new Error(`trade assets ${A_.map((a) => a.asset)}`);

add(H1("References"));   // v1.24: as Valuing Draft Picks (Bacon's NHLe method is on the same page as his draft model)
["Bacon, P. (2026b). NHL prospect projection explainer. HockeyStats.com. https://hockeystats.com/draft/guide",
 "CapFriendly (2024). NHL trade tracker, retrieved in 2026 through the Internet Archive. https://www.capfriendly.com",
 "Elite Prospects (2026). Player statistics by league and season. https://www.eliteprospects.com",
 "NHL (2026). NHL Records: draft history; game results. https://records.nhl.com",
 "NHL and NHLPA (2013). Collective Bargaining Agreement between the National Hockey League and the National Hockey League Players' Association.",
 "PuckPedia (2026). NHL contracts and trades. https://puckpedia.com"].forEach((x) => add(P(x)));

// =====================================================================================================================
// APPENDIX
// =====================================================================================================================
add(H1("Appendix A. Supporting Regressions"));
const FRR = [["A separate value for each season (adopted)", "separate", "-"], ["One value for all seasons", "no fade", pr(PD.fade_wald_one.p)],
  ["Straight-line decline", "straight line", `${f3(PD.fade_wald_steps.p)} (equal drops, D+1 to D+4)`], ["Same percentage decline each season", "same percentage", `${f3(PD.fade_wald_ratio.p)} (equal shares, D+1 to D+4)`]];
add(TT("fade", "Simpler shapes for the decline in the star value, compared with a separate value for each season"));
const fadeRows = FRR.map(([lab, k, t]) => [lab, f4(PD.fade_r2[k].r2), t, f2(FC[k][4] * K25), money(FS[`traded total: ${k}`].total_M), String(FS[`traded total: ${k}`].below_zero)]);
add(TABLE(["Alternative", "R-squared", "Test against the adopted model (p)", "Star value, D+5 (% of the salary cap)", `${PR.traded.drafted} traded prospects, draft position alone`, "Values below zero"],
  fadeRows, [2800, 1000, 2000, 1200, 1500, 1100], [1, 3, 4, 5], bestHigh(fadeRows, 1), 16));
add(CAPTION(`Each row after the first restricts how the star value changes with the seasons since the draft. R-squared is measured from zero, since the regressions have no intercept, over ${comma(FS.separate.rows)} prospect-seasons. The highest is in bold. Each restriction is tested with a Wald test in the regression with a separate value for each season, with standard errors clustered by player. The first test is that the five star values are equal. The second is that the star value declines by the same amount in each step from D+1 to D+4. The third is that it keeps the same share of itself in each of those steps, a non-linear restriction tested by the delta method. The last two columns value the ${PR.traded.drafted} traded drafted prospects on draft position alone. They give the total value, in percent of the salary cap, and the number of prospects valued below zero.`));

// v1.22: Section 3's groups. A goaltender prospect: his draft position's star probability times Table 1's star value.
const GPICKS = ["1", "5", "13", "32", "64", "100", "200"];
add(TT("goalie", "Goaltender prospects: xNPV by draft position and season"));
add(TABLE(["Draft position", ...G5.map((g) => SEAS[g])], GPICKS.map((k) => [`${k}${({ 1: "st", 2: "nd", 3: "rd" })[Number(k) % 100 > 10 && Number(k) % 100 < 14 ? 0 : Number(k) % 10] || "th"} overall`, ...G5.map((g) => money(S_[g].b * PS[k]))]),
  [2440, 1440, 1440, 1440, 1440, 1440], [1, 2, 3, 4, 5], new Set(), 16));
add(CAPTION(`Percent of the salary cap. The star values are estimated on drafted skaters and goaltenders together (${T("pstar")}).`));
// an undrafted forward: the adopted model with the star probability zero, aged 18.5 on September 15 of D+1 and a year
// older each season after (his seasons are counted from his first draft-eligible year)
const AD = PC.adopted, UPTS = [5, 10, 15, 20, 30];
const sw = ["S", "P", "Q", "A", "D"].reduce((a, k) => a + (PW.coefs[k] || 0) * (PW.inputs[k] || 0), 0);
if (Math.abs(sw - PW.value) > 1e-6 || ["P", "Q", "A"].some((k) => Math.abs(PW.coefs[k] - AD["1"][k].b) > 1e-12)) throw new Error("the adopted model's coefficients do not rebuild Suzuki's value");
const uval = (g, pts) => { const c = AD[g], age = 18.5 + (g === "4+" ? 4 : Number(g));
  return c.P.b * pts + c.Q.b * pts * pts + (c.A ? c.A.b * pts * (age - 18) : 0); };
add(TT("undrafted", "Undrafted forwards on NHL contracts: xNPV by production level and season"));
add(TABLE(["Production (NHLe points per 82)", ...G5.map((g) => SEAS[g])], UPTS.map((pts) => [String(pts), ...G5.map((g) => money(uval(g, pts)))]),
  [2440, 1440, 1440, 1440, 1440, 1440], [0, 1, 2, 3, 4, 5], new Set(), 16));
add(CAPTION(`Percent of the salary cap. The coefficients of ${T("adopted")}; a forward aged 18.5 on September 15 of D+1 and a year older in each season after. Seasons are counted from his first draft-eligible year.`));
// v1.23: every season of each regression in Tables 2-4, one panel per regression (Table 5's layout)
add(TT("prodAll", "Production added to draft position, every season"));
add(PANELS(PROW));
add(CAPTION(PANEL_NOTE));
add(TT("ageAll", "Age added to the model with production, every season"));
add(PANELS(AROW));
add(CAPTION(`This table is read as ${T("prodAll")}. Age enters as years above 18.`));
add(TT("defAll", "Defenceman terms added to the model with age, every season"));
add(PANELS(DROW));
add(CAPTION(`This table is read as ${T("prodAll")}. Regression (7) is in ${T("ageAll")}.`));

// v1.25: a glossary, as Valuing Draft Picks
add(H1("Appendix B. Glossary"));
[["Age discount", "The term β_{4n}P_{it}(A_{it} − 18): the change in the value of each point of production for each year a prospect is older than 18 on September 15 of the valuation season, estimated for D+1 to D+4."],
 ["Club control", "The seasons from a player's draft until he can become an unrestricted free agent, during which a club holds his rights."],
 ["D, D+n", "D is the season of a player's draft; D+n is the nth season after it, starting the autumn after the draft for D+1."],
 ["Draft position", "A draft pick's overall place in the draft order, 1 for the first overall draft pick."],
 ["Expected net present value (xNPV)", "An asset's value at a valuation date, as a share of the salary cap. For a prospect, the remaining NPV the adopted model predicts for him."],
 ["NHL equivalency (NHLe) factor", "The number of NHL points that one point in a given league and season is worth, as estimated by Bacon (2026b)."],
 ["Production level", "A prospect's NHLe points per 82 games over his seasons of 10 or more games in the three seasons before the valuation season, weighted 50/30/20 from the most recent, as in the player model."],
 ["Prospect", "A player whose NHL rights a club holds but who has had no NHL season of 10 or more games in the three seasons before the valuation season (for a goaltender, no NHL game in the six seasons before it)."],
 ["Remaining NPV", "The net present value a prospect delivers from a given season to the end of club control, each season as a share of that season's salary cap."],
 ["Season group", "One of D+1, D+2, D+3, D+4, and D+5 or later; each has its own coefficients in the regression, through a set of dummy variables."],
 ["Star", "A player whose career WAR per 82 games is at least 1.8 for a forward or 1.23 for a defenceman, by Bacon's (2026b) definition."],
 ["Star probability", "Bacon's probability that a player drafted at a given draft position becomes a star."],
 ["Star value", "The coefficient on the star probability in each season group: the value of a prospect per unit of star probability."]]
  .forEach(([t, d]) => add(P(`**${t}.** ${d}`)));

// ---- every table and figure is referred to in the text before or at it --------------------------------------------
const body = TEXT.join("\n");
for (const k of [...TABS, ...Object.keys(APPX)]) if (!body.includes(`${T(k)}`)) throw new Error(`${T(k)} is never referred to`);
for (const k of FIGS) if (!body.includes(`${F(k)}`)) throw new Error(`${F(k)} is never referred to`);

const doc = new Document({
  creator: "Thomas Mihaljevic", title: "Valuing Prospects",
  styles: { default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 28, bold: true, font: FONT, color: "1F1E1C" }, paragraph: { spacing: { before: 280, after: 120 }, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 23, bold: true, font: FONT, color: "2F6DB5" }, paragraph: { spacing: { before: 200, after: 80 }, outlineLevel: 1 } }] },
  numbering: { config: [{ reference: "bullets", levels: [{ level: 0, format: "bullet", text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1300, bottom: 1300, left: 1300, right: 1300 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "8A8984", font: FONT })] })] }) },
    children: kids }],
});
module.exports = { VERSION, title: "Valuing Prospects", blocks: COMPANION, kids,
  n: new Set([...TABS, ...Object.keys(APPX)]).size + (typeof FIGS === "undefined" ? 0 : FIGS.length) };
// THE GUARD AGAINST WRITING OVER THOMAS'S EDITS (as pick_doc.js v1.10; CLAUDE.md: give every builder of a file he edits
// this guard before using it): the hash of each file written is kept in 30_OUTPUT/prospect_doc/last_build.sha256, and a
// file on disk that is neither that build nor, with no record, the committed version is not written over.
const crypto = require("crypto");
const LAST = path.join(ROOT, "30_OUTPUT", "prospect_doc", "last_build.sha256");
const sha = (b) => crypto.createHash("sha256").update(b).digest("hex");
function guardOverwrite() {
  if (process.env.DOC_OUT || !fs.existsSync(OUTFILE)) return;
  const now = sha(fs.readFileSync(OUTFILE));
  let ok;
  if (fs.existsSync(LAST)) ok = fs.readFileSync(LAST, "utf8").trim() === now;
  else {
    const cp = require("child_process");
    const rel = path.relative(ROOT, OUTFILE).split(path.sep).join("/");
    const head = cp.spawnSync("git", ["show", `HEAD:${rel}`], { cwd: ROOT, maxBuffer: 1 << 28 });
    ok = head.status === 0 && sha(head.stdout) === now;
  }
  if (!ok) { console.error(`REFUSED: ${OUTFILE} has changed since the last build (Thomas's edits?). Commit his copy, carry his edits into this builder, then delete ${LAST} or rebuild from a clean file.`); process.exit(1); }
}
if (require.main === module) guardOverwrite();
if (require.main === module) Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(OUTFILE, buf);
  if (!process.env.DOC_OUT) { fs.mkdirSync(path.dirname(LAST), { recursive: true }); fs.writeFileSync(LAST, sha(buf)); }
  if (process.env.LINT_OUT) fs.writeFileSync(process.env.LINT_OUT, TEXT.join("\n\n"), "utf8");
  console.log(`${VERSION} wrote ${OUTFILE} (${(buf.length / 1024).toFixed(0)} KB, ${TEXT.join(" ").split(/\s+/).length} words)`);
  // the banned-pattern check (25_TESTS/doc_check.py) on the file just written; each hit to 30_OUTPUT/doc_check/
  const chkDir = path.join(ROOT, "30_OUTPUT", "doc_check");
  fs.mkdirSync(chkDir, { recursive: true });
  const chkOut = path.join(chkDir, path.basename(OUTFILE).replace(/\.docx$/i, ".txt"));
  const chk = require("child_process").spawnSync(process.env.PYTHON || "python",
    [path.join(__dirname, "doc_check.py"), "--quiet", "--out", chkOut, OUTFILE],
    { stdio: "inherit", env: Object.assign({}, process.env, { PYTHONIOENCODING: "utf-8" }) });
  if (chk.error || chk.status !== 0) console.log(`doc_check did not run: ${chk.error ? chk.error.message : "exit " + chk.status}`);
});
