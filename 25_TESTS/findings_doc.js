// findings_doc.js v4.0 -- builds "Findings.docx" (40_DOCS/), fully worded, in the format of "Valuing Players, Draft Picks,
// and Prospects" (model_doc.js v5.0): numbered title-case sections, sentence-case subsections, the regressions as Word
// equations, numbered tables with captions, the full regressions in an appendix.
//
// v4.0 (2026-11-25, session 2026-11-25; Thomas: "turn the Findings doc into a fully worded one of the same format. Ensure
// consistency in terminology per prior meetings with Karl and my personal writing style"). The plan he agreed: the five
// take-aways (the models predict trades; clauses, ages 28 to 31 and defencemen; the former top-10 pick as exploratory; about
// 40% of a contract's value; how far the evidence reaches); "trade-day xNPV" and "realized NPV" for the two values;
// "difference variables" for the +1 / -1 / 0 terms; every value a share of the 2025-26 cap ("Both documents"); the four
// wordings agreed 2026-11-24 (the finding rule's grammar, the cap-dump sentence's verb, the cap hit over the seasons of
// the contract, "0 if neither or both"); the cap-dump note in the discussion (Thomas, 2026-11-18). Every figure is read from
// OUTPUT_DIR/findings_doc/numbers.json (25_TESTS/findings_numbers.py v1.0), never typed. The text he wrote in the point-form
// versions (v3.2-v3.14: the defenceman bullet, the two-stage passage, the clause reading) is kept in substance and in his
// words where a sentence survives the change of form. Previous body: git show HEAD~1:25_TESTS/findings_doc.js (v3.14).
//
// v5.0 (2026-11-27; Thomas: "build the doc", on the outline agreed that day). The fourth write-up chunk, in the form of
// "Valuing Players", "Valuing Draft Picks" and "Valuing Prospects": realized NPV's formula in full (each season restated at
// the 2025-26 cap, the re-valued seasons from 2026-27); the three valuation documents named; Tables 4 and 6 cut (they
// repeated rows of Table A1), "What is not mispriced" merged into Section 3; Table 7's and Table A3's notes say the
// two-stage standard errors and p-values come from resampling trades (who_overpaid_checks.py), not clustering; the
// banned-pattern hits cleared ("against", "And", "yes-or-no", "at all"); forward section pointers and colons joining
// sentences rewritten.
//
// v5.1 (2026-11-27; Thomas: "notes are up for the findings"). His edits to his copy (33ab4b9) carried in, with Game Value
// given a pointer to its definition (his edit removed it) and "bore out the models' prediction"; his notes: the 23 difference
// variables as a table; "a wide confidence interval"; the asset-class paragraph cut, its pick result kept as a limitation;
// "came out behind on trade day, and further behind in realized NPV" (guarded); "contract clause" throughout; "out of the
// regression sample"; the inverse of the cap-dump reasoning (a club up against the cap); the counterfactual not observed.
//
// v5.2 (2026-11-27; an outside review, pasted by Thomas): the cap-dump average reconciled with Table A1's coefficient (they
// measure different things; guarded); Table A3 "Regression" and the cap cost's p-values; the two-stage first stage includes
// the cap cost (who_overpaid_checks.py tsls); a repeated phrase varied; missing verbs; "compared with"; the double negative
// rewritten; colons joining sentences made periods; Table 1's labels matched to Tables A1-A2.
//
// v5.3 (2026-11-27; Thomas: "Build it", the companion): unchanged text; a hook collects each titled table and
// figure for companion_doc.js, and the chunk is written only when this file is run.
//
// v5.4 (2026-11-29; Thomas: the combined thesis draft): the thesis hook: when thesis_doc.js requires this file, each string is renumbered for its chapter and each heading gets its thesis level and number (global.XNPV_THESIS); the paragraphs are exported as `kids`. Run on its own it writes
// the same document byte for byte (word/document.xml compared with the committed file).
//
// v6.0 (2026-12-17; Thomas: "do the restructure first"; Game Value "should probably just be removed entirely", agreed with
// Karl). The sections follow the method flow chart's Findings row and are titled after its boxes: 1. Realized NPV (the
// trades and trade-day xNPV as its setup), 2. The Models Predict Trades, 3. The Regression, 4. What Counts as a Finding,
// 5. What Clubs Overpay For, 6. Clubs Price About 40% of a Contract, 7. Conclusion; a roadmap in the opening; each section
// opens on its question. Game Value removed everywhere (it decided no finding: the rule is trade-day and realized WAR). The
// closing list of limitations is gone: each limitation sits where its choice is made (conditional picks, league-average
// value, regular season, one price line, picks against their forecast, the clause's own cost, traded assets only, the
// top-10 search) and the main ones are recalled in the conclusion. The guard against writing over his edits, as
// prospect_doc.js. Wording within sections is unchanged except where a move or Game Value's removal required it.
//
// v6.1 (2026-12-17; Thomas accepted every edit of "Findings - suggested edits.docx", the merged critique of Claude and
// Gemini, committed as his): each accepted edit carried in; his own edits verbatim ("This section tests", "Accordingly",
// "calculates what each traded asset in each trade went on to deliver, which is its realized NPV", "by either the player,
// draft pick, or prospect model"; "went on to delivered" read as "went on to deliver"); his notes: "some kinds of trades"
// (casual) to "systematically misprice certain types of trade"; the cap paragraph says how a share relates to discounting;
// "sets out" (casual) to "describes" and "specifies"; Section 2 "tests whether". The CBA article for clauses, 11.8(a),
// confirmed. Table A3 cut (it repeated Table 6). The 567 trades in the window counted from trades.db (2026-12-17).
//
// v6.2 (2026-12-17; numbers.json from findings_numbers.py v1.2, run on the laptop): the window's start explained by the
// NHL game records (Thomas: "The game log decision makes a lot of sense"), with NHL (2026) in References; the raw pattern
// before the regression (N7) as Table 3, the findings renumbered; Table 5 (the trades after March 2022) with standard errors
// in the format of Tables 4 and 6; Table 1's played-out R-squared filled.
//
// v6.3 (2026-12-17; Thomas accepted every edit of "Findings - suggested edits 2.docx", Claude's check and Gemini's merged,
// committed as his): each carried in. The draft-pick look-ahead reads N.pick_lookahead (findings_numbers.py v1.3, on the
// current pick curve), not the 16.3% of the October check, which was on a superseded curve. FINDINGS_NUMBERS=<file> reads
// another numbers file, for a scratch build with DOC_OUT only.
//
// v6.8 also carries the five edits Thomas accepted from Gemini's review (the clause checks named as four, 'continuous variable',
// 'arises', 'declines by'; the top-10 colon fell with its subsection).
// v6.8 (2026-12-18; Thomas: "Upgrade, no sentence"): the former top-10 draft pick is the fourth finding, in the main
// regression in place of the former top-15 pick under both rules (one_regression v2.5); the exploratory subsection and its
// table removed; Tables 3 and 4 carry its rows; its own subsection; the conclusion's four findings. Needs numbers.json from
// findings_numbers v1.4.
// v6.9 (2026-12-18): on the laptop's v1.4 numbers the defenceman is a finding under the any player rule too (trade day
// p = 0.048, realized p = 0.003), so Section 3 names it under both rules and the any-rule paragraph reports both p-values.
// The games share is significant in realized NPV alone under the main player rule (p = 0.047): one sentence in 'Other
// characteristics' says so and why it is not a finding.
// Thomas's saved copy (ee0d8bc) has a hyphen for the minus sign in Section 1's three equations; carried.
// v6.10 (2026-12-18; Thomas: "Add the row"): Table 4 carries the any-rule defenceman; each after-2022 claim guarded.
// v6.11 (2026-12-18; Thomas accepted every tracked change on his 14 notes, copy f45cece, then "Accepted, build it"): the any
// player rule removed from the document ("idgaf honestly": its subsection, Tables 3 and 4's rows and Rule column, "Why the
// rules may differ", Table A2, its guards); the played-out trades one paragraph, Table 1 two columns; the asset classes as
// Table 2 (the later tables renumber); "net gain" and "net loss" for one club's side, a finding "a statistically significant
// pattern of net losses"; the finding rule around that pattern; "Other characteristics" and "Types of trade" merged (the
// rentals' playoff caveat moved there); the 18-groups test cut (its groups predate the regression's variables); Section 5
// tightened (the instrument defined, the cap-dump paragraphs one); his direct edits of that copy.
// v6.15 (2026-12-21): Thomas's new draft of the chapter (his 'Findings rewrites v2', 0c748f6), with the fixes and the four
// review catches he accepted ("Signed off"): every paragraph reworded, "trade-day xNPV" for "expected NPV", Table A1 in Table
// 3's order. Each figure still read from numbers.json; new guards on the clause with the cap hit held constant and on the
// corrected slopes.
//
// v6.14 (2026-12-21): Thomas's round on the whole chapter (his copies 8574f81, 1f24ed5): the introduction; the season split said
// as games played; two-stage least squares in one paragraph; "Other characteristics" to the one control that meets the rule;
// the sellers and cap dump passages cut, the cap dump cutoffs in Table 3; the conclusion's two clauses cut; Appendix B
// without retained salary ("This isn't a simplifying assumption").
//
// v6.13 (2026-12-21): "market price" renamed "market value" as Thomas accepted it (his copies, 65fc5ae).
//
// v6.12 (2026-12-19; Thomas accepted the rounds on his 23 notes, the conclusion and Gemini's points, then "Accepted, build
// it"): "in expected and realized NPV" wherever the two values are paired; the played-out paragraph cut; the draft-pick
// look-ahead as he left it (no 18.3%); the restricted free agent a player characteristic (Table 3: 13 player, 9 trade);
// the main player rule set up; why a rule, and the chance it guards against; one reporting rule (coefficients with p,
// averages with 95% intervals, standard errors in tables); "received any player" reported as a control meeting the rule;
// the after-2022 verdicts; the conclusion in three paragraphs; his direct edits.
// v6.7 (2026-12-18; his copy ec1b0d6, the rounds of 2026-12-18 afternoon as he left them, and the laptop's numbers.json after
// the four left-out trades were valued, 567 trades): his Section 1 and Section 3 rewrites; Gemini's points he kept; Section 4
// rebuilt on his notes (no limitation paragraph; the plain-averages table removed, as he rejected its move); Sections 5-6's
// pre-read fixes; Appendix A lettered and Appendix B (trade valuation assumptions); the two results that moved with the new
// numbers said as they are: an interval that includes zero (the fully realized trades' slope; the corrected contract slope).
// v6.6 (2026-12-18; Thomas accepted every tracked change of copy 5 and of the main-file rounds, then made his own edits):
// Section 4 merged into "4. What Clubs Overpay For" (a hand-off, then "What counts as a finding" and "Which
// characteristics meet the rule"); 6 and 7 renumbered 5 and 6, the contract section titled "How Fully Clubs Price a
// Contract"; Section 1 rewritten (the window's start for retained salary alone, his wording; "the market price" for the
// price line); the league-price sentence and the one-market-price caveat moved to the conclusion (four caveats); the
// trade-day equation's words upright (m:nor, written after packing); the excluded-trades sentences printed only while
// the window has excluded trades. Left out of his copy: the leftover "also" in the window sentence, and the CapWages
// reference, which the text no longer cites; "reliably" (doc_check's BAN on "reliable") as "consistently".
// v6.5 (2026-12-18; Thomas accepted every edit of "Findings - suggested edits 4.docx"): his rewritten opening and the
// suggested fixes to it; the cap-share paragraph cut, the 2025-26 cap's dollar figure moved to cap* in Section 1; the roadmap
// written for Section 4 merged into Section 5 (the merge itself waits on "Findings - suggested edits 5.docx").
// v6.4 (2026-12-17; Thomas: "Accept all three", on "Findings - suggested edits 3.docx"): the clause checks' range (from
// N.clause_checks, guarded), the sellers' regression described (who_overpaid.py part A), Tables A1 and A2's R-squared
// (N.a_r2) in their notes.
//
// Run:  NODE_PATH=<folder with docx> node 25_TESTS/findings_doc.js   (LINT_OUT=<file.md> writes the prose for the linter)

// v6.16 (2026-12-23; Thomas: "Signed off"): his signed-off chapter carried in. Section 3 shortened (the main player, the
// variables, Table 3); the contract clause defined at its finding, its four checks said to leave out the cap hit; the
// results of Tables 1, 2 and 5 after their tables; Table 6's second row read; "club sides"; the regression on 560 trades
// (Adam Chapie's birthdate, facts_fill.py v1.3), only the 7 three-club trades left out (guarded).
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, AlignmentType, HeadingLevel,
  BorderStyle, ShadingType, Footer, PageNumber, Math: OMath, MathRun, MathSubScript, MathSum, MathRoundBrackets,
} = require("docx");

const ROOT = path.resolve(__dirname, "..");
if (process.env.FINDINGS_NUMBERS && !process.env.DOC_OUT) throw new Error("FINDINGS_NUMBERS is for scratch builds (DOC_OUT) only");
const N = JSON.parse(fs.readFileSync(process.env.FINDINGS_NUMBERS || path.join(ROOT, "30_OUTPUT", "findings_doc", "numbers.json"), "utf8"));
if (!N.pick_lookahead) throw new Error("numbers.json has no pick_lookahead: run findings_numbers.py v1.3");
const OUTFILE = process.env.DOC_OUT || path.join(ROOT, "40_DOCS", "Findings.docx");   // 2026-11-24: renamed by Thomas
// v6.17 (2026-12-23): two rewordings from Thomas's copy saved after his sign-off (the roadmap's fourth step, Section 1's opening).
// v6.18 (2026-12-23): the corrected model's figures; "six" characteristics significant on one value only (two seasons left and
// goaltender join). Thomas's four edited paragraphs of 11:47 are still in his file only.
const VERSION = "findings_doc.js v6.18";
const TEXT = [];
// the thesis hook (thesis_doc.js v1.0): when the combined thesis draft requires this file it first sets
// global.XNPV_THESIS, which renumbers each string for its chapter and sets each heading's level and number. Unset (this
// file run on its own, or required by companion_doc.js), every string and heading is exactly as before.
const TH = global.XNPV_THESIS || null;
const XT = (s) => (TH ? TH.text(s) : s);
const HL = (lvl, text) => (TH ? TH.heading(lvl, text) : { level: lvl === 1 ? HeadingLevel.HEADING_1 : HeadingLevel.HEADING_2, text });

// ---- formatting (as model_doc.js) ------------------------------------------------------------------------------------
const FONT = "Calibri";
const fx = (x, d) => Number(x).toFixed(d);
const f2 = (x) => fx(x, 2), f3 = (x) => fx(x, 3);
const comma = (x) => Number(x).toLocaleString("en-US");
const CAP25M = 95.5;
const K25 = 100 / CAP25M;                                 // $M at the 2025-26 cap -> percent of it
const sg = (x, d = 2) => `${x < 0 ? "-" : "+"}${fx(Math.abs(x), d)}`;
const sh = (x, d = 2) => `${x < 0 ? "-" : ""}${fx(Math.abs(x * K25), d)}%`;          // a $M value as a share, "1.69%"
const shc = (x, d = 2) => `${sh(x, d)} of the cap`;
// a p-value that rounds to 0.050 is printed to four decimals, so the reader sees its side of the 5% line (2026-12-23)
const p3 = (p) => fx(p, p >= 0.0495 && p < 0.0505 + 1e-9 ? 4 : 3);
const pq = (p) => (p < 0.0005 ? "p < 0.001" : `p = ${p3(p)}`);
const pv = (p) => (p < 0.0005 ? "<0.001" : p3(p));
const pct = (x, d = 1) => `${fx(100 * x, d)}%`;
const ci = (lo, hi, k = K25) => `[${sg(lo * k)}, ${sg(hi * k)}]`;
// a coefficient cell: share of the cap (standard error) [p]
const cc = (t) => `${sg(t[0] * K25)} (${f2(t[1] * K25)})\n[${pv(t[2])}]`;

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
  const L = (x) => (Array.isArray(x) && !["_", "sum", "()"].includes(x[0]) ? x : [x]);
  return pieces.map((x) => {
    if (!Array.isArray(x)) return new MathRun(x);
    if (x[0] === "()") return new MathRoundBrackets({ children: mathKids(x[1]) });
    if (x[0] === "_") return new MathSubScript({ children: mathKids(L(x[1])), subScript: mathKids(L(x[2])) });
    if (x[0] === "sum") return new MathSum({ children: mathKids(x[2]), subScript: mathKids(L(x[1])) });
    throw new Error(`EQ piece ${x[0]}`);
  });
}
function mathText(pieces) {
  const L = (x) => (Array.isArray(x) && !["_", "sum", "()"].includes(x[0]) ? x : [x]);
  return pieces.map((x) => (!Array.isArray(x) ? x : (x[0] === "_" ? `${mathText(L(x[1]))}_${mathText(L(x[2]))}` : (x[0] === "()" ? `(${mathText(x[1])})` : `Σ_${mathText(L(x[1]))} ${mathText(x[2])}`)))).join("");
}
const EQ = (pieces) => { TEXT.push(mathText(pieces)); return new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 100, after: 140 }, children: [new OMath({ children: mathKids(pieces) })] }); };
const SUB = (b, i) => ["_", b, i];

const TABS = ["s2", "assets", "vars", "find", "rep", "price", "A1"];   // v6.11: the asset classes (Table 2); A2 removed with the any player rule
const APPX = { A1: "A1" };
const tn = (k) => (APPX[k] ? APPX[k] : String(TABS.indexOf(k) + 1));
const T = (k) => `Table ${tn(k)}`;
const TT = (k, title) => tag(TITLE(`${T(k)}. ${title}`), "start");
const border = { style: BorderStyle.SINGLE, size: 4, color: "C9C8C3" };
const borders = { top: border, bottom: border, left: border, right: border };
function TABLE_(header, rows, widths, numeric = [], size = 16) {
  const tot = widths.reduce((a, b) => a + b, 0);
  if (tot > 9660) throw new Error(`table too wide: ${tot}`);
  const cell = (text, i, head, kp) => new TableCell({
    borders, width: { size: widths[i], type: WidthType.DXA },
    shading: head ? { fill: "EFEEEA", type: ShadingType.CLEAR, color: "auto" } : undefined,
    margins: { top: 40, bottom: 40, left: 70, right: 70 },
    children: String(text).split("\n").map((line) => new Paragraph({ keepNext: kp,
      alignment: numeric.includes(i) ? AlignmentType.RIGHT : AlignmentType.LEFT, children: runs(line, { size, bold: !!head }) })),
  });
  return new Table({ width: { size: tot, type: WidthType.DXA }, columnWidths: widths,
    rows: [new TableRow({ tableHeader: true, children: header.map((t, i) => cell(t, i, true, true)) }),
      ...rows.map((r, j) => new TableRow({ cantSplit: true, children: r.map((t, i) => cell(t, i, false, j < rows.length - 1)) }))] });
}

// ---- numbers -------------------------------------------------------------------------------------------------------------
const S2 = N.s2, R = N.reg, MR = "main player rule";   // v6.11: the any player rule removed
const O = ["trade-day grade", "realized value, WAR", "realized value, seasons played"];   // v6.0: Game Value removed (Thomas, with Karl)
const r_ = (rule, col, o = 0) => R[rule][col][O[o]];
const REP = N.replication, S4 = N.s4;
const isFinding = (rule, col) => { const a = r_(rule, col, 0), b = r_(rule, col, 1); return a[2] < 0.05 && b[2] < 0.05 && Math.sign(a[0]) === Math.sign(b[0]); };
if (!R[MR].top10) throw new Error("numbers.json has no former top-10 term: run findings_numbers.py v1.4 on one_regression v2.5");
for (const [rule, col] of [[MR, "main_clause"], [MR, "age28"], [MR, "defence"], [MR, "top10"]]) if (!isFinding(rule, col)) throw new Error(`${rule} ${col} is no longer a finding: rewrite Section 4`);   // v6.11: the main player rule only
for (const [rule, col] of [[MR, "goalie"], [MR, "age32"]]) if (isFinding(rule, col)) throw new Error(`${rule} ${col} is now a finding: rewrite Section 4`);

// the companion hook (vv5.3): each table and figure is tagged as it is made; add() collects a titled table or figure
// with its caption, for companion_doc.js ("Figures and Regression Results")
const tag = (x, t) => { x.__cap = t; return x; };
const CAPTION = (text) => tag(CAPTION_(text), "body");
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
add(tag(new Paragraph({ spacing: { after: 40 }, children: [new TextRun({ text: "Findings", bold: true, size: 40, font: FONT })] }), "title"));

// =====================================================================================================================
// OPENING (v6.0: the problem, both counts named, the unit, and a roadmap of the flow chart's steps)
// =====================================================================================================================
add(P(`With each asset valuation model completed, it is now possible to evaluate the efficiency of NHL front offices in trades. The question is whether NHL clubs systematically misprice certain categories of trade, or trades involving certain categories of assets. To answer it, each asset is valued on the trade date by this project's models, using only what was known about it that day. The value of what a club received less the value of what it gave up is its trade-day xNPV. To test whether the models predict value accurately, each traded asset is also valued on what it went on to deliver. This value, summed over what a club received less what it gave up, is the club's realized net present value (realized NPV).`));
add(P(`To test for systematic mispricing, each trade is sorted into categories by its contents (for example, a player's age) or its context (for example, buying at the trade deadline). Each club's trade-day xNPV and realized NPV are then regressed on those categories. If the market prices assets correctly, no category of trade should leave its clubs with a statistically significant pattern of net losses or net gains in both measures. A finding is, therefore, a characteristic that shows such a pattern.`));
// v6.5: the cap-share paragraph cut (Thomas: "At this point we know all this"); its 2025-26 cap figure moved to cap* in Section 1.
add(P(`First, each club's trade-day xNPV and realized NPV are calculated for every trade made from July 1, 2017 to March 28, 2022. Second, the two are compared, because a trade-day value can reveal mispricing only if it predicts what the traded assets went on to deliver. Third, to determine which characteristics clubs misprice, both values are regressed on the characteristics of what each club received and sent away. Fourth, each characteristic is tested against a rule that requires a statistically significant pattern of net loss, or net gain, in both values, since a result in one alone could reflect forecast error or luck. Finally, how fully clubs price a contract is tested, because a club that acquires a player also takes on his contract. The price paid is compared with the contract's two parts, the player's forecasted performance and his cap hit.`));

// =====================================================================================================================
// 1. REALIZED NPV (the flow chart's first Findings box)
// =====================================================================================================================
add(H1("1. Trade-Day and Realized NPV"));
add(P(`The first step is to measure what each club gained or lost in a trade. One measure is not enough for this. The value of a trade on the day it was made shows what a club could expect to receive, while only later performance shows what it would go on to receive. To capture both, each club's side of a trade is judged twice. The first measure is its trade-day xNPV, the models' value on the trade date of what it received less what it gave up. The second is its realized NPV, the value of what those assets went on to deliver. Both are calculated with the project's player, prospect, and draft pick models.`));
add(H2("The trades"));
// v6.7: every trade in the window is valued (findings_refresh.py, 2026-12-18); the sample is all 567, which the text states
if (N.trades_s2 !== 567) throw new Error(`${N.trades_s2} trades in the sample: the text says the window's 567 are all of it`);
add(P(`Calculating trade-day xNPV and realized NPV first requires a sample of trades whose terms are known and whose outcomes have had time to appear. The trades under study are obtained from CapFriendly's trade records, which list each trade's assets and any retained salary (CapFriendly, 2024). Before the 2017-18 league year, however, these records do not consistently state the share of a traded player's cap hit that his former club retained (CapFriendly, 2024). Without that share, the cost taken on by the acquiring club is unknown. The sample, therefore, begins on July 1, 2017.`));
add(P(`The sample must also end early enough for the traded assets to have had time to deliver value. It, therefore, ends on March 28, 2022, four seasons before the most recent season played, and contains all ${N.trades_s2} trades the records list for that period. Later trades, up to March 2026, are obtained from PuckPedia's trade records (PuckPedia, 2026). These are too recent to be part of the main sample, but they can test whether a result holds outside it. Valuing the traded assets also requires simplifying assumptions, which are listed in Appendix B.`));
add(H2("Trade-day xNPV"));
add(P(`With the sample set, the first value to calculate is what each club was expected to gain or lose on the day of the trade. This value rests on what was known about each asset that day, because a club could not act on anything learned later. Each asset is, therefore, valued as of the trade date by the player, draft pick, or prospect model, and that value is its xNPV. A club's trade-day xNPV is the xNPV of what it received less the xNPV of what it gave up:`));
// v6.6: a non-breaking hyphen, the run set upright after packing
add(EQ(["trade\u2011day xNPV = ", ["sum", "a ∈ received", [SUB("xNPV", "a")]], " - ", ["sum", "a ∈ given", [SUB("xNPV", "a")]]]));
add(P(`The sign of this difference shows which way the models judged the trade. A positive trade-day xNPV indicates that the club received more than it gave up, at the models' prices, while a negative value means that it paid too much. Moreover, every value lost by one club in a trade is gained by the other, so the two clubs' trade-day xNPV always sum to zero.`));
add(H2("What each asset delivered"));
add(P(`Trade-day xNPV is only a forecast, so the second value measures what each asset went on to deliver. Each asset is followed after the trade, whichever club held it, because a club that trades an asset away gives up everything it later delivers. That performance is then valued at the same market value as on trade day, and the two clubs’ outcomes are compared again. Three features of traded assets complicate this step. First, a draft pick does not perform itself, so it is linked to the player later selected with it, once its draft has been held. Second, WAR is reported as a full-season total (Bacon, 2026a), which does not show how much of a season each club received. The WAR of a player traded mid-season is, therefore, divided by his games played before and after the trade (NHL, 2026). Third, many traded assets remain under contract or club control after 2025-26, so their value cannot yet be observed in full. Their remaining seasons are re-valued at the 2026-27 valuation season, with the information gained since the trade. This step applies to contracts that run past 2025-26, the remaining club control of drafted players, and all seasons of draft picks and prospects who have not yet reached the NHL.`));
add(P(`An asset's NPV, therefore, has two parts, the seasons already played and the re-valued seasons still to come. Because the salary cap grows over time, a dollar in one season is not comparable with a dollar in another. Each season already played is, therefore, stated at the 2025-26 cap before the two parts are summed:`));   // v6.12: Thomas merged the re-valuation sentences into the paragraph above
add(EQ([SUB("NPV", "a"), " = ", ["sum", "s ≤ 2025-26", [["()", [SUB("V", "as"), " - ", SUB("C", "as")]], " × cap*/", SUB("cap", "s")]], " + ", SUB("R", "a")]));
add(P(`Here V_{as} and C_{as} are season s's value and cost in that season's dollars, cap_{s} is that season's cap, cap* is the 2025-26 cap ($${fx(CAP25M, 1)} million; PuckPedia, 2026), and R_{a} is the asset's re-valued xNPV, for its seasons from 2026-27 on. The value is the player's WAR priced at market value. The cost is his cap hit in a season under contract, and the cost set by his bargaining rights in a season of club control. Restating each season at the 2025-26 cap discounts it at the rate the cap grew. With the NPV of each asset known, a club's side of a trade is calculated in the same way as on trade day. Its realized NPV is the NPV of what it received less the NPV of what it gave up:`));
add(EQ(["realized NPV = ", ["sum", "a ∈ received", [SUB("NPV", "a")]], " - ", ["sum", "a ∈ given", [SUB("NPV", "a")]]]));
add(P(`One limitation of this measure is that part of it remains a forecast. The re-valued portion, R_{a}, makes up ${pct(N.revalued_share)} of the clubs' realized NPV in the regressions below, with both summed in absolute value. Each finding is, therefore, also checked on the seasons played alone.`));

// =====================================================================================================================
// 2. THE MODELS PREDICT TRADES
// =====================================================================================================================
add(H1("2. Trade-Day Values Predict Outcomes"));
add(P(`Each club's side of a trade now has two values, a forecast made on trade day and an outcome observed afterwards. Before any category of trade can be called mispriced, however, the forecast must be shown to predict the outcome. Otherwise, a low trade-day value would say little about whether a club paid too much. ${T("s2")} reports two tests of this. The first is whether the club the models favoured on trade day also had a net gain in realized NPV. The second is how much of the predicted gap appeared. To measure it, realized NPV is regressed on trade-day xNPV by least squares without an intercept, with each club in each trade as one observation. A slope of 1 would mean that the whole gap appeared, while a slope of 0 would mean that none did.`));
if (Math.abs(S2.war.slope[0] - 0.75) > 0.03) throw new Error("the slope is no longer about three-quarters: rewrite");
add(TT("s2", "Trade-day xNPV compared with realized NPV"));
// v6.11: the played-out column removed (Thomas: "the strictly played out trades are very few"); its result is one paragraph
add(TABLE(["", "All trades"],
  [["Favoured club had a net gain", `${pct(S2.war.fav[0])} [${pct(S2.war.fav[1])}, ${pct(S2.war.fav[2])}]`],
   ["Slope of realized NPV on trade-day xNPV", `${f3(S2.war.slope[0])} [${f3(S2.war.slope[1])}, ${f3(S2.war.slope[2])}]`],
   ["R-squared", f3(S2.r2)],
   ["Trades", comma(S2.war.n)]],
  [5600, 3200], [1]));
add(CAPTION(`Trades from July 1, 2017 to March 28, 2022. 95% confidence intervals in square brackets, from resampling whole trades, so that both clubs of a trade are drawn together. R-squared is the squared correlation of trade-day xNPV and realized NPV. p-values are obtained from the same resamples.`));
add(P(`The favoured club had a net gain in ${pct(S2.war.fav[0])} of the ${comma(S2.war.n)} trades (p = ${f3(S2.war.fav[3])}). The estimated slope is ${f3(S2.war.slope[0])}, so about three-quarters of the gap predicted on trade day appears in realized NPV. Trade-day values, therefore, carry real information about outcomes, although much of the variation remains unexplained (R-squared of ${f3(S2.r2)}).`));
// v6.12: the played-out paragraph cut (Thomas: "More evidence this barely matters"); the seasons-played column is the check
// v6.7: each draft's own star value (pick_curve_players.csv, surplus on the star chance through zero, one draft at a time;
// computed 2026-12-18 from pick_curve.py v1.12's players, which the trade fixes do not touch), $M at the 2025-26 cap:
// 2007 14.71, 2008 15.85, 2009 19.39, 2010 13.18, 2011 11.52, 2012 5.25, 2013 15.84, 2014 24.05, 2015 32.47, 2016 24.79, 2017 24.08
const STAR_BY_DRAFT = { 2007: 14.71, 2008: 15.85, 2009: 19.39, 2010: 13.18, 2011: 11.52, 2012: 5.25, 2013: 15.84, 2014: 24.05, 2015: 32.47, 2016: 24.79, 2017: 24.08 };
const _late = [2014, 2015, 2016, 2017].map((y) => STAR_BY_DRAFT[y]), _early = [2007, 2008, 2009, 2010, 2011, 2012, 2013].map((y) => STAR_BY_DRAFT[y]);
if (Math.min(..._late) <= Math.max(..._early)) throw new Error("the 2014-17 drafts are no longer the four highest star values: rewrite");
const AS = S2.assets;
if (!(AS.players[3] >= 0.05 && AS.prospects[3] >= 0.05 && AS.picks[3] < 0.05)) throw new Error("the asset classes' significance changed: rewrite the picks paragraph");
add(P(`A good overall result could still hide a class of asset that the models price poorly, so ${T("assets")} separates the comparison by asset class.`));
// v6.11 (Thomas: "Feels like a trim and a table?"): the three asset classes as a table
add(TT("assets", "Realized NPV less trade-day xNPV, by asset class"));
add(TABLE(["", "Realized NPV less trade-day xNPV, per asset", "Traded assets"],
  [["Players", AS.players], ["Draft picks", AS.picks], ["Prospects", AS.prospects]].map(([lab, a]) => [lab, `${sg(a[0] * K25)} ${ci(a[1], a[2])}, p = ${f3(a[3])}`, comma(a[4])]),
  [3200, 3800, 1800], [1, 2]));
add(CAPTION(`Trades from July 1, 2017 to March 28, 2022. The mean of each traded asset's realized NPV less its trade-day xNPV, as a share of the 2025-26 cap, with its 95% confidence interval in square brackets and its two-sided p-value, both from resampling whole trades.`));
add(P(`Players and prospects did not differ statistically significantly from their trade-day xNPV. Draft picks, however, delivered less than theirs, so a club that received draft picks tends to finish below its trade-day xNPV. Part of this gap has a known source in the star value, which is estimated on all drafts from 2007 to 2017. The stars of the 2014 to 2017 drafts were worth more than those of earlier drafts, which raises the star value applied to every draft pick. The trade-day xNPV of draft picks is, therefore, overstated. As a result, the trade-day loss of a club that paid for a player with draft picks is also overstated. The realized results avoid this problem, because realized NPV values each draft pick by the player selected with it.`));
if (!(N.pick_lookahead.change < 0)) throw new Error("the look-ahead no longer overstates the picks: rewrite");

// =====================================================================================================================
// 3. THE REGRESSION
// =====================================================================================================================
add(H1("3. The Characteristics Tested"));
add(P(`With trade-day xNPV shown to predict realized NPV, the question of which types of trade clubs misprice can now be addressed. The approach is to describe each trade by the characteristics of what each club received and sent away, and to regress both trade-day xNPV and realized NPV on them. A club can receive more than one player, so a single main player is first chosen to represent it. The characteristics are then defined, and each enters the regression as the difference between the two clubs.`));
add(H2("The main player"));
add(P(`A club often receives more than one player, but each player characteristic can take only one value for a club. A rule is, therefore, needed to choose the player who represents each club in each trade. Each characteristic is taken from the main player received, the one with the highest cap hit, because he is usually the player who motivates the trade or around whom it is centred. For example, a club whose main player received was 29 is counted as having traded for a player aged 28 to 31. The regressions cover ${comma(2 * N.reg_n)} club sides, two for each of the ${comma(N.reg_n)} trades, with ${N.clubs_two_plus} of them (about ${Math.round(100 * N.clubs_two_plus / (2 * N.reg_n))}%) having received two or more players. Characteristics of the trade, such as buying at the deadline, do not depend on the rule.`));
add(H2("The variables"));
add(P(`The two clubs in a trade cannot enter the regression as separate observations. One club's gain is the other's loss, so doing so would count each trade twice. Each trade, therefore, enters once, from the side of the club that comes first alphabetically, an order unrelated to how the trade turned out. Each characteristic must then compare the two sides, which is done with a difference variable, the first club's value less the second club's. A dummy variable equals 1 if only the first club receives the characteristic, −1 if only the second club receives it, and 0 if both or neither do. A continuous variable, such as recent production, is the value the first club receives less the value it sends away. The first club's trade-day xNPV, or its realized NPV, is then regressed on the difference variables:`));
add(EQ([SUB("y", "i"), " = ", ["sum", "j", [SUB("β", "j"), SUB("x", "ij")]], " + ", SUB("ε", "i")]));
add(P(`Here y_{i} is the value for the first club in trade i, x_{ij} is difference variable j, and ε_{i} is the error term. Each coefficient β_{j} measures how much more a club gains, as a share of the cap, when it receives characteristic j and the other club does not, holding the other characteristics constant. The regression has no intercept, because a club should not gain on average merely by coming first alphabetically. It is estimated by ordinary least squares with robust standard errors. The ${N.trades_s2 - N.reg_n} three-club trades in the sample are excluded, since difference variables require two opposing sides.`));
// v6.16: the window has 7 three-club trades (trades.db); until 2026-12-23 one two-club trade was also left out, and this line counted it as a three-club one
if (N.trades_s2 - N.reg_n !== 7) throw new Error(`${N.trades_s2 - N.reg_n} trades left out of the regression, not the 7 three-club ones: a two-club trade is missing`);
add(P(`The characteristics tested are ones on which a club could plausibly misjudge a player or be pressured into a poor price. Thirteen describe the player received, where the risk is misjudgment of the player, and nine describe the circumstances of the trade, where the risk is circumstantial pressure surrounding the clubs in the trade or the timing of the trade. One further variable marks whether the club received any player, which is needed because a club that received none has every player characteristic at 0. ${T("vars")} lists all 23 and how each is measured.`));
add(TT("vars", "The 23 difference variables"));
add(TABLE(["Difference variable", "Describes", "Measured as"], [
  ["Aged 28 to 31", "Player received", "Dummy variable, compared with 27 or under"],
  ["Aged 32 or over", "Player received", "Dummy variable, compared with 27 or under"],
  ["Defenceman", "Player received", "Dummy variable, compared with a forward"],
  ["Goaltender", "Player received", "Dummy variable, compared with a forward"],
  ["A contract clause (no-trade or no-move)", "Player received", "Dummy variable"],
  ["Signed as an unrestricted free agent", "Player received", "Dummy variable"],
  ["Two seasons left", "Player received", "Dummy variable, compared with one"],
  ["Three or more seasons left", "Player received", "Dummy variable, compared with one"],
  ["Former top-10 draft pick", "Player received", "Dummy variable"],
  ["Recent production", "Player received", "WAR weighted 50/30/20 over his three most recent seasons"],
  ["Production above the forecast", "Player received", "Recent production less the models' forecast for the season of the trade, in WAR"],
  ["Games share", "Player received", "Share of games played in the most recent season"],
  ["A restricted free agent in his final contract season", "Player received", "Dummy variable"],   // v6.12: moved from the trade group
  ["Sold a player for just draft picks and prospects", "Trade", "Dummy variable"],
  ["Higher in the standings, 14 days before the deadline", "Trade", "Dummy variable"],
  ["Higher in the standings, earlier in the season", "Trade", "Dummy variable"],
  ["Received a rental", "Trade", "Dummy variable (a player in the final season of his contract, due to become an unrestricted free agent, traded during the season)"],
  ["Retained salary", "Trade", "Dummy variable (the club kept part of the salary of the main player it traded away)"],
  ["Received one asset for two or more", "Trade", "Dummy variable"],
  ["Was paid to take on a contract to clear cap", "Trade", "Dummy variable (the other club sent a cap hit of $2.5 million or more with a draft pick or prospect, and took back no cap hit of $1 million or more)"],
  ["A new general manager sold his predecessor's contract", "Trade", "Dummy variable"],
  ["Received only draft picks in rounds 6 and 7", "Trade", "Dummy variable"],
  ["Received any player", "Both", "Dummy variable"]], [3600, 1500, 4500], [], 15));
add(CAPTION("Each characteristic enters as the first club's value less the other club's. A dummy variable compares the characteristic with the group named in the last column; a continuous variable enters in its own unit."));

// =====================================================================================================================
// 4. WHAT CLUBS OVERPAY FOR (v6.6: the rule and the old Section 5, merged; Thomas, "Merge as proposed")
// =====================================================================================================================
add(H1("4. What Clubs Overpay For"));
add(P(`With the regression set up, it is estimated on trade-day xNPV and on realized NPV, which gives each characteristic two coefficients. The remaining question is which of these coefficients show that clubs misprice a characteristic. A coefficient can be statistically significant for other reasons, so a rule is set before the results are read. Once the rule is in place, the characteristics that meet it are examined.`));
add(H2("What counts as a finding"));
add(P(`A characteristic is a finding only if its coefficient is statistically significant at the 5% level, with the same sign, in both the trade-day xNPV and realized NPV regressions. Both are required because a result in one alone has another plausible explanation. A result on trade day alone could be forecast error, where a club paid a fair price for an asset the models misvalued, whereas a result in realized NPV alone could be luck after the trade. A mispricing by clubs should appear in both, so a coefficient that is significant in only one is not a finding.`));
add(P(`A characteristic that meets this rule still carries two risks, and each is checked. The first risk is that the result rests on the models' view of seasons not yet played. To address it, realized NPV is recomputed on the seasons played through 2025-26 alone, with nothing re-valued. The second risk is chance, since 23 characteristics are tested. If clubs priced every characteristic correctly, about one of the 23 would still be statistically significant at the 5% level in a single regression. Requiring a pattern in both regressions lowers that risk. As a further check, the regression is run on the trades after March 2022, which it was not estimated on, where a chance result is unlikely to appear again.`));
// v6.7: the limitation paragraph cut (Thomas; the conclusion's caveats carry it)

// =====================================================================================================================
// 4 (continued). WHICH CHARACTERISTICS MEET THE RULE
// =====================================================================================================================
add(H2("Which characteristics meet the rule"));
// v6.7: the plain-averages paragraph and table removed (Thomas rejected their move after the findings table)
add(P(`Applying the rule leaves four characteristics of the main player, shown in ${T("find")}. They are a contract clause (no-trade or no-move), an age of 28 to 31, playing defence, and being a former top-10 draft pick. All four coefficients are negative, which means that a club receiving such a player had a net loss in trade-day xNPV and a larger net loss in realized NPV.`));
for (const [rule, col] of [[MR, "main_clause"], [MR, "age28"], [MR, "defence"], [MR, "top10"]]) if (!(r_(rule, col, 1)[0] < r_(rule, col, 0)[0] && r_(rule, col, 0)[0] < 0)) throw new Error(`${col}: no longer a larger net loss in realized NPV`);
add(TT("find", "The findings: the club that received the player"));
const FROW = [["A player with a contract clause", "main_clause"], ["A player aged 28 to 31", "age28"], ["A defenceman", "defence"], ["A former top-10 draft pick", "top10"]];   // v6.11: the any-player rows and the Rule column removed
add(TABLE(["Club received", "Trade-day xNPV", "Realized NPV", "Realized NPV, seasons played"],
  FROW.map(([lab, col]) => [lab, ...O.map((o) => cc(R[MR][col][o]))]),
  [3600, 2000, 2000, 2000], [1, 2, 3]));
add(CAPTION(`Coefficients of the regression in Section 3, as a share of the 2025-26 cap (robust standard error) [two-sided p-value], ${comma(N.reg_n)} two-club trades from July 2017 to March 2022, every other characteristic held constant. A negative coefficient means the club that received the player had a net loss. The full regression is in ${T("A1")}.`));
add(H2("Players with a contract clause"));
const CP = N.clause_profile, CH = N.clause_cap_held;
add(P(`The first finding concerns players with a contract clause, which is a term a player negotiates into his contract. A no-trade clause limits his club’s ability to trade him without his consent. A no-move clause also prevents his club from placing him on waivers or sending him to the minor leagues without his consent (NHL and NHLPA, 2013, Article 11.8). A club that received a main player with either clause had net losses of ${sh(-r_(MR, "main_clause", 0)[0])} of the cap in trade-day xNPV and ${sh(-r_(MR, "main_clause", 1)[0])} in realized NPV, and the result holds on the seasons played. A contract clause is not bad value in itself, but it may mark the kind of player that clubs tend to overpay. Only a player eligible for unrestricted free agency may have a clause (NHL and NHLPA, 2013, Article 11.8(a)), and he must have the leverage to negotiate it. The players who carry one are, therefore, established veterans. They are ${fx(CP.age[0], 1)} years old on average, compared with ${fx(CP.age[1], 1)} for other main players, and have career WAR of ${fx(CP["career WAR"][0], 1)}, compared with ${fx(CP["career WAR"][1], 1)}. One reading is that clubs pay for the reputation such a player has built, and that his performance after the trade falls short of it.`));
const CKV = Object.values(N.clause_checks);
if (CKV.length !== 4 || CKV.some((c) => [O[0], O[1]].some((o) => !(c[o][2] < 0.05 && c[o][0] < 0)))) throw new Error("a clause check is no longer negative and significant: rewrite");
const CKR = (i) => { const v = CKV.map((c) => c[O[i]][0] * K25); return `${sg(Math.max(...v))}% and ${sg(Math.min(...v))}%`; };
if (!(CH.net_M[2] >= 0.05 && CH.out_net_M[2] < 0.05)) throw new Error('the clause with the cap hit held constant: rewrite (Section 4 and the conclusion say it no longer meets the rule)');
add(P(`An obvious objection is that these players are also expensive, so the finding could be the cap hit in disguise. Their cap hit averages $${fx(CP["cap hit, $M"][0], 2)} million a season, compared with $${fx(CP["cap hit, $M"][1], 2)} million for other main players. To separate the two, the main player's cap hit is held constant. The trade-day overpayment then declines from ${sh(-r_(MR, "main_clause", 0)[0])} to ${sh(-CH.net_M[0])} of the cap and is no longer statistically significant (p = ${f3(CH.net_M[2])}), which suggests that the overpayment is largely the cap hit itself. The realized loss, however, remains (${shc(CH.out_net_M[0])}, ${pq(CH.out_net_M[2])}). With the cap hit held constant, the clause, therefore, no longer meets the finding rule.`));
add(P(`Four further checks return to the original regression, without the cap hit, to test other explanations. Three hold constant the player's career WAR, his best season, or both, and the fourth leaves out the trades that cleared cap. The finding holds in all four. The clause coefficient stays between ${CKR(0)} of the cap in trade-day xNPV and between ${CKR(1)} in realized NPV, statistically significant at the 5% level in each.`));
add(P(`A final consideration is that a clause limits where a player can be traded. Some trades may have been forced by the player who held it, which weakens his club's negotiating position. This would lower the price the acquiring club paid, so the overpayment would, if anything, be understated.`));
add(H2("Players aged 28 to 31"));
if (r_(MR, "age32", 0)[2] < 0.05 || r_(MR, "age32", 1)[2] < 0.05) throw new Error("age 32 or over is now significant on a measure: rewrite");
add(P(`The second finding concerns age. A club that received a main player aged 28 to 31 had net losses of ${sh(-r_(MR, "age28", 0)[0])} of the cap in trade-day xNPV and ${sh(-r_(MR, "age28", 1)[0])} in realized NPV, compared with a player 27 or under. A natural explanation is decline. While clubs know that players decline with age, they may not predict well which players will decline and how quickly. Age alone would suggest a larger loss for players 32 or over, a separate variable in the regression. These players, however, show no statistically significant loss (${sh(r_(MR, "age32", 0)[0])} of the cap in trade-day xNPV, p = ${f3(r_(MR, "age32", 0)[2])}; ${sh(r_(MR, "age32", 1)[0])} in realized NPV, p = ${f3(r_(MR, "age32", 1)[2])}). One reading is that players still in the league at 32 have shown that they age well. A club acquiring one is, therefore, less uncertain about the seasons ahead than a club acquiring a 29-year-old. Shorter contracts are unlikely to explain the gap between the two age groups. Older players are often on shorter contracts, which would limit a club’s loss, but the regression holds the seasons left on the contract constant.`));
add(H2("Defencemen"));
add(P(`The third finding concerns defencemen. A club that received a defenceman as its main player had net losses of ${sh(-r_(MR, "defence", 0)[0])} of the cap in trade-day xNPV and ${sh(-r_(MR, "defence", 1)[0])} in realized NPV, compared with a forward. The first explanation to rule out is that defencemen fell short of their forecasts. Traded defencemen met them across games played, ice time, and each component of WAR (${sg(N.def_war[0])} WAR a season [${sg(N.def_war[1])}, ${sg(N.def_war[2])}]). The clubs acquiring them also finished where their trade-day xNPV predicted (realized NPV less trade-day xNPV of ${shc(N.def_side[0])} ${ci(N.def_side[1], N.def_side[2])}). The larger realized coefficient is partly a matter of comparison, since the regression measures defencemen compared with forwards. Clubs acquiring forwards exceeded their trade-day xNPV (+${shc(N.fwd_side[0])} ${ci(N.fwd_side[1], N.fwd_side[2])}). The trade-day loss, on the other hand, arises from the price paid. Clubs paid ${sh(-r_(MR, "defence", 0)[0])} of the cap more for defencemen than for forwards of the same forecasted value. The market value already places a premium on a defenceman's forecasted win, estimated from what clubs pay defencemen in contracts. Clubs, therefore, paid more for defencemen in trades than the contract market does.`));
// v6.8: the former top-10 draft pick, a finding (v6.11: the main player rule only)
if (!(r_(MR, "top10", 2)[2] < 0.05 && r_(MR, "top10", 2)[0] < 0)) throw new Error("the former top-10 pick no longer holds on the seasons played: rewrite");
add(H2("Former top-10 draft picks"));
add(P(`The fourth finding concerns draft pedigree. A club that received a main player who was a former top-10 draft pick had net losses of ${sh(-r_(MR, "top10", 0)[0])} of the cap in trade-day xNPV and ${sh(-r_(MR, "top10", 1)[0])} in realized NPV, compared with a lower drafted or undrafted player. The result also holds on the seasons played. A top-10 draft position marks a player as one of the most highly regarded of his draft, and that reputation can follow him after his draft years. This suggests two readings. First, clubs may pay for the reputation beyond the performance the models forecast. Second, they may pay for a pedigree the player has not yet lived up to, expecting him to do so with their club.`));
add(H2("The trades after March 2022"));
const rp = (k, o) => REP[k][O[o]];
add(P(`All four findings were estimated on the same trades, so the remaining question is whether they recur on trades outside the estimation sample. To answer it, the same regression is run on the ${comma(N.replication_n)} two-club trades from June 2022 to March 2026 (${T("rep")}). One caution applies to the results. These trades have had at most four seasons to deliver value, so most of their realized NPV is re-valued and trade-day xNPV is the better measure for them.`));
// v6.8: the former top-10 pick's pattern after 2022, as the sentence above states it
// v6.10: every after-2022 claim in the sentence above, guarded (Thomas, "Add the row": the any-rule defenceman in Table 4)
const RPv = (k) => { const x = N.replication_full[k]; if (!x) throw new Error(`${k}: no after-2022 row (needs findings_numbers v1.5)`); return [x[O[0]][2] < 0.05, x[O[1]][2] < 0.05]; };
for (const k of ["main player rule|age28"]) if (RPv(k).join() !== "true,true") throw new Error(`${k} after 2022: no longer holds on both`);
for (const k of ["main player rule|main_clause"]) if (RPv(k).join() !== "true,false") throw new Error(`${k} after 2022: no longer trade-day only`);
for (const k of ["main player rule|defence"]) if (RPv(k).join() !== "false,false") throw new Error(`${k} after 2022: now holds on a measure`);
for (const k of ["main player rule|top10"]) { const x = N.replication_full[k]; if (!x || !(x[O[0]][2] >= 0.05 && x[O[1]][2] < 0.05)) throw new Error(`${k} after 2022 is no longer realized-only: rewrite`); }
add(TT("rep", "The findings on the trades after March 2022"));
add(TABLE(["Club received", "Trade-day xNPV", "Realized NPV"],   // v6.11: the any-player rows and the Rule column removed
  [["A player with a contract clause", "main player rule|main_clause"], ["A player aged 28 to 31", "main player rule|age28"], ["A defenceman", "main player rule|defence"], ["A former top-10 draft pick", "main player rule|top10"]]
    .map(([lab, k]) => [lab, cc(N.replication_full[k][O[0]]), cc(N.replication_full[k][O[1]])]),
  [4400, 2500, 2500], [1, 2]));
add(CAPTION(`The regression of Section 3 on ${comma(N.replication_n)} two-club trades from June 10, 2022 to March 13, 2026; share of the 2025-26 cap (robust standard error) [two-sided p-value].`));
add(P(`With that caution in mind, the four findings can be ranked. The age 28 to 31 finding holds in both measures, so it is the strongest. The contract clause finding and the former top-10 draft pick finding hold in one measure each. Of these two, the clause finding is the stronger, since it holds in trade-day xNPV, while the draft pick finding holds only in realized NPV. The defenceman finding holds in neither and is the one most likely to have met the rule by chance.`));
add(H2("Other characteristics"));   // v6.11: merged (Thomas: "Merge and shorten?"); the 18-groups test cut
const sig = (t) => t[2] < 0.05;
// every characteristic not a finding, in Table A1's order: which are significant on trade day alone, in realized NPV alone, or neither
const OTHER = ["goalie", "age32", "ufa", "left2", "left3", "trailing_war", "rep_gap", "gp_share_last", "t_futures", "t_deadline_buyer", "t_other_buyer", "t_rental", "m_retained", "t_single", "t_dump", "t_newgm", "m_rfa", "t_late"];
// "received any player" (recv) is left out: it is the control for a club that received no player, positive and significant on both
// measures in the v1.5 numbers; the sentence below speaks of the player and the trade only (put to Thomas, 2026-12-18)
if (!(sig(R[MR].recv[O[0]]) && sig(R[MR].recv[O[1]]))) throw new Error("recv no longer significant on both: the scoping note on it is stale");
const TDONLY = OTHER.filter((c) => sig(R[MR][c][O[0]]) && !sig(R[MR][c][O[1]])), REONLY = OTHER.filter((c) => !sig(R[MR][c][O[0]]) && sig(R[MR][c][O[1]]));
OTHER.forEach((c) => { if (sig(R[MR][c][O[0]]) && sig(R[MR][c][O[1]])) throw new Error(`${c} meets the finding rule: rewrite`); });
// exactly these six since 2026-12-23 (2012-13 at 48 games): four on trade day alone, goaltender and the games share in realized NPV alone
if (TDONLY.join() !== "left2,left3,t_single,t_dump") throw new Error(`trade day alone is now ${TDONLY}: rewrite the paragraph`);
if (REONLY.join() !== "goalie,gp_share_last" || !(R[MR].gp_share_last[O[1]][0] < 0)) throw new Error(`realized NPV alone is now ${REONLY}: rewrite the paragraph`);
const RV_ = R[MR].recv;
if (!(RV_[O[0]][0] > 0 && RV_[O[1]][0] > 0)) throw new Error("received any player: no longer a net gain on both measures; rewrite");
if (TDONLY.length + REONLY.length !== 6) throw new Error('"six" characteristics significant on one value only: rewrite');
add(P(`With the four findings examined, the other variables in the regression remain. One of them, a control, also meets the finding rule. A club that received any player, rather than only draft picks and prospects, had a net gain of ${sh(RV_[O[0]][0])} of the cap in trade-day xNPV and ${sh(RV_[O[1]][0])} in realized NPV. The variable was included because a club receiving no player has every player characteristic at 0, not because it was expected to be mispriced. Its realized gain is consistent with the draft picks' shortfall in Section 2, while its trade-day gain has no tested explanation. None of the remaining characteristics meets the rule, and six are statistically significant in only one of the two regressions (${T("A1")}).`));
add(H2("No change over time"));
const TR = N.trend;
add(P(`The findings average over five seasons, which raises the question of whether pricing changed during that time. To test this, the size of the gap between the two clubs in a trade is compared across seasons. The gap is one club's net gain, which equals the other club's net loss. From 2017-18 to 2021-22, the gap in trade-day xNPV changed by ${sh(TR["trade-day grade"][0], 3)} of the cap a season (p = ${f3(TR["trade-day grade"][2])}), and the gap in realized NPV by ${sh(TR["realized value, WAR"][0], 3)} (p = ${f3(TR["realized value, WAR"][2])}). Neither change is statistically significant. This result does not show that pricing was stable, only that no change was detected.`));
if (TR["trade-day grade"][2] < 0.05 || TR["realized value, WAR"][2] < 0.05) throw new Error("a change over time is now significant: rewrite");

// =====================================================================================================================
// 5. HOW FULLY CLUBS PRICE A CONTRACT
// =====================================================================================================================
add(H1("5. How Fully Clubs Price a Contract"));
add(P(`The findings show which trades lose value, and the contract clause results point to the cap hit as one source (Section 4). This raises a broader question, which is how fully clubs price a contract. A club that acquires a player also takes on his contract, which has two parts. The first is the value of the player's forecasted performance over the rest of club control, which the club should pay for. The second is the present value of his cap hit over the seasons of his contract, which the club should be compensated for. To test whether both happen, the price of the main player must first be defined. It is the xNPV of everything a club gave up less the xNPV of everything else it received. That price is then regressed on the two parts:`));
add(EQ([SUB("price", "i"), " = a + b × ", SUB("performance value", "i"), " + c × ", SUB("cap cost", "i"), " + ", SUB("ε", "i")]));
add(P(`Here price is as defined above, performance value is the xNPV of his forecasted performance over the rest of club control, cap cost is the present value of his cap hit over his contract, a is the intercept, b and c are the coefficients on the two parts, and ε is the error. In a market that priced contracts fully, b would equal 1 and c would equal −1, so a club would pay $1 more for each $1 of performance value and $1 less for each $1 of cap cost. The regression is estimated by ordinary least squares on the ${comma(S4.forecast.n)} club sides that received a player under contract in the trades from July 2017 to March 2026 and whose price and realized NPV are both measured. Trades after March 2022 can be included because the regression needs only the trade-day price and, for the correction below, the seasons played through 2025-26. Standard errors are clustered by trade, because both clubs of a trade can enter the regression.`));
add(P(`This regression has one known problem, which would make clubs appear to price performance less than they do. Performance value is the models' estimate, and clubs pay for the player, not for the models' errors about him. Those errors, therefore, bias the slope toward zero. To correct for this, only the part of the estimate that the player's later performance confirms is used, a method known as two-stage least squares. In the first stage, the models' estimate is regressed on what the contract delivered in the seasons played through 2025-26 (the instrument) and on the cap cost. In the second, the price is regressed on the fitted value from the first stage and on the cap cost. If the models' errors alone held the slope below 1, the corrected slope would be close to 1. One concern remains in the other direction. Clubs may know information about a player that the models do not, which could raise both the price and what the contract delivers. The corrected slope is, therefore, if anything, an overstatement of how fully clubs price a contract. Table 6 gives both slopes under each measure of performance value.`));
add(TT("price", "How much the price paid for a player moves with each part of his contract"));
add(TABLE(["Performance value measured by", "Per $1 of performance value", "Per $1 of cap cost"],
  [["The models' forecast on trade day", S4.forecast], ["What the contract delivered in the seasons played", S4.played], ["The forecast, corrected for its error (two-stage least squares)", S4.iv]]
    .map(([lab, s]) => [lab, `${sg(s.perf[0])} (${f2(s.perf[1])})\n[${pv(s.perf[2])}]`, `${sg(s.cost[0])} (${f2(s.cost[1])})\n[${pv(s.cost[2] === null ? 2 * (1 - 0.5 * (1 + erf(Math.abs(s.cost[0] / s.cost[1]) / Math.SQRT2))) : s.cost[2])}]`]),
  [4600, 2500, 2500], [1, 2]));
add(CAPTION(`${comma(S4.forecast.n)} club sides, every trade from July 2017 to March 2026; coefficient (standard error) [two-sided p-value]; standard errors clustered by trade, and for the two-stage row, standard errors and p-values from resampling whole trades. The first stage of the two-stage regression has a coefficient of ${f2(S4.iv.first[0])} (t = ${fx(S4.iv.first[1], 1)}). Each regression has an intercept.`));
// v6.7: the corrected slope's interval may reach below zero (the laptop's run: -0.005, p = 0.055); then it is said
const IVLO = S4.iv.perf_ci[0], IVHI = S4.iv.perf_ci[1];
if (!(IVHI < 1)) throw new Error("the corrected slope's interval reaches 1: rewrite");
const IVCI = `(${IVLO < 0 && IVLO > -0.005 ? fx(IVLO, 3) : f2(IVLO)} to ${f2(IVHI)})`;
// v6.7 (Thomas, 2026-12-18, "sure"): the significant result first (well below full value, the interval excludes 1), the 40%
// as a point estimate, and the corrected slope's test against zero said whichever way it falls
const IVP = S4.iv.perf[2], CVP = S4.iv.cost[2];
if (!(S4.played.perf[0] < S4.forecast.perf[0] && S4.played.cost[0] > S4.forecast.cost[0])) throw new Error('Table 6, second row: no longer closer to zero than the first: rewrite');
if (!(IVP >= 0.05 && CVP < 0.05 && S4.iv.perf[0] > S4.forecast.perf[0])) throw new Error('the corrected slopes: rewrite the paragraph after Table 6');
add(P(`On the models' forecast, the price rises by only ${f2(S4.forecast.perf[0])} for each $1 of performance value and declines by only ${f2(-S4.forecast.cost[0])} for each $1 of cap cost. Measured by what the contract delivered in the seasons played, both slopes are closer to zero, at ${f2(S4.played.perf[0])} and ${sg(S4.played.cost[0])}. This is expected, because what a contract delivers includes luck that no club could price on trade day. The third row shows that the models' errors explain only part of the low response to the forecast. The corrected performance slope rises only to ${f2(S4.iv.perf[0])}, and its 95% interval ${IVCI} excludes 1. This estimate is imprecise, however, and is not statistically different from zero at the 5% level (p = ${f3(IVP)}). The corrected cap cost slope is ${sg(S4.iv.cost[0])}, statistically significant at the 5% level (p = ${f3(CVP)}). On these estimates, clubs pay about ${Math.round(100 * S4.iv.perf[0])} cents for each dollar of a contract's performance value and are compensated about ${Math.round(-100 * S4.iv.cost[0])} cents for each dollar of its cap cost. In other words, a contract worth 1% of the cap more than another commands about 0.4% of the cap more in return.`));
// v6.14: "Clubs selling players for draft picks and prospects" and "Cap dumps" cut (Thomas: "Does this add any value really"); neither
// meets the finding rule in the regression. Their figures stay in numbers.json (sellers, sellers_cap_held, dumps, cap_space_price).

// =====================================================================================================================
// 7. CONCLUSION (v6.0: in place of the Discussion and the closing list of limitations; each limitation now sits where its
// choice is made, and the main ones are recalled here)
// =====================================================================================================================
add(H1("6. Conclusion"));
for (const [rule, col] of [[MR, "main_clause"], [MR, "age28"], [MR, "defence"], [MR, "top10"]]) if (!(r_(rule, col, 2)[2] < 0.05 && r_(rule, col, 2)[0] < 0)) throw new Error(`${col}: no longer holds on the seasons played; the conclusion says each does`);
add(P(`Clubs overpay for four characteristics of the main player they receive. The net losses, as shares of the cap in trade-day xNPV and realized NPV, are ${sh(-r_(MR, "main_clause", 0)[0])} and ${sh(-r_(MR, "main_clause", 1)[0])} for a contract clause, ${sh(-r_(MR, "age28", 0)[0])} and ${sh(-r_(MR, "age28", 1)[0])} for an age of 28 to 31, ${sh(-r_(MR, "top10", 0)[0])} and ${sh(-r_(MR, "top10", 1)[0])} for a former top-10 draft pick, and ${sh(-r_(MR, "defence", 0)[0])} and ${sh(-r_(MR, "defence", 1)[0])} for a defenceman. All four hold on the seasons played alone, although the trade-day loss on a contract clause is largely the player's cap hit. On the trades after March 2022, however, only age 28 to 31 holds in both measures, and the defenceman finding holds in neither. Age is, therefore, the most robust of the four findings and the defenceman finding the least.`));
add(P(`These findings rest on the models' trade-day values, which predict realized NPV. The favoured club had a net gain in realized NPV in ${pct(S2.war.fav[0])} of trades, and about three-quarters of the predicted gap appeared. The contract regression adds a broader result, which is that clubs price a contract well under its full value, an estimated ${Math.round(100 * S4.iv.perf[0])}% of its performance value. One reading connects the four findings. In each, clubs paid for something the models' forecast does not price, namely a veteran's reputation, past performance that age puts at risk, a draft pedigree, or more than the premium the market value already gives a defenceman.`));
add(P(`Four caveats qualify these conclusions. First, realized NPV is partly forecasted, since ${pct(N.revalued_share)} of it arises from re-valued seasons, although every finding holds on the seasons played alone. Second, both values price performance at the same market value, so an error in that price for some kind of player would appear as an overpayment on both measures. Third, each asset is valued at its market value rather than at its worth to a particular club, so a contender's need for a defenceman is not valued. Fourth, only completed trades are observed, and a club may trade on a characteristic only when it knows more than the models do.`));

// =====================================================================================================================
// APPENDIX
// =====================================================================================================================
add(H1("References"));
["Bacon, P. (2026a). WAR methodology. HockeyStats.com. https://hockeystats.com/methodology/war",
 "CapFriendly (2024). NHL trade tracker, retrieved in 2026 through the Internet Archive. https://www.capfriendly.com",
 "NHL (2026). NHL game records: game logs and shifts, 2017-18 to 2025-26. https://www.nhl.com",
 "NHL and NHLPA (2013). Collective Bargaining Agreement between the National Hockey League and the National Hockey League Players' Association.",
 "PuckPedia (2026). NHL contracts and trades. https://puckpedia.com"].forEach((x) => add(P(x)));

add(H1("Appendix A. Full Regression Results"));
const AROW = [["Aged 28 to 31", "age28", "any_age28"], ["Aged 32 or over", "age32", "any_age32"], ["Defenceman", "defence", "any_defence"], ["Goaltender", "goalie", "any_goalie"],
  ["A contract clause (no-trade or no-move)", "main_clause", "any_clause"], ["Signed as an unrestricted free agent", "ufa", "any_ufa"], ["Two seasons left", "left2", "any_left2"], ["Three or more seasons left", "left3", "any_left3"],
  ["Former top-10 draft pick", "top10", "any_top10"], ["Recent production, each WAR", "trailing_war", "avg_war"], ["Production above the forecast, each WAR", "rep_gap", "avg_gap"], ["Games share, all games compared with none", "gp_share_last", "avg_gs"],
  ["A restricted free agent in his final contract season", "m_rfa", "a_rfa"],   // v6.15: Table 3's order and label
  ["Sold a player for just draft picks and prospects", "t_futures", "t_futures"], ["Higher in the standings, 14 days before the deadline", "t_deadline_buyer", "t_deadline_buyer"], ["Higher in the standings, earlier in the season", "t_other_buyer", "t_other_buyer"],
  ["Received a rental", "t_rental", "a_rental"], ["Retained salary", "m_retained", "t_retained"], ["Received one asset for two or more", "t_single", "t_single"], ["Was paid to take on a contract to clear cap", "t_dump", "t_dump"],
  ["A new general manager sold his predecessor's contract", "t_newgm", "a_newgm"], ["Received only draft picks in rounds 6 and 7", "t_late", "t_late"], ["Received any player", "recv", "recv"]];
for (const [key, rule, ci_] of [["A1", MR, 1]]) {   // v6.11: A2 removed with the any player rule
  add(TT(key, "The regression of Section 3"));
  add(TABLE(["Difference variable", "Trade-day xNPV", "Realized NPV", "Realized NPV, seasons played"],
    [...AROW.map((r) => [r[0], ...O.map((o) => (R[rule][r[ci_]] ? cc(R[rule][r[ci_]][o]) : "–"))]), ["Trades", ...O.map(() => comma(N.reg_n))]],
    [3600, 2000, 2000, 2000], [1, 2, 3], 15));
  const R2_ = N.a_r2[rule];
  add(CAPTION(`Share of the 2025-26 cap (robust standard error) [two-sided p-value]; no intercept; one observation per trade. R-squared, measured from zero since there is no intercept: ${f3(R2_[O[0]])} on trade day, ${f3(R2_[O[1]])} in realized NPV, and ${f3(R2_[O[2]])} on the seasons played.`));
}
add(H1("Appendix B. Trade Valuation Assumptions"));
add(P(`The trade valuations rest on six simplifying assumptions:`));
[`Conditional draft picks. A conditional draft pick is valued as if its condition were met, in ${N.conditional_trades} trades. Where a condition was not met, this overstates the trade-day xNPV of the club that received the draft pick.`,
 `Contracts signed on the trade date. A contract the acquiring club signed with the player on the day of the trade is not part of the trade, and the player is valued on the contract in force before it.`,
 `Trades during a season. The season of a trade made during it is divided between the two clubs: the player's WAR by the games he played before and after the trade, and his cap hit by the days left in the season.`,
 `Buyouts. In realized NPV, a season after a contract was bought out has no value, and the club is charged the buyout's share of the cap hit.`,
 `Long-term injured reserve. A contract season is charged only for the days the player was not on long-term injured reserve. A player on long-term injured reserve at the trade is charged his cap hit times the chance that he plays.`,
 `Lapsed rights. A drafted player whose rights lapsed without a contract is worth zero.`].forEach((x) => add(P(x)));
function erf(x) { const s = Math.sign(x); x = Math.abs(x); const t = 1 / (1 + 0.3275911 * x);
  return s * (1 - t * Math.exp(-x * x) * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429))))); }

const doc = new Document({
  creator: "Thomas Mihaljevic", title: "Findings",
  styles: { default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 28, bold: true, font: FONT, color: "1F1E1C" }, paragraph: { spacing: { before: 280, after: 120 }, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 23, bold: true, font: FONT, color: "2F6DB5" }, paragraph: { spacing: { before: 200, after: 80 }, outlineLevel: 1 } }] },
  numbering: { config: [{ reference: "bullets", levels: [{ level: 0, format: "bullet", text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1300, bottom: 1300, left: 1300, right: 1300 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "8A8984", font: FONT })] })] }) },
    children: kids }],
});
module.exports = { VERSION, title: "Findings", blocks: COMPANION, kids,
  n: new Set([...TABS, ...Object.keys(APPX)]).size + (typeof FIGS === "undefined" ? 0 : FIGS.length) };
// THE GUARD AGAINST WRITING OVER THOMAS'S EDITS (v6.0, as prospect_doc.js; CLAUDE.md): the hash of each file written is kept
// in 30_OUTPUT/findings_doc/last_build.sha256, and a file on disk that is neither that build nor, with no record, the
// committed version is not written over.
const crypto = require("crypto");
const LAST = path.join(ROOT, "30_OUTPUT", "findings_doc", "last_build.sha256");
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
// v6.6: a math run holding a non-breaking hyphen is a word, not algebra: mark it normal text (m:nor), so Word does not
// set the hyphen as a minus sign with operator spacing ("trade-day xNPV" read as "trade minus day"). The docx package
// cannot write m:nor, so the packed file is rewritten with fflate, which docx itself depends on.
function uprightWords(buf) {
  const { unzipSync, zipSync, strFromU8, strToU8 } = require("fflate");
  const files = unzipSync(new Uint8Array(buf));
  const x = strFromU8(files["word/document.xml"]);
  const y = x.replace(/<m:r>(<m:t[^>]*>[^<]*\u2011[^<]*<\/m:t>)/g, "<m:r><m:rPr><m:nor/></m:rPr>$1");
  if (y === x) throw new Error("uprightWords: no math run with a non-breaking hyphen");
  files["word/document.xml"] = strToU8(y);
  return Buffer.from(zipSync(files));
}
if (require.main === module) Packer.toBuffer(doc).then(uprightWords).then((buf) => {
  fs.writeFileSync(OUTFILE, buf);
  if (!process.env.DOC_OUT) { fs.mkdirSync(path.dirname(LAST), { recursive: true }); fs.writeFileSync(LAST, sha(buf)); }
  if (process.env.LINT_OUT) fs.writeFileSync(process.env.LINT_OUT, TEXT.join("\n\n"), "utf8");
  console.log(`${VERSION} wrote ${OUTFILE} (${(buf.length / 1024).toFixed(0)} KB)`);
  // 2026-11-25: the banned-pattern check (25_TESTS/doc_check.py) runs on every build; the count table
  // prints here, each hit with its paragraph goes to 30_OUTPUT/doc_check/. It lists, it never edits or stops.
  const chkDir = path.join(ROOT, "30_OUTPUT", "doc_check");
  fs.mkdirSync(chkDir, { recursive: true });
  const chkOut = path.join(chkDir, path.basename(OUTFILE).replace(/\.docx$/i, ".txt"));
  const chk = require("child_process").spawnSync(process.env.PYTHON || "python",
    [path.join(__dirname, "doc_check.py"), "--quiet", "--out", chkOut, OUTFILE],
    { stdio: "inherit", env: Object.assign({}, process.env, { PYTHONIOENCODING: "utf-8" }) });
  if (chk.error || chk.status !== 0) console.log(`doc_check did not run: ${chk.error ? chk.error.message : "exit " + chk.status}`);
});
