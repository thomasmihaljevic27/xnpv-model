// thesis_doc.js v1.0 -- builds "Thesis Draft.docx" (40_DOCS/): the four write-up chunks as the chapters of one document,
// with the parts not yet written (abstract, introduction, the rest of the discussion, conclusion) as headed placeholders.
//
// v1.0 (2026-11-29; Thomas: "create a document that combines each of the new docs we just sent to Karl ... and an outline
// so we can gameplan the remaining parts of the paper. Cover page, abstract, intro, a more full length discussion,
// conclusion, references." The outline is 40_DOCS/Thesis_Outline.md.)
//   - Every chapter is its chunk builder's own content (player_doc.js, pick_doc.js, prospect_doc.js, findings_doc.js, each
//     required as a module and exporting its paragraphs, tables and figures as `kids`), so no figure, table or sentence in
//     the draft can differ from the chunk sent to Karl. The chunks' own files are unchanged by this build: each builder,
//     run on its own, writes its committed document byte for byte (checked 2026-11-29).
//   - Before each chunk is required, global.XNPV_THESIS is set to that chapter's handler. It renumbers what the chunk
//     prints for its place in the thesis, and nothing else: "Table 3" -> "Table 2.3", "Figure 1" -> "Figure 2.1",
//     "Section 3" (the chunk's own sections; never "CBA Section 10.1(a)") -> "Section 6.3", "Appendix A" -> that chunk's
//     appendix letter, "Valuing Players" / "Valuing Draft Picks" / "Valuing Prospects" -> "Chapter 2" / "3" / "4", and
//     "this document" -> "this chapter". Each rewrite is logged to OUTPUT_DIR/thesis_doc/rewrites.txt for reading.
//   - Two sections move, as Thomas set out: "The Trade on One Scale" (Valuing Prospects Section 9) becomes Chapter 5, its
//     own section after the three valuation chapters (Thomas, 2026-11-27: "moves to a standalone final section in the
//     final draft"), and the findings' "Discussion" (its Section 5) opens Chapter 7, the full-length discussion still to be
//     written (WORK_QUEUE 1b's note on cap dumps is its first subsection). The sections after each move are renumbered.
//   - The chunks' references (Valuing Players alone has a list) go to one References section; the chunks' appendices
//     become Appendices A to D; the companion's six regressions in full ("Figures and Regression Results", Tables R1 to
//     R6, companion_doc.js) become Appendix E, Tables E1 to E6. The flow diagram (40_DOCS/Method_Flow.png) is Figure 1.1.
// GUARDS: each chunk starts with its title and has the sections the move needs; no chunk name or "this document" is left;
// every table and figure referred to in the draft has a title in it, and every number is used once.
//
// Run:  NODE_PATH=<folder with docx> node 25_TESTS/thesis_doc.js   (DOC_OUT=<file> to write elsewhere)

const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, AlignmentType, HeadingLevel, Footer, PageNumber, PageBreak,
  TableOfContents,
} = require("docx");

const VERSION = "thesis_doc.js v1.0";
const ROOT = path.resolve(__dirname, "..");
const OUTFILE = process.env.DOC_OUT || path.join(ROOT, "40_DOCS", "Thesis Draft.docx");
const LOGDIR = path.join(ROOT, "30_OUTPUT", "thesis_doc");
fs.mkdirSync(LOGDIR, { recursive: true });
const FONT = "Calibri";
const L = { 1: HeadingLevel.HEADING_1, 2: HeadingLevel.HEADING_2, 3: HeadingLevel.HEADING_3 };

// ---- the chapters: where each chunk goes, and what moves out of it --------------------------------------------------------
// tables / figs: a chunk's table or figure number -> its label in the thesis, for those that move with a section (the
// others become "<chapter>.<n>"); sections: a chunk section number -> its label in the thesis.
const CHAPTERS = {
  player: { mod: "player_doc", ch: 2, app: "A" },
  pick: { mod: "pick_doc", ch: 3, app: "B" },
  prospect: { mod: "prospect_doc", ch: 4, app: "C",
    moved: { section: 5, to: 5, title: "The Trade on One Scale" }, tables: { 8: "5.1", 9: "5.2" }, figs: { 4: "5.1" },
    sections: { 5: "Chapter 5" } },   // prospect_doc.js v1.5: five sections, the trade is Section 5
  findings: { mod: "findings_doc", ch: 6, app: "D",
    moved: { section: 5, to: 7, title: "Discussion" }, sections: { 5: "Chapter 7", 6: "6.5" } },
};
const NAMES = [[/"?Valuing Players"?/g, "Chapter 2"], [/"?Valuing Draft Picks"?/g, "Chapter 3"], [/"?Valuing Prospects"?/g, "Chapter 4"]];
const REWRITES = [];

function handler(key, cfg) {
  const ch = cfg.ch;
  const tab = (n) => (cfg.tables && cfg.tables[n]) || `${ch}.${n}`;
  const fig = (n) => (cfg.figs && cfg.figs[n]) || `${ch}.${n}`;
  const sec = (n) => { const s = (cfg.sections && cfg.sections[n]) || `${ch}.${n}`; return s.startsWith("Chapter") ? s : `Section ${s}`; };
  let cur = null;          // the chunk section being built: a number, "appendix", "references", or null (the opening)
  let k = 0;               // subsections of a moved section, numbered in its new chapter
  return {
    text(s) {
      // a table or figure label: "A1" -> this chunk's appendix letter, "3" -> its thesis number
      const lab = (x, f) => (/^A\d+$/.test(x) ? `${cfg.app}${x.slice(1)}` : f(x));
      let out = String(s)
        .replace(/\b(Table|Figure)s ((?:A?\d+)(?:(?:,|,? and| to) A?\d+)+)\b/g,
          (_, w, list) => `${w}s ${list.replace(/A?\d+/g, (x) => lab(x, w === "Table" ? tab : fig))}`)
        .replace(/\bTable (A?\d+)\b(?!\.\d)/g, (_, n) => `Table ${lab(n, tab)}`)
        .replace(/\bFigure (A?\d+)\b(?!\.\d)/g, (_, n) => `Figure ${lab(n, fig)}`)
        .replace(/\bAppendix A\b/g, `Appendix ${cfg.app}`)
        .replace(/(?<!CBA )\bSection (\d+)\b(?!\.\d)/g, (_, n) => sec(n))
        .replace(/\bthis document\b/g, "this chapter").replace(/\bThis document\b/g, "This chapter");
      NAMES.forEach(([re, to]) => { out = out.replace(re, to); });
      // nothing left in the chunk's own numbering: a bare "Table 3", "Figures 2", or (outside Chapter 2) "Table A1"
      const left = out.match(/\b(Table|Figure|Section)s? \d+\b(?![.\d])/) || (cfg.app !== "A" && out.match(/\b(Table|Figure)s? A\d/));
      if (left && !/CBA Section/.test(out.slice(Math.max(0, left.index - 4), left.index + 8))) throw new Error(`${key}: "${left[0]}" not renumbered in: ${out.slice(0, 160)}`);
      if (out !== s) REWRITES.push([key, s, out]);
      return out;
    },
    heading(lvl, text) {
      if (lvl === 1) {
        const m = text.match(/^(\d+)\. (.*)$/);
        k = 0;
        if (m) {
          cur = Number(m[1]);
          if (cfg.moved && cur === cfg.moved.section) {
            if (m[2] !== cfg.moved.title) throw new Error(`${key}: Section ${cur} is "${m[2]}", the move expects "${cfg.moved.title}"`);
            return { level: L[1], text: `${cfg.moved.to}. ${m[2]}` };
          }
          return { level: L[2], text: `${sec(cur).replace(/^Section /, "")} ${m[2]}` };
        }
        if (/^Appendix/.test(text)) { cur = "appendix"; return { level: L[1], text: text.replace(/^Appendix( A)?\./, `Appendix ${cfg.app}.`) }; }
        if (text === "References") { cur = "references"; return { level: L[1], text }; }
        throw new Error(`${key}: an unnumbered section "${text}" has no place in the thesis`);
      }
      if (cfg.moved && cur === cfg.moved.section) return { level: L[2], text: `${cfg.moved.to}.${++k} ${text}` };
      if (cur === "appendix") return { level: L[2], text };
      return { level: L[3], text };
    },
  };
}

// ---- each chunk, required with its handler, split into its parts --------------------------------------------------------
const PARTS = {};
for (const [key, cfg] of Object.entries(CHAPTERS)) {
  global.XNPV_THESIS = handler(key, cfg);
  const m = require(path.join(__dirname, `${cfg.mod}.js`));
  delete global.XNPV_THESIS;
  if (!m.kids || !m.kids.length || m.kids[0].__cap !== "title") throw new Error(`${cfg.mod}: its first block is not its title`);
  const parts = { main: [], moved: [], refs: [], app: [] };
  let where = "main";
  m.kids.slice(1).forEach((x) => {
    if (x && x.__h1 !== undefined) {
      const n = (x.__h1.match(/^(\d+)\./) || [])[1];
      if (/^Appendix/.test(x.__h1)) where = "app";
      else if (x.__h1 === "References") { where = "refs"; return; }          // the heading itself is the thesis's own
      else if (cfg.moved && Number(n) === cfg.moved.section) where = "moved";
      else if (where === "app" || where === "refs") throw new Error(`${cfg.mod}: section "${x.__h1}" after its appendix`);
      else where = "main";
    }
    parts[where].push(x);
  });
  if (cfg.moved && !parts.moved.length) throw new Error(`${cfg.mod}: no Section ${cfg.moved.section} to move`);
  if (!parts.app.length) throw new Error(`${cfg.mod}: no appendix`);
  PARTS[key] = { m, ...parts };
  console.log(`  ${m.VERSION}: ${parts.main.length} blocks in its chapter, ${parts.moved.length} moved, ${parts.refs.length} references, ${parts.app.length} in its appendix`);
}
if (!PARTS.player.refs.length) throw new Error("Valuing Players has no references");
["pick", "prospect", "findings"].forEach((k) => { if (PARTS[k].refs.length) throw new Error(`${k} now has references: merge them`); });

// the companion's regressions in full, renumbered E1 to E6; its chapter(i) sets the chunk whose regressions follow
const COMP_KEYS = ["player", "pick", "prospect", "findings"];
let compH = null;
global.XNPV_THESIS = {
  chapter(i) { compH = handler(`companion/${COMP_KEYS[i]}`, CHAPTERS[COMP_KEYS[i]]); },
  text(s) {
    const r = String(s).replace(/\bTable R(\d+)\b/g, "Table E$1");
    const out = compH ? compH.text(r) : r;
    if (out !== s && !compH) REWRITES.push(["companion", s, out]);
    return out;
  },
};
const COMP = require(path.join(__dirname, "companion_doc.js"));
delete global.XNPV_THESIS;
if (COMP.RSECT.length !== 3) throw new Error(`the companion has regressions for ${COMP.RSECT.length} chunks, expected 3`);
console.log(`  ${COMP.VERSION}: regressions in full for ${COMP.RSECT.map((x) => x.title).join(", ")}`);

// ---- the thesis's own blocks -------------------------------------------------------------------------------------------
const TEXT = [];
const run = (text, base = {}) => new TextRun({ text, font: FONT, ...base });
const P = (text, base = {}) => { TEXT.push(text); return new Paragraph({ children: [run(text, base)], spacing: { before: 60, after: 120, line: 276 } }); };
const TODO = (text) => P(`[${text}]`, { italics: true, color: "8A6D00" });
const CHAP = (n, text) => { TEXT.push(`# ${n}. ${text}`); return new Paragraph({ heading: L[1], pageBreakBefore: true, keepNext: true, children: [run(`${n}. ${text}`)] }); };
const HEAD = (lvl, text, brk = false) => { TEXT.push(text); return new Paragraph({ heading: L[lvl], pageBreakBefore: brk, keepNext: true, children: [run(text)] }); };
const BREAK = () => new Paragraph({ children: [new PageBreak()] });
const CENTER = (text, base = {}, after = 120) => new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after }, children: [run(text, base)] });

const kids = [];
const add = (...xs) => xs.flat().forEach((x) => kids.push(x));

// cover page (the title is a working title; the degree, department, university and supervisor are Thomas's to fill)
add(new Paragraph({ spacing: { before: 2400 } }));
add(CENTER("Pricing NHL Trades", { bold: true, size: 48 }, 120));
add(CENTER("Players, Draft Picks, and Prospects on One Scale", { size: 32 }, 1200));
add(CENTER("[Working title]", { italics: true, color: "8A6D00", size: 20 }, 1200));
add(CENTER("Thomas Mihaljevic", { size: 26 }, 600));
add(CENTER("A thesis submitted in partial fulfilment of the requirements for the degree of [degree]", { size: 22 }, 120));
add(CENTER("[Department], [University]", { size: 22 }, 600));
add(CENTER("Supervisor: [name]", { size: 22 }, 600));
add(CENTER("December 2026", { size: 22 }, 120));

add(HEAD(1, "Abstract", true));
add(TODO("To be written: about 250 words."));
add(BREAK());
add(new TableOfContents("Contents", { hyperlink: true, headingStyleRange: "1-2" }));

// Chapter 1: introduction, with the flow diagram
add(CHAP(1, "Introduction"));
add(TODO("To be written."));
const FLOW = fs.readFileSync(path.join(ROOT, "40_DOCS", "Method_Flow.png"));
const fw = FLOW.readUInt32BE(16), fh = FLOW.readUInt32BE(20);
add(new Paragraph({ spacing: { before: 180, after: 60 }, keepNext: true, children: [run("Figure 1.1. The method, from the data to the findings", { size: 20, bold: true })] }));
add(new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, children: [new ImageRun({ type: "png", data: FLOW, transformation: { width: 640, height: Math.round(640 * fh / fw) } })] }));
TEXT.push("Figure 1.1. The method, from the data to the findings");

// Chapters 2 to 6: the chunks, the trade on one scale between the valuation chapters and the findings
const chapter = (key, title) => { add(CHAP(CHAPTERS[key].ch, title), PARTS[key].main); };
chapter("player", "Valuing Players");
chapter("pick", "Valuing Draft Picks");
chapter("prospect", "Valuing Prospects");
add(BREAK(), PARTS.prospect.moved);
chapter("findings", "Findings");

// Chapter 7: the discussion (the findings' discussion first, the rest to write); Chapter 8: the conclusion
add(BREAK(), PARTS.findings.moved);
add(TODO("The rest of the discussion to be written."));
add(CHAP(8, "Conclusion"));
add(TODO("To be written."));

// references: the chunks' list, then the rest to add
add(HEAD(1, "References", true), PARTS.player.refs);
add(TODO("The literature cited in the introduction and the discussion, and the data sources, to be added."));

// appendices A to D (the chunks'), E (the companion's regressions in full)
["player", "pick", "prospect", "findings"].forEach((key) => add(BREAK(), PARTS[key].app));
add(HEAD(1, "Appendix E. Regressions Reported in the Text", true));
COMP.RSECT.forEach((x) => {
  const ch = CHAPTERS[COMP_KEYS.find((k) => PARTS[k].m.title === x.title)].ch;
  add(HEAD(2, `The regressions of Chapter ${ch}`), x.blocks);
});

// ---- guards on the text as printed -------------------------------------------------------------------------------------
// every string the chunks and the companion printed, after rewriting, plus the thesis's own
const printed = [];
const walk = (o, seen = new Set()) => {
  if (!o || typeof o !== "object" || seen.has(o)) return;
  seen.add(o);
  if (o.rootKey === "w:t" && Array.isArray(o.root)) o.root.forEach((r) => { if (typeof r === "string") printed.push(r); });
  for (const v of Object.values(o)) if (v && typeof v === "object") walk(v, seen);
};
kids.forEach((x) => walk(x));
const all = printed.join("\n");
if (printed.length < 1000) throw new Error(`only ${printed.length} text runs found: the guard cannot read the draft`);
for (const bad of [/Valuing (Players|Draft Picks|Prospects)/, /\b[Tt]his document\b/, /Table R\d/]) {
  const hit = printed.find((t) => bad.test(t) && !/^Chapter \d\. Valuing/.test(t) && !/^\d\. Valuing/.test(t));
  if (hit) throw new Error(`left in the draft (${bad}): "${hit.slice(0, 120)}"`);
}
// table and figure titles: each label once; every label referred to has a title
const TITLED = new Map();
printed.forEach((t) => { const m = t.match(/^(Table|Figure) ((?:\d+\.\d+)|(?:[A-E]\d+))\. /); if (m) { const k = `${m[1]} ${m[2]}`; TITLED.set(k, (TITLED.get(k) || 0) + 1); } });
const dup = [...TITLED].filter(([, n]) => n > 1);
if (dup.length) throw new Error(`titled more than once: ${dup.map(([k]) => k).join(", ")}`);
const refs = new Set(all.match(/\b(Table|Figure)s? ((?:\d+\.\d+)|(?:[A-E]\d+))\b/g) || []);
const missing = [...refs].map((r) => r.replace(/s /, " ")).filter((r) => !TITLED.has(r));
if (missing.length) throw new Error(`referred to with no title: ${missing.join(", ")}`);
console.log(`  guards: no chunk name or "this document" left; ${TITLED.size} tables and figures, each titled once; every one referred to is titled (PASS)`);

// the rewrite log, for reading
fs.writeFileSync(path.join(LOGDIR, "rewrites.txt"), REWRITES.map(([k, a, b]) => `[${k}]\n  - ${a}\n  + ${b}`).join("\n\n"), "utf8");
const counts = {};
REWRITES.forEach(([k]) => { counts[k] = (counts[k] || 0) + 1; });
console.log(`  rewrites: ${Object.entries(counts).map(([k, n]) => `${k} ${n}`).join(", ")} (each in 30_OUTPUT/thesis_doc/rewrites.txt)`);

const doc = new Document({
  creator: "Thomas Mihaljevic", title: "Thesis Draft",
  features: { updateFields: true },
  styles: { default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 34, bold: true, font: FONT, color: "1F1E1C" }, paragraph: { spacing: { before: 320, after: 160 }, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 28, bold: true, font: FONT, color: "1F1E1C" }, paragraph: { spacing: { before: 280, after: 120 }, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 23, bold: true, font: FONT, color: "2F6DB5" }, paragraph: { spacing: { before: 200, after: 80 }, outlineLevel: 2 } }] },
  numbering: { config: [{ reference: "bullets", levels: [{ level: 0, format: "bullet", text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{ properties: { titlePage: true, page: { size: { width: 12240, height: 15840 }, margin: { top: 1300, bottom: 1300, left: 1300, right: 1300 } } },
    footers: { first: new Footer({ children: [new Paragraph({})] }),
      default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "8A8984", font: FONT })] })] }) },
    children: kids }],
});
Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(OUTFILE, buf);
  console.log(`${VERSION} wrote ${OUTFILE} (${(buf.length / 1024).toFixed(0)} KB, ${printed.join(" ").split(/\s+/).length} words)`);
  const chkDir = path.join(ROOT, "30_OUTPUT", "doc_check");
  fs.mkdirSync(chkDir, { recursive: true });
  const chkOut = path.join(chkDir, path.basename(OUTFILE).replace(/\.docx$/i, ".txt"));
  const chk = require("child_process").spawnSync(process.env.PYTHON || "python",
    [path.join(__dirname, "doc_check.py"), "--quiet", "--out", chkOut, OUTFILE],
    { stdio: "inherit", env: Object.assign({}, process.env, { PYTHONIOENCODING: "utf-8" }) });
  if (chk.error || chk.status !== 0) console.log(`doc_check did not run: ${chk.error ? chk.error.message : "exit " + chk.status}`);
});
