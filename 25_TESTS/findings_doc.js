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
// Needs numbers.json from findings_numbers v1.5.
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
const VERSION = "findings_doc.js v6.10";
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
const pq = (p) => (p < 0.0005 ? "p < 0.001" : `p = ${p < 0.01 ? fx(p, 3) : fx(p, 3)}`);
const pv = (p) => (p < 0.0005 ? "<0.001" : fx(p, 3));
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

const TABS = ["s2", "vars", "find", "rep", "price", "A1", "A2"];   // v6.8: the top-10 table removed   // v6.7: the raw pattern removed (Thomas); v6.2: the raw pattern (Table 3)   // v6.1: A3 cut (it repeated Table 6)   // v6.0: in order of appearance
const APPX = { A1: "A1", A2: "A2" };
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
const S2 = N.s2, R = N.reg, MR = "main player rule", AR = "any player rule";
const O = ["trade-day grade", "realized value, WAR", "realized value, seasons played"];   // v6.0: Game Value removed (Thomas, with Karl)
const r_ = (rule, col, o = 0) => R[rule][col][O[o]];
const REP = N.replication, S4 = N.s4;
const isFinding = (rule, col) => { const a = r_(rule, col, 0), b = r_(rule, col, 1); return a[2] < 0.05 && b[2] < 0.05 && Math.sign(a[0]) === Math.sign(b[0]); };
if (!R[MR].top10 || !R[AR].any_top10) throw new Error("numbers.json has no former top-10 term: run findings_numbers.py v1.4 on one_regression v2.5");
for (const [rule, col] of [[MR, "main_clause"], [AR, "any_clause"], [MR, "age28"], [MR, "defence"], [AR, "any_defence"], [MR, "top10"], [AR, "any_top10"]]) if (!isFinding(rule, col)) throw new Error(`${rule} ${col} is no longer a finding: rewrite Section 3`);
for (const [rule, col] of [[AR, "any_age28"], [MR, "goalie"], [MR, "age32"]]) if (isFinding(rule, col)) throw new Error(`${rule} ${col} is now a finding: rewrite Section 3`);
const reduce = (mc, ac) => O.map((_, i) => 1 - r_(AR, ac, i)[0] / r_(MR, mc, i)[0]);
const rangePct = (xs) => `${Math.round(100 * Math.min(...xs))}% to ${Math.round(100 * Math.max(...xs))}%`;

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
add(P(`With the valuation models complete, the efficiency of NHL front offices in trades may now be evaluated. This chapter tests whether NHL clubs systematically misprice certain categories of trade or trades involving certain categories of assets. To do so, each asset in a trade is valued on the trade date by this project's models using only information available on that day. This value, summed over what a club received less what it gave up, is the club's trade-day xNPV. To test whether the models predict value accurately, each traded asset is then also valued on what it went on to deliver. This value, summed over what a club received less what it gave up, is the club's realized net present value (realized NPV).`));
add(P(`If the market prices assets correctly, no category of trade should leave the clubs that make it behind both on the trade date and in realized NPV. Each category is defined by a characteristic of the trade, such as buying at the trade deadline, or of what a club received, such as the age of the player. Accordingly, a finding is a characteristic on which clubs came out behind on both.`));
// v6.5: the cap-share paragraph cut (Thomas: "At this point we know all this"); its 2025-26 cap figure moved to cap* in Section 1.
add(P(`First (Section 1), each club's realized NPV is calculated for every trade made from July 1, 2017 to March 28, 2022. Second (Section 2), each club's trade-day xNPV is compared with its realized NPV, to test whether the models predict what traded assets went on to deliver. Third (Section 3), to determine which characteristics clubs misprice, each club's trade-day xNPV and realized NPV are regressed on the characteristics of what it received and what it sent away. Fourth (Section 4), each characteristic is tested against a rule for when its two coefficients, on trade day and in realized NPV, show a mispricing. Finally (Section 5), what causes the mispricing is investigated by testing how fully clubs price the two parts of a contract, the player's forecasted performance and his cap hit. The main results and caveats are drawn together in Section 6.`));

// =====================================================================================================================
// 1. REALIZED NPV (the flow chart's first Findings box)
// =====================================================================================================================
add(H1("1. Realized NPV"));
add(P(`To evaluate trades, each club's side of a trade is judged twice: by its trade-day xNPV, the models' value on the trade date of what it received less what it gave up, and by its realized NPV, the value of what those assets went on to deliver.`));
add(H2("The trades"));
// v6.7: every trade in the window is valued (findings_refresh.py, 2026-12-18); the sample is all 567, which the text states
if (N.trades_s2 !== 567) throw new Error(`${N.trades_s2} trades in the sample: the text says the window's 567 are all of it`);
add(P(`The trades under study took place from July 1, 2017, to March 2022 and total 567. They are obtained from CapFriendly's trade records, which list each trade's assets and any retained salary (CapFriendly, 2024). The investigation window begins with the 2017-18 league year, because before 2017-18, the trade records do not consistently state the share of a retained cap hit that the acquiring club carried (CapFriendly, 2024).`));
add(P(`Because WAR is reported as a full-season total (Bacon, 2026a), NHL game records (NHL, 2026) are used to divide a player's season WAR between the two clubs when he is traded mid-season. The investigation window ends four seasons before the most recent season played, in March 2022, to allow assets traded during that season to have had at least four seasons to deliver value for their new clubs. Trades after that window, to March 2026, are obtained from PuckPedia's trade records (PuckPedia, 2026). This separate sample of trades is used to test whether a result holds out of the regression sample. The simplifying assumptions used to value traded assets, such as valuing a conditional draft pick as if its condition were met, are listed in Appendix B.`));
add(H2("Trade-day xNPV"));
add(P(`First, each trade in the sample period is evaluated on the day it took place. Each asset is valued by either the player, draft pick, or prospect model, and that value is its expected net present value (xNPV). A club's trade-day xNPV is the xNPV of what it received less the xNPV of what it gave up:`));
// v6.6: a non-breaking hyphen, the run set upright after packing
add(EQ(["trade\u2011day xNPV = ", ["sum", "a ∈ received", [SUB("xNPV", "a")]], " - ", ["sum", "a ∈ given", [SUB("xNPV", "a")]]]));
add(P(`A positive trade-day xNPV means the club received more than it gave up, at the models' prices, while a negative value means it paid too much. Every value lost by one club is gained by the other, so the two clubs' trade-day xNPV always sum to zero.`));
add(H2("What each asset delivered"));
add(P(`Second, what each asset delivered after the trade, whichever club held it, is valued at the same market price. A traded draft pick is linked to the player later selected with it, once its draft has been held.`));
add(P(`Many traded assets are still under contract or club control after 2025-26, so their remaining seasons are re-valued at the 2026-27 valuation season, with the information gained since the trade. These include a contract that runs past 2025-26, the remaining club control of a drafted player, and every season of a draft pick or prospect who has not yet reached the NHL. An asset's net present value (NPV) is:`));
add(EQ([SUB("NPV", "a"), " = ", ["sum", "s ≤ 2025-26", [["()", [SUB("V", "as"), " - ", SUB("C", "as")]], " × cap*/", SUB("cap", "s")]], " + ", SUB("R", "a")]));
add(P(`Here V_{as} and C_{as} are season s's value and cost in that season's dollars, cap_{s} is that season's cap, cap* is the 2025-26 cap, and R_{a} is the asset's re-valued xNPV, for its seasons from 2026-27 on, valued at the 2026-27 valuation season. Restating each season at the 2025-26 cap is the models' discount at the cap's actual growth, as for a drafted player. A club's realized NPV is the NPV of what it received less the NPV of what it gave up:`));
add(EQ(["realized NPV = ", ["sum", "a ∈ received", [SUB("NPV", "a")]], " - ", ["sum", "a ∈ given", [SUB("NPV", "a")]]]));
add(P(`The re-valued portion of NPV, R_{a}, is ${pct(N.revalued_share)} of the clubs' realized NPV, both summed in absolute value, in the regressions below. It arises mostly from draft picks and prospects who have not yet reached the NHL and contracts that run past 2025-26. Only performance in the regular season is valued, so a rental's value to a contender in the playoffs is not counted, which would make the clubs that acquire rentals look worse than they are.`));

// =====================================================================================================================
// 2. THE MODELS PREDICT TRADES
// =====================================================================================================================
add(H1("2. The Models Predict Trades"));
add(P(`Before investigating what categories of trades clubs misprice, the models have to be shown to price trades well. ${T("s2")} compares each club's trade-day xNPV with its realized NPV. The club the models favoured on trade day came out ahead in ${pct(S2.war.fav[0])} of the ${comma(S2.war.n)} trades (p = ${f3(S2.war.fav[3])}). The slope of realized NPV on trade-day xNPV, from a least-squares regression without an intercept, in which each club of every trade is one observation, is ${f3(S2.war.slope[0])}. About three-quarters of the gap the models predicted on trade day shows up in realized NPV.`));
add(TT("s2", "Trade-day xNPV compared with realized NPV"));
add(TABLE(["", "All trades", "Fully realized trades"],
  [["Favoured club came out ahead", `${pct(S2.war.fav[0])} [${pct(S2.war.fav[1])}, ${pct(S2.war.fav[2])}]`, `${pct(S2.played_out.fav_nz[0])} [${pct(S2.played_out.fav_nz[1])}, ${pct(S2.played_out.fav_nz[2])}]`],
   ["Slope of realized NPV on trade-day xNPV", `${f3(S2.war.slope[0])} [${f3(S2.war.slope[1])}, ${f3(S2.war.slope[2])}]`, `${f3(S2.played_out.slope[0])} [${f3(S2.played_out.slope[1])}, ${f3(S2.played_out.slope[2])}]`],
   ["R-squared", f3(S2.r2), f3(S2.played_out.r2)],
   ["Trades", comma(S2.war.n), comma(S2.played_out.n)]],
  [4000, 2800, 2800], [1, 2]));
add(CAPTION(`Trades from July 1, 2017 to March 28, 2022. 95% confidence intervals in square brackets, from resampling whole trades, so that both clubs of a trade are drawn together. Fully realized trades: those in which every asset has reached the NHL and no season is re-valued; the share leaves out the sides whose realized NPV is exactly zero. R-squared is the squared correlation of trade-day xNPV and realized NPV. p-values come from the same resamples.`));
add(P(`The fully realized trades are a check on the re-valued seasons, and they are not representative of all trades. A trade qualifies for this check only if every draft pick and prospect in it has reached the NHL, so it leans toward purely player-for-player trades. In the ${S2.played_out.n} such trades the favoured club came out ahead in ${pct(S2.played_out.fav_nz[0])} of those whose realized NPV was not exactly zero, and the slope is ${f3(S2.played_out.slope[0])}, with a 95% interval of ${f2(S2.played_out.slope[1])} to ${f2(S2.played_out.slope[2])}${S2.played_out.slope[1] < 0 ? ", which includes zero" : ""}. The R-squared is ${f3(S2.played_out.r2)}, compared with ${f3(S2.r2)} for all trades.`));
// v6.7: each draft's own star value (pick_curve_players.csv, surplus on the star chance through zero, one draft at a time;
// computed 2026-12-18 from pick_curve.py v1.12's players, which the trade fixes do not touch), $M at the 2025-26 cap:
// 2007 14.71, 2008 15.85, 2009 19.39, 2010 13.18, 2011 11.52, 2012 5.25, 2013 15.84, 2014 24.05, 2015 32.47, 2016 24.79, 2017 24.08
const STAR_BY_DRAFT = { 2007: 14.71, 2008: 15.85, 2009: 19.39, 2010: 13.18, 2011: 11.52, 2012: 5.25, 2013: 15.84, 2014: 24.05, 2015: 32.47, 2016: 24.79, 2017: 24.08 };
const _late = [2014, 2015, 2016, 2017].map((y) => STAR_BY_DRAFT[y]), _early = [2007, 2008, 2009, 2010, 2011, 2012, 2013].map((y) => STAR_BY_DRAFT[y]);
if (Math.min(..._late) <= Math.max(..._early)) throw new Error("the 2014-17 drafts are no longer the four highest star values: rewrite");
const STAR_HI = `${fx(Math.min(..._late) * K25, 1)}% to ${fx(Math.max(..._late) * K25, 1)}%`, STAR_LO = `${fx(Math.min(..._early) * K25, 1)}% to ${fx(Math.max(..._early) * K25, 1)}%`;
const AS = S2.assets;
if (!(AS.players[3] >= 0.05 && AS.prospects[3] >= 0.05 && AS.picks[3] < 0.05)) throw new Error("the asset classes' significance changed: rewrite the picks paragraph");
add(P(`By asset class, traded draft picks delivered less than forecast. Realized NPV less trade-day xNPV is ${sh(AS.picks[0])} of the cap per traded draft pick ${ci(AS.picks[1], AS.picks[2])} over ${comma(AS.picks[4])} draft picks, statistically significant at the 5% level (p = ${f3(AS.picks[3])}), while players and prospects show no statistically significant difference. A club that received draft picks, therefore, tends to end further behind in realized NPV than its trade-day xNPV implies. Part of this gap has a known source. The star value is estimated on all drafts from 2007 to 2017, and estimated on each draft alone, the star value is highest for the 2014 to 2017 drafts, at ${STAR_HI} of the cap, compared with ${STAR_LO} for the earlier ones. Estimated at each trade only on the drafts whose nine seasons of club control had ended by then, the star value is lower, and the traded draft picks are worth ${fx(-100 * N.pick_lookahead.change, 1)}% less in total. Their trade-day xNPV is, therefore, overstated by about that much.`));
if (!(N.pick_lookahead.change < 0)) throw new Error("the look-ahead no longer overstates the picks: rewrite");

// =====================================================================================================================
// 3. THE REGRESSION
// =====================================================================================================================
add(H1("3. The Characteristics Tested"));
add(P(`With trade-day xNPV shown to predict realized NPV, which types of trade clubs misprice can now be investigated. To do so, each club's trade-day xNPV and realized NPV are regressed on the characteristics of what it received and what it sent away.`));
add(P(`The characteristics tested are those on which a club could plausibly misjudge a player or be pressured into a poor price. For the player received, these are his age, since the timing of age-related decline is difficult to predict, and his position. They also include a contract clause, which marks an established veteran whose reputation may outlast his performance, his contract's length, and whether he was signed as an unrestricted free agent. A high draft position may carry a reputation of its own, and recent production and games played may draw clubs to a strong recent stretch.`));
add(P(`Context surrounding the club or timing of a trade may lead to mispricing as well. The following are situations that may put a club under pressure: buying at or before the deadline, acquiring a rental, retaining salary, taking on a contract to clear cap, a new general manager's first trades, and a two-for-one exchange. Receiving a restricted free agent in his final contract season, or only late-round draft picks, completes the list. For each, an overpayment shows as a negative coefficient.`));
add(H2("Two ways to assign a characteristic"));
add(P(`A club can be assigned a characteristic of the players it received in two ways: by the player the trade centres on, or by any player it received. Under the main player rule, a club has a characteristic when the player it received with the highest cap hit has it. Under the any player rule, a club has it when any player it received has it. Of the ${comma(2 * N.reg_n)} clubs in the regressions, two in each of the ${comma(N.reg_n)} trades, ${N.clubs_two_plus} received two or more players, so the two rules differ only for those. The main player rule is the primary one, because the player with the highest cap hit is usually the one the trade is motivated by, and the any player rule is a check on it. A characteristic of the trade itself, such as buying at the trade deadline, is the same under both rules.`));
add(H2("Difference variables"));
add(P(`Because each trade has two opposing sides, each characteristic enters as a difference variable: the first club's value of it minus the second club's. For a dummy variable, this equals 1 if only the first club receives the characteristic, −1 if only the second club receives it, and 0 if both or neither do. For a continuous variable, such as recent production, it is the value the first club receives minus the value it sends away. The first club's trade-day xNPV, or its realized NPV, is regressed on these 23 difference variables:`));
add(EQ([SUB("y", "i"), " = ", ["sum", "j", [SUB("β", "j"), SUB("x", "ij")]], " + ", SUB("ε", "i")]));
add(P(`Here y_{i} is the value for the first club in trade i (ordered alphabetically), x_{ij} is difference variable j, and ε_{i} is the error term. Each coefficient β_{j} measures the cap-share gain from receiving characteristic j when the other club does not, holding the other characteristics constant. Because one club's gain is the other's loss, the regression has no intercept, and each trade enters once. The regression is estimated by ordinary least squares with robust standard errors on the ${comma(N.reg_n)} two-club trades. The ${N.trades_s2 - N.reg_n} three-club trades in the sample are excluded because difference variables require two opposing sides.`));
add(P(`The regression includes 23 difference variables (${T("vars")}). Twelve describe the player received, ten describe the trade, and the last marks whether the club received any player, since a club that received none has every player characteristic at 0. Under the any player rule the three player characteristics entered as continuous variables are averages over the players received, weighted by cap hit.`));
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
  ["Sold a player for just draft picks and prospects", "Trade", "Dummy variable"],
  ["Higher in the standings, 14 days before the deadline", "Trade", "Dummy variable"],
  ["Higher in the standings, earlier in the season", "Trade", "Dummy variable"],
  ["Received a rental", "Trade", "Dummy variable (a player in the final season of his contract, due to become an unrestricted free agent, traded during the season)"],
  ["Retained salary", "Trade", "Dummy variable"],
  ["Received one asset for two or more", "Trade", "Dummy variable"],
  ["Was paid to take on a contract to clear cap", "Trade", "Dummy variable (the other club clearing cap space)"],
  ["A new general manager sold his predecessor's contract", "Trade", "Dummy variable"],
  ["Received a restricted free agent in his final contract season", "Trade", "Dummy variable"],
  ["Received only draft picks in rounds 6 and 7", "Trade", "Dummy variable"],
  ["Received any player", "Both", "Dummy variable"]], [3600, 1500, 4500], [], 15));
add(CAPTION("Each characteristic enters as the first club's value less the other club's. A dummy variable compares the characteristic with the group named in the last column; a continuous variable enters in its own unit."));

// =====================================================================================================================
// 4. WHAT CLUBS OVERPAY FOR (v6.6: the rule and the old Section 5, merged; Thomas, "Merge as proposed")
// =====================================================================================================================
add(H1("4. What Clubs Overpay For"));
add(P(`The regression of Section 3 gives each characteristic two coefficients, one on trade day and one in realized NPV. Reading them as evidence that clubs misprice a characteristic needs a rule, which is set first. The characteristics that meet it are then examined one at a time.`));
add(H2("What counts as a finding"));
add(P(`A mispricing by clubs should show twice. On trade day, the clubs that received the characteristic paid more, or less, than the models' value of what they received. In realized NPV, the assets then delivered what the models predicted, so the same gap remains. A characteristic is, therefore, a finding when its coefficient is statistically significant at the 5% level in both the trade-day xNPV regression and the realized NPV regression, with the same sign. A coefficient significant in only one of the two cannot separate a mispricing by clubs from an error in the models or from luck after the trade, so it is not a finding.`));
add(P(`A finding could still rest on the models' view of seasons not yet played, or on chance, since 23 characteristics are tested under two rules. Each finding is, therefore, checked in two ways. Realized NPV is recomputed on the seasons played through 2025-26 alone, with nothing re-valued, so that a result does not rest on the models' view of seasons not yet played. The regression is also run on the trades after March 2022, which it was not estimated on. A characteristic that met the rule by chance is unlikely to do so again on later trades.`));
// v6.7: the limitation paragraph cut (Thomas; the conclusion's caveats carry it)

// =====================================================================================================================
// 4 (continued). WHICH CHARACTERISTICS MEET THE RULE
// =====================================================================================================================
add(H2("Which characteristics meet the rule"));
// v6.7: the plain-averages paragraph and table removed (Thomas rejected their move after the findings table)
add(P(`${T("find")} shows the characteristics that meet the rule. A player with a contract clause (a no-trade or no-move clause), a defenceman, and a former top-10 draft pick are findings under both rules. A player aged 28 to 31 is a finding under the main player rule. In each case the coefficient is negative, with the club that received such a player behind on trade day, and further behind in realized NPV.`));
for (const [rule, col] of [[MR, "main_clause"], [AR, "any_clause"], [MR, "age28"], [MR, "defence"], [AR, "any_defence"], [MR, "top10"], [AR, "any_top10"]]) if (!(r_(rule, col, 1)[0] < r_(rule, col, 0)[0] && r_(rule, col, 0)[0] < 0)) throw new Error(`${col}: not further behind in realized NPV`);
add(TT("find", "The findings: the club that received the player"));
const FROW = [["A player with a contract clause", MR, "main_clause"], ["", AR, "any_clause"], ["A player aged 28 to 31", MR, "age28"], ["", AR, "any_age28"], ["A defenceman", MR, "defence"], ["", AR, "any_defence"], ["A former top-10 draft pick", MR, "top10"], ["", AR, "any_top10"]];
add(TABLE(["Club received", "Rule", "Trade-day xNPV", "Realized NPV", "Realized NPV, seasons played"],
  FROW.map(([lab, rule, col]) => [lab, rule === MR ? "Main player" : "Any player", ...O.map((o) => cc(R[rule][col][o]))]),
  [2800, 1300, 1800, 1800, 1900], [2, 3, 4]));
add(CAPTION(`Coefficients of the regression in Section 3, as a share of the 2025-26 cap (robust standard error) [two-sided p-value], ${comma(N.reg_n)} two-club trades from July 2017 to March 2022, every other characteristic held constant. Negative: the club that received the player came out behind. The full regressions are in Tables A1 and A2.`));
add(H2("Players with a contract clause"));
const CP = N.clause_profile, CH = N.clause_cap_held;
add(P(`A club that received a player with a contract clause came out ${sh(-r_(MR, "main_clause", 0)[0])} of the cap behind on trade day and ${sh(-r_(MR, "main_clause", 1)[0])} behind in realized NPV under the main player rule, and the result holds on the seasons played. A contract clause is not bad value in itself. It is negotiated by a player who has earned the leverage to ask for it, since only a player eligible for unrestricted free agency may have one in his contract (NHL and NHLPA, 2013, Article 11.8(a)). The players who carry one are, therefore, established veterans: ${fx(CP.age[0], 1)} years old on average compared with ${fx(CP.age[1], 1)} for other main players, with career WAR of ${fx(CP["career WAR"][0], 1)} compared with ${fx(CP["career WAR"][1], 1)}. One reading is that clubs pay for the reputation such a player has built, and that his performance after the trade falls short of it.`));
const CKV = Object.values(N.clause_checks);
if (CKV.length !== 4 || CKV.some((c) => [O[0], O[1]].some((o) => !(c[o][2] < 0.05 && c[o][0] < 0)))) throw new Error("a clause check is no longer negative and significant: rewrite");
const CKR = (i) => { const v = CKV.map((c) => c[O[i]][0] * K25); return `${sg(Math.max(...v))}% and ${sg(Math.min(...v))}%`; };
add(P(`A player with a contract clause also costs more, a cap hit of $${fx(CP["cap hit, $M"][0], 2)} million a season on average compared with $${fx(CP["cap hit, $M"][1], 2)} million, so the finding could be the cap hit in disguise. With the main player's cap hit held constant, the trade-day overpay declines from ${sh(-r_(MR, "main_clause", 0)[0])} to ${sh(-CH.net_M[0])} of the cap and is no longer statistically significant (p = ${f3(CH.net_M[2])}), which suggests the overpay is largely the cap hit itself, a cost that clubs under-price, as Section 5 shows. The realized loss remains (${shc(CH.out_net_M[0])}, ${pq(CH.out_net_M[2])}). Holding the player's reputation constant, through his career WAR, his best season, or both, or leaving out the trades that cleared cap, changes neither result. Across these four checks the clause coefficient stays between ${CKR(0)} of the cap on trade day and between ${CKR(1)} in realized NPV, statistically significant at the 5% level in each. A contract clause also limits where a player can be traded, and some trades may have been forced by it. Neither the clause's own cost nor the trades it forced are separated from the finding.`));
add(H2("Players aged 28 to 31"));
add(P(`A club that received a main player aged 28 to 31 came out ${sh(-r_(MR, "age28", 0)[0])} of the cap behind on trade day and ${sh(-r_(MR, "age28", 1)[0])} in realized NPV, compared with a player 27 or under. Clubs know that players decline with age. What they may do less well is predict which players will decline and how quickly. A player aged 32 or over is not a finding (${pq(r_(MR, "age32", 1)[2])} in realized NPV). One reading is that the players still in the league at 32 are those who have shown they age well, so a club acquiring one is less uncertain about the seasons ahead than a club acquiring a 29-year-old.`));
add(H2("Defencemen"));
add(P(`A club that received a main player who is a defenceman came out ${sh(-r_(MR, "defence", 0)[0])} of the cap behind on trade day and ${sh(-r_(MR, "defence", 1)[0])} in realized NPV, compared with a forward. This is not because defencemen fell short of their forecasts. Traded defencemen met them across games played, ice time, and each component of WAR (${sg(N.def_war[0])} WAR a season [${sg(N.def_war[1])}, ${sg(N.def_war[2])}]), and the clubs acquiring a defenceman finished where their trade-day xNPV predicted (realized NPV less trade-day xNPV of ${shc(N.def_side[0])} ${ci(N.def_side[1], N.def_side[2])}). The larger realized coefficient is partly a matter of comparison. The regression measures defencemen compared with forwards, and clubs acquiring forwards beat their trade-day xNPV (${N.fwd_side[0] > 0 ? "+" : ""}${shc(N.fwd_side[0])} ${ci(N.fwd_side[1], N.fwd_side[2])}). Clubs paid more for defencemen than for forwards of the same forecasted value. The market price already values a defenceman's forecasted win above a forward's, and that premium is estimated from what clubs pay defencemen in contracts, so clubs paid more for defencemen in trades than the contract market does.`));
// v6.8: the former top-10 draft pick, a finding under both rules
if (!(r_(MR, "top10", 2)[2] < 0.05 && r_(MR, "top10", 2)[0] < 0)) throw new Error("the former top-10 pick no longer holds on the seasons played: rewrite");
add(H2("Former top-10 draft picks"));
add(P(`A club that received a main player who was a former top-10 draft pick came out ${sh(-r_(MR, "top10", 0)[0])} of the cap behind on trade day and ${sh(-r_(MR, "top10", 1)[0])} in realized NPV, compared with a player drafted lower or not drafted, and the result holds on the seasons played. Under the any player rule the club came out ${sh(-r_(AR, "any_top10", 0)[0])} and ${sh(-r_(AR, "any_top10", 1)[0])} behind. A top-10 draft position marks a player as one of the most highly regarded of his draft, a reputation that can follow him after his draft years. One reading is that clubs pay for that reputation beyond the performance the models forecast for him.`));
add(H2("Why the rules may differ"));
add(P(`Under the any player rule a cheaper second player who is 28 to 31, or a defenceman, puts his club in the group, so the effects are smaller than under the main player rule: by ${rangePct(reduce("age28", "any_age28"))} for age and ${rangePct(reduce("defence", "any_defence"))} for defencemen across the three measures. Cheaper players in a deal, who may be included to ensure salary cap compliance, dilute the effect. Under the any player rule, age 28 to 31 is not statistically significant (p = ${f3(r_(AR, "any_age28", 0)[2])} on trade day and ${f3(r_(AR, "any_age28", 1)[2])} in realized NPV). The defenceman coefficients remain statistically significant on both measures (p = ${f3(r_(AR, "any_defence", 0)[2])} on trade day and ${f3(r_(AR, "any_defence", 1)[2])} in realized NPV).`));
// v6.9: the sentence above says age 28 to 31 is significant on neither measure under the any player rule
if (!(r_(AR, "any_age28", 0)[2] >= 0.05 && r_(AR, "any_age28", 1)[2] >= 0.05)) throw new Error("any_age28 is now significant on a measure: rewrite the any player rule paragraph");
add(H2("The trades after March 2022"));
const rp = (k, o) => REP[k][O[o]];
add(P(`The same regression on the ${comma(N.replication_n)} two-club trades from June 2022 to March 2026 tests whether the findings hold out of the regression sample (${T("rep")}). Because these trades have had at most four seasons to observe results from, most of their realized NPV is re-valued, so trade-day xNPV is the better measure for them. Age 28 to 31 holds on both. The contract clause holds on trade day under both rules but not in realized NPV. The former top-10 draft pick holds in realized NPV under both rules but not on trade day. The defenceman finding does not hold under either rule.`));
// v6.8: the former top-10 pick's pattern after 2022, as the sentence above states it
// v6.10: every after-2022 claim in the sentence above, guarded (Thomas, "Add the row": the any-rule defenceman in Table 4)
const RPv = (k) => { const x = N.replication_full[k]; if (!x) throw new Error(`${k}: no after-2022 row (needs findings_numbers v1.5)`); return [x[O[0]][2] < 0.05, x[O[1]][2] < 0.05]; };
for (const k of ["main player rule|age28"]) if (RPv(k).join() !== "true,true") throw new Error(`${k} after 2022: no longer holds on both`);
for (const k of ["main player rule|main_clause", "any player rule|any_clause"]) if (RPv(k).join() !== "true,false") throw new Error(`${k} after 2022: no longer trade-day only`);
for (const k of ["main player rule|defence", "any player rule|any_defence"]) if (RPv(k).join() !== "false,false") throw new Error(`${k} after 2022: now holds on a measure`);
for (const k of ["main player rule|top10", "any player rule|any_top10"]) { const x = N.replication_full[k]; if (!x || !(x[O[0]][2] >= 0.05 && x[O[1]][2] < 0.05)) throw new Error(`${k} after 2022 is no longer realized-only: rewrite`); }
add(TT("rep", "The findings on the trades after March 2022"));
add(TABLE(["Club received", "Rule", "Trade-day xNPV", "Realized NPV"],
  [["A player with a contract clause", "Main player", "main player rule|main_clause"], ["", "Any player", "any player rule|any_clause"], ["A player aged 28 to 31", "Main player", "main player rule|age28"], ["A defenceman", "Main player", "main player rule|defence"], ["", "Any player", "any player rule|any_defence"], ["A former top-10 draft pick", "Main player", "main player rule|top10"], ["", "Any player", "any player rule|any_top10"]]
    .map(([lab, rule, k]) => [lab, rule, cc(N.replication_full[k][O[0]]), cc(N.replication_full[k][O[1]])]),
  [3200, 1500, 2250, 2250], [2, 3]));
add(CAPTION(`The regression of Section 3 on ${comma(N.replication_n)} two-club trades from June 10, 2022 to March 13, 2026; share of the 2025-26 cap (robust standard error) [two-sided p-value].`));
add(H2("Other characteristics"));
const sig = (t) => t[2] < 0.05;
const classify = (rows, rule) => {
  const g = { td: [], real: [], none: [] };
  rows.forEach(([lab, col]) => { const x = R[rule][col];
    if (sig(x[O[0]]) && sig(x[O[1]])) throw new Error(`${col} meets the finding rule: rewrite`);
    if (sig(x[O[0]])) g.td.push(lab); else if (sig(x[O[1]])) g.real.push(col);
    else g.none.push(lab); });
  return g; };
const lc = (s_) => s_.charAt(0).toLowerCase() + s_.slice(1);
const listAnd = (xs) => (xs.length < 3 ? xs.join(" and ") : `${xs.slice(0, -1).join(", ")}, and ${xs[xs.length - 1]}`);
const OCLR = [["A goaltender", "goalie"], ["A player aged 32 or over", "age32"], ["A player with two seasons left", "left2"], ["A player with three or more seasons left", "left3"],
  ["Recent production", "trailing_war"], ["Production above the forecast", "rep_gap"], ["The games share", "gp_share_last"]];
const OCL = classify(OCLR, MR);
// v6.9: a characteristic significant in realized NPV alone gets its own sentence; only the games share has one written
OCL.real.forEach((col) => { if (col !== "gp_share_last") throw new Error(`${col} significant in realized NPV alone: add a sentence`); });
if (OCL.real.includes("gp_share_last") && !(R[MR].gp_share_last[O[1]][0] < 0)) throw new Error("games share: realized coefficient no longer negative; rewrite");
const OCLREAL = OCL.real.includes("gp_share_last") ? ` The games share is statistically significant in realized NPV alone (p = ${f3(R[MR].gp_share_last[O[1]][2])}). Players who had played every game of their most recent season left their new clubs ${sh(-R[MR].gp_share_last[O[1]][0])} of the cap behind in realized NPV, compared with players who had played none. By the finding rule, a result on one measure alone cannot be separated from an error in the models or from luck after the trade.` : "";
OCLR.forEach(([lab, col]) => { const x = R[MR][col][O[0]]; if (x[2] < 0.05 && x[0] > 0) throw new Error(`${col}: a positive trade-day coefficient; the "paid more" sentence is wrong`); });
add(P(`The other characteristics of the player received are in ${T("A1")}, under the main player rule. None is a finding. ${listAnd(OCL.td.map((x, i) => (i ? lc(x) : x)))} ${OCL.td.length > 1 ? "are" : "is"} statistically significant on trade day but not in realized NPV. Clubs paid more than the models' value for ${OCL.td.length > 1 ? "them" : "it"}, and realized NPV shows no loss, so by the finding rule ${OCL.td.length > 1 ? "these may be errors" : "this may be an error"} of the models rather than of the clubs.${OCLREAL} ${listAnd(OCL.none.map((x, i) => (i ? lc(x) : x)))} ${OCL.none.length > 1 ? "are" : "is"} not statistically significant in either regression.`));
add(H2("Types of trade"));
const TCL = classify([["Selling a player for just draft picks and prospects", "t_futures"], ["Buying at the deadline", "t_deadline_buyer"], ["Buying earlier in the season", "t_other_buyer"], ["Receiving a rental", "t_rental"], ["Retaining salary", "m_retained"],
  ["Receiving one asset for two or more", "t_single"], ["Being paid to take on a contract to clear cap", "t_dump"], ["A new general manager selling his predecessor's contract", "t_newgm"], ["Receiving a restricted free agent in his final contract season", "m_rfa"], ["Receiving only picks in rounds 6 and 7", "t_late"]], MR);
for (const col of ["t_rental", "t_deadline_buyer", "m_retained", "m_rfa", "t_late", "t_newgm"]) if (R[MR][col][O[0]][2] < 0.05 || R[MR][col][O[1]][2] < 0.05) throw new Error(`${col} is significant: the list of trade types is wrong`);
add(P(`The characteristics of the trade itself are also in ${T("A1")}, and none is a finding. ${listAnd(TCL.td.map((x, i) => (i ? lc(x) : x)))} ${TCL.td.length > 1 ? "are" : "is"} statistically significant on trade day alone, which by the finding rule may be the models' error rather than the clubs'. Rentals, deadline buying, retained salary, restricted free agents, late-round draft picks, and a new general manager selling his predecessor's contracts are not statistically significant in either regression.`));
if (typeof N.smallest_c_p_war !== "number") throw new Error("numbers.json has no smallest_c_p_war: run findings_numbers.py v1.1");
add(P(`Nor did any type of trade deliver more or less than its trade-day xNPV predicted. This is tested across ${N.groups_n} groups of trades defined by the characteristics in Tables A1 and A2, under both rules, by regressing each club's realized NPV on its trade-day xNPV and a dummy variable for the group. The smallest p-value on a group's dummy variable is ${f3(N.smallest_c_p_war)}. The groups include the contract clause, age 28 to 31, and defenceman findings, so for them too realized NPV did not differ statistically significantly from what trade-day xNPV predicted. A result that is not statistically significant does not show that the market prices that kind of trade correctly. It shows only that these trades give no statistically significant evidence that it misprices it.`));
add(H2("No change over time"));
const TR = N.trend;
add(P(`The gap between what clubs paid and the models' value did not change over the period. From 2017-18 to 2021-22 the size of the gap between the two clubs, measured as the larger club's trade-day xNPV, changed by ${sh(TR["trade-day grade"][0], 3)} of the cap a season (standard error ${fx(TR["trade-day grade"][1] * K25, 3)}, p = ${f3(TR["trade-day grade"][2])}), and that of their realized NPV by ${sh(TR["realized value, WAR"][0], 3)} (standard error ${fx(TR["realized value, WAR"][1] * K25, 3)}, p = ${f3(TR["realized value, WAR"][2])}). Neither is statistically significant, which does not show that pricing was stable, only that no change was detected.`));

// =====================================================================================================================
// 5. HOW FULLY CLUBS PRICE A CONTRACT
// =====================================================================================================================
add(H1("5. How Fully Clubs Price a Contract"));
add(P(`The contract clause's trade-day overpay is largely its cap hit (Section 4), which raises the question of how fully clubs price a contract. A contract has two parts: the value of the player's forecasted performance over the rest of club control, and the present value of his cap hit over the seasons of his contract. A club acquiring a player should pay for the first and be paid for the second. The price a club paid for its main player is the xNPV of everything it gave up less the xNPV of everything else it received. That price is regressed on the two parts:`));
add(EQ([SUB("price", "i"), " = a + b × ", SUB("performance value", "i"), " + c × ", SUB("cap cost", "i"), " + ", SUB("ε", "i")]));
add(P(`Here price is the price defined above, performance value is the xNPV of his forecasted performance over the rest of club control, cap cost is the present value of his cap hit over his contract, a is the intercept, b and c are the coefficients on the two parts, and ε is the error. In a market that priced contracts fully, b would be 1 and c would be −1. A club would pay $1 more for each $1 of performance value and $1 less for each $1 of cap cost. It is estimated by ordinary least squares on the ${comma(S4.forecast.n)} clubs that received a player under contract in the trades from July 2017 to March 2026 and whose price and realized NPV are both measured. The trades after March 2022 can be included because the regression needs only the price paid on trade day and, for the correction below, the seasons played through 2025-26. Standard errors are clustered by trade.`));
add(P(`The performance value is the models' estimate, and an estimate contains error. The price a club pays responds to the player's value, not to the error in the models' estimate of it, so regressing the price on the estimate pulls the slope toward zero and makes the market look less responsive than it is. Two-stage least squares is used to remove that error, with what the contract delivered in the seasons played through 2025-26 as the instrument. In the first stage, the models' performance value is regressed on the instrument and on the cap cost, which keeps only the part of the forecast that on-ice performance bore out. In the second stage, the price is regressed on that part of the forecast and on the cap cost. If the models' error were the reason for a low slope, this correction would bring it close to 1.`));
add(P(`The correction is valid only if what a contract delivered is unrelated to anything that moved the price other than the player's value. The first stage shows the instrument is strong, with a coefficient of ${f2(S4.iv.first[0])} (t = ${fx(S4.iv.first[1], 1)}). If clubs trade on information about a player's future performance that the models lack, that information raises both the price and what the contract delivers, which pushes the corrected slope up. The corrected slope is then, if anything, an overstatement of how fully clubs price a contract.`));
add(TT("price", "How much the price paid for a player moves with each part of his contract"));
add(TABLE(["Performance value measured by", "Per $1 of performance value", "Per $1 of cap cost"],
  [["The models' forecast on trade day", S4.forecast], ["What the contract delivered in the seasons played", S4.played], ["The forecast, corrected for its error (two-stage least squares)", S4.iv]]
    .map(([lab, s]) => [lab, `${sg(s.perf[0])} (${f2(s.perf[1])})\n[${pv(s.perf[2])}]`, `${sg(s.cost[0])} (${f2(s.cost[1])})\n[${pv(s.cost[2] === null ? 2 * (1 - 0.5 * (1 + erf(Math.abs(s.cost[0] / s.cost[1]) / Math.SQRT2))) : s.cost[2])}]`]),
  [4600, 2500, 2500], [1, 2]));
add(CAPTION(`${comma(S4.forecast.n)} clubs, every trade from July 2017 to March 2026; coefficient (standard error) [two-sided p-value]; standard errors clustered by trade, and for the two-stage row, standard errors and p-values from resampling whole trades. The first stage of the two-stage regression has a coefficient of ${f2(S4.iv.first[0])} (t = ${fx(S4.iv.first[1], 1)}). Each regression has an intercept.`));
// v6.7: the corrected slope's interval may reach below zero (the laptop's run: -0.005, p = 0.055); then it is said
const IVLO = S4.iv.perf_ci[0], IVHI = S4.iv.perf_ci[1];
if (!(IVHI < 1)) throw new Error("the corrected slope's interval reaches 1: rewrite");
const IVCI = `(${IVLO < 0 && IVLO > -0.005 ? fx(IVLO, 3) : f2(IVLO)} to ${f2(IVHI)})`;
// v6.7 (Thomas, 2026-12-18, "sure"): the significant result first (well below full value, the interval excludes 1), the 40%
// as a point estimate, and the corrected slope's test against zero said whichever way it falls
const IVP = S4.iv.perf[2], CVP = S4.iv.cost[2];
const IVZERO = IVP >= 0.05 ? `The estimate is imprecise, and it is not statistically different from zero at the 5% level (p = ${f3(IVP)}).`
  : `It is also statistically different from zero at the 5% level (p = ${f3(IVP)}).`;
const CVSIG = CVP < 0.05 ? `, statistically significant at the 5% level (p = ${f3(CVP)})` : `, which is not statistically significant at the 5% level (p = ${f3(CVP)})`;
add(P(`${T("price")} gives both slopes under each measure of performance value. On the models' forecast, the price rises ${f2(S4.forecast.perf[0])} for each $1 of performance value and declines by ${f2(-S4.forecast.cost[0])} for each $1 of cap cost. On what the contract delivered in the seasons played, the two are ${f2(S4.played.perf[0])} and ${sg(S4.played.cost[0])}. Both sets are far below 1 in size. Corrected for the models' error, the performance slope rises only to ${f2(S4.iv.perf[0])}. Clubs, therefore, price a contract's performance value well below its full value, since the slope's 95% interval ${IVCI} excludes 1. ${IVZERO} The corrected cap cost slope is ${sg(S4.iv.cost[0])}${CVSIG}. At the point estimates, clubs pay about ${Math.round(100 * S4.iv.perf[0])} cents for each dollar of a contract's performance value and are paid about ${Math.round(-100 * S4.iv.cost[0])} cents for each dollar of its cap cost. A contract worth 1% of the cap more than another commands about 0.4% of the cap more in return.`));
add(H2("Clubs selling players for draft picks and prospects"));
const SE_ = N.sellers, SCH = N.sellers_cap_held;
add(P(`Clubs that sold a player for just draft picks and prospects came out ahead in the trades from July 2017 to March 2022. Their trade-day xNPV averaged ${shc(SE_.priced[0])} (standard error ${f2(SE_.priced[1] * K25)}), and their realized NPV averaged ${shc(SE_.outcome[0])} (${f2(SE_.outcome[1] * K25)}). The pricing of contracts above may explain the gain. If it came from shedding an under-priced contract, it should disappear once the cap hit of the player sold is held constant. That cap hit is held constant in a regression of the first club's trade-day xNPV, or its realized NPV, on the characteristics of the trade and the difference between the two main players' cap hits (one observation per trade, robust standard errors). With it held constant, the gain disappears, and on trade day it reverses. The sellers' coefficient is ${sh(SCH.net_M[0])} of the cap on trade day (${pq(SCH.net_M[2])}), statistically significant at the 5% level, and ${sh(SCH.out_net_M[0])} in realized NPV (${pq(SCH.out_net_M[2])}), which is not. The sellers' gain, therefore, came from shedding the contract, which the buyer did not discount enough. Once the contract is held constant, sellers received less model value than they gave up, possibly because a club selling for draft picks and prospects accepts a discount to move the player.`));
if (!(SCH.net_M[2] < 0.05 && SCH.net_M[0] < 0 && SCH.out_net_M[2] >= 0.05)) throw new Error("the sellers' reversal sentence no longer holds");
add(H2("Cap dumps"));
const CS_ = N.cap_space_price, DU = N.dumps;
if (!(R[MR]["t_dump"][O[1]][2] >= 0.05 && Math.abs(R[MR]["t_dump"][O[1]][0]) < Math.abs(N.dumps.outcome[0]))) throw new Error("the cap-dump reconciliation sentence no longer holds");
add(P(`A cap dump is defined here as a trade in which a club sent a player with a cap hit of $2.5 million or more along with a draft pick or prospect and took back no player with a cap hit of $1 million or more. There are ${CS_[0]} from July 2017 to March 2022, and in them, as with the sellers, the club shedding the contract gains. The two cutoffs were set by judgement, and other cutoffs have not been tested. The club clearing the cap attached draft picks and prospects worth ${pct(CS_[1])} of the cap space it cleared (95% interval ${pct(CS_[2])} to ${pct(CS_[3])}). The club taking the contract came out behind both on trade day, by ${shc(-DU.priced[0])} on average ${ci(DU.priced[2], DU.priced[3])}, and in realized NPV, by ${sh(-DU.outcome[0])} ${ci(DU.outcome[2], DU.outcome[3])}. The coefficient for being paid to take on a contract in ${T("A1")} is smaller and not statistically significant in realized NPV, because it measures something different. It is the difference with every other characteristic of the trade held constant, whereas this figure is the average realized NPV of the clubs that took on the contracts.`));
add(P(`A club paid to take on a contract came out behind, but the transaction can still be rational. A club must spend to the salary cap floor (NHL and NHLPA, 2013, Article 50.5), and cap space left unused buys nothing. Being paid to take on salary, when the alternative is not to spend that cap space, is still a gain. One reading is that such clubs extract less than they could. Negotiating position may explain it. A club that would otherwise leave cap space unused has less leverage, because its alternative is not a deal with another club but spending nothing. The club shedding the salary can be in the same position. A club up against the cap may be required to shed salary, which weakens its position in the same way, and it may have to sell a player for less than he is worth.`));

// =====================================================================================================================
// 7. CONCLUSION (v6.0: in place of the Discussion and the closing list of limitations; each limitation now sits where its
// choice is made, and the main ones are recalled here)
// =====================================================================================================================
add(H1("6. Conclusion"));
for (const [rule, col] of [[MR, "main_clause"], [MR, "age28"], [MR, "defence"], [MR, "top10"]]) if (!(r_(rule, col, 2)[2] < 0.05 && r_(rule, col, 2)[0] < 0)) throw new Error(`${col}: no longer holds on the seasons played; the conclusion says each does`);
add(P(`Clubs overpay for four characteristics of the player they receive. Under the main player rule, a club that received a player with a contract clause came out ${sh(-r_(MR, "main_clause", 0)[0])} of the cap behind on trade day and ${sh(-r_(MR, "main_clause", 1)[0])} behind in realized NPV; one that received a player aged 28 to 31, ${sh(-r_(MR, "age28", 0)[0])} and ${sh(-r_(MR, "age28", 1)[0])}; one that received a former top-10 draft pick, ${sh(-r_(MR, "top10", 0)[0])} and ${sh(-r_(MR, "top10", 1)[0])}; and one that received a defenceman, ${sh(-r_(MR, "defence", 0)[0])} and ${sh(-r_(MR, "defence", 1)[0])}. Each holds on the seasons played alone. On the trades after March 2022, age 28 to 31 holds on both measures, the contract clause on trade day alone, the former top-10 draft pick in realized NPV alone, and the defenceman on neither.`));
add(P(`Two broader results frame these. The models' trade-day values predict realized NPV. The favoured club came out ahead in ${pct(S2.war.fav[0])} of trades, and about three-quarters of the predicted gap appeared in realized NPV. Clubs, however, price a contract well under its full value, about ${Math.round(100 * S4.iv.perf[0])}% at the point estimate, so a club that sheds a contract tends to gain, and one that takes a contract on, even when paid to, tends to come out behind.`));
add(P(`One reading connects the four findings. In each, clubs paid for something the models' forecast does not price. For a player with a contract clause it may be the reputation he has built; for a player aged 28 to 31, a record from his best seasons that clubs may not recognize is unlikely to last; for a former top-10 draft pick, the reputation of his draft position; for a defenceman, more than the premium the market price already gives his position. In each case realized NPV supports the models' values. These are readings of the results, not tests of them. The data do not separate reputation, draft position, age, or playing position from what a club knows about a player that the models do not.`));
add(P(`Four caveats bear on every finding. Realized NPV is partly forecasted, since ${pct(N.revalued_share)} of it arises from seasons the models re-value, although every finding holds on the seasons played alone. Both values price performance at the same market price. If that price understates the value of some kind of player's performance, clubs that paid his true worth would appear to have overpaid on both measures. A finding could, therefore, reflect an error in the market price rather than in the clubs' pricing. Each asset is also valued at its market price, not at what it is worth to a particular club, so a contender's need for a defenceman, or a rebuilding club's use for cap space, is not valued. Only trades that were made are observed, and a club may trade on a characteristic only when it knows more than the models do.`));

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
  ["Sold a player for just draft picks and prospects", "t_futures", "t_futures"], ["Higher in the standings, 14 days before the deadline", "t_deadline_buyer", "t_deadline_buyer"], ["Higher in the standings, earlier in the season", "t_other_buyer", "t_other_buyer"],
  ["Received a rental", "t_rental", "a_rental"], ["Retained salary", "m_retained", "t_retained"], ["Received one asset for two or more", "t_single", "t_single"], ["Was paid to take on a contract to clear cap", "t_dump", "t_dump"],
  ["A new general manager sold his predecessor's contract", "t_newgm", "a_newgm"], ["Received a restricted free agent in his final contract season", "m_rfa", "a_rfa"], ["Received only draft picks in rounds 6 and 7", "t_late", "t_late"], ["Received any player", "recv", "recv"]];
for (const [key, rule, ci_] of [["A1", MR, 1], ["A2", AR, 2]]) {
  add(TT(key, `The regression of Section 3, ${rule}`));
  add(TABLE(["Difference variable", "Trade-day xNPV", "Realized NPV", "Realized NPV, seasons played"],
    [...AROW.map((r) => [r[0], ...O.map((o) => (R[rule][r[ci_]] ? cc(R[rule][r[ci_]][o]) : "–"))]), ["Trades", ...O.map(() => comma(N.reg_n))]],
    [3600, 2000, 2000, 2000], [1, 2, 3], 15));
  const R2_ = N.a_r2[rule];
  add(CAPTION(`Share of the 2025-26 cap (robust standard error) [two-sided p-value]; no intercept; one observation per trade. R-squared, measured from zero since there is no intercept: ${f3(R2_[O[0]])} on trade day, ${f3(R2_[O[1]])} in realized NPV, and ${f3(R2_[O[2]])} on the seasons played.`));
}
add(H1("Appendix B. Trade Valuation Assumptions"));
add(P(`The trade valuations rest on seven simplifying assumptions, each applied to every trade in the same way.`));
[`Conditional draft picks. A conditional draft pick is valued as if its condition were met, in ${N.conditional_trades} trades. Where a condition was not met, this overstates the trade-day xNPV of the club that received the draft pick.`,
 `Contracts signed on the trade date. A contract the acquiring club signed with the player on the day of the trade is not part of the trade, and the player is valued on the contract in force before it.`,
 `Trades during a season. The season of a trade made during it is divided between the two clubs: the player's WAR by the games he played before and after the trade, and his cap hit by the days left in the season.`,
 `Retained salary. Salary retained in a trade is charged to the club that retained it, in each season it is retained.`,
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
