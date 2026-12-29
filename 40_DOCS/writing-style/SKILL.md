---
name: writing-style
description: "Thomas's writing style for formal academic and technical text: thesis and paper sections, supervisor documents, methodology write-ups, status reports, and model explainers. Use when drafting, rewriting, editing, or reviewing formal prose, including a single paragraph. Runs in two passes: (1) structure and econometric rigor, and (2) voice, full-sentence flow, and AI-trope removal, then a mechanical check of the banned patterns. Triggers: write up, rewrite this, draft a section, edit this paragraph, make this read better, info dump, sounds like AI, methods section, status report. Not for casual chat replies, session logs, or commit messages."
---

# Writing Style

This skill governs all formal academic and technical writing. It operates on a strict priority
hierarchy. When rules conflict, the higher item wins:

1. **Facts and code.** Never trade empirical accuracy for style.
2. **The non-negotiable rules.** Every section meets all seven. No other rule in this skill overrides them,
   and no length target, house habit, or earlier instruction excuses a section from them.
3. **Structure.** Tell a logical story; every paragraph must earn its place.
4. **Academic register and voice.** Write for a Master's economics committee in impersonal, formal prose.
5. **Full-sentence flow and clarity.** Every sentence must be grammatically complete, unambiguous, and
   smoothly connected.
6. **AI-pattern removal.** Strip both generic AI clichés and over-corrected, robotic templates.

Each rule appears once in this skill: the non-negotiable rules first, then Pass 1, Pass 2, and the project rules.
Where a rule is needed in two places, the second place points to the first.

---

## Section Review Procedure

Run this on every section before Thomas reads it: after a draft, after a rewrite, after fixing a list of his notes,
and before asking him to sign the section off. A section whose listed problems were patched has not been reviewed.
Review as critically as an outside reviewer would.

1. **Read every paragraph against N1 to N7 and Pass 2**, in order. Say first where a concept or a choice arrives
   before the problem it solves, or a measure before the section that uses it.
2. **Grep for leftovers of every structural change** made since the last review (a merge, a cut, a move, a rename),
   in the builder and in the document's text: old section, table, and figure numbers; *"the rule in Section N"*;
   *"above"* and *"below"*; the old name of anything renamed; references to cut tables, figures, or terms.
3. **Check every claim against its table or the code.** Each number against the cell it cites; each mechanism,
   column label, and date against the script that produces it; each reason against what makes the choice right.
   Before calling a cut a gap, read what the remaining sentences imply. Check a reviewer's own claims against the
   code before passing them on.
4. **List each shortfall** with the sentence it sits in, the rule and the part it fails, and a drop-in fix.
5. **Fix every item**, run the mechanical check (2.6), then show Thomas what changed and stop until he signs the
   section off.

---

## The Non-Negotiable Rules

Every section is judged against these seven rules. Each is written as a test: a passage that fails any
part of a rule falls short, however good its sentences are. A review of a document checks every section
against all seven and lists each shortfall with the rule and the part it fails.

### N1. Lead the reader: a chain of questions

A document is an argument, not a description of the model: a chain of questions in which each answer raises
the next. Every part of this rule serves that chain.

- **The problem before the procedure.** The document opens on what the asset or quantity is, why its value
  cannot simply be observed, and what the study must therefore solve. The roadmap follows in its own
  paragraph, one sentence per section, each step named by what it finds before how it finds it (*"to
  determine how value falls with draft position, those NPVs are regressed on ..."*).
- **A hand-off at the opening of every section and subsection.** Its first sentence states what is now
  settled and the question that remains, then the section's goal and plan follow: *"With each drafted player
  linked to his draft position and his NPV, the next step is to find how NPV falls with draft position"*;
  *"With the regression settled, the remaining question is whether one star value fits every draft."* The
  hand-off belongs at the opening, where the reader needs it. A closing sentence that announces the next
  section says the same thing about material the reader has not yet met, so it is cut. The frame recurs at
  each section join by design, because it is what makes the chain visible; vary its wording, not its job.
- **The whole before the parts.** A multi-part procedure is laid out in outline before any part is detailed.
- **Cases before their rules.** Where a quantity is set differently for different groups, name the groups first, then
  give the rule that sorts them and how the data apply it, then each group's calculation in turn.
- **Each paragraph names its kind first.** The opening sentence says what kind of paragraph follows and how
  it connects to the one before: a contrast (*"Conversely, ..."*), a limitation (*"Gaps in the data prevent
  ..."*), a set of choices (*"The way prospects develop forces two modelling choices. First, ... Second,
  ..."*). A paragraph that states a modelling choice opens on the situation that calls for it, then the choice
  (*"Most players spend seasons in junior, college, European, or minor-league hockey before they are prepared for
  the NHL ... Two additional modelling choices reflect this."*). A paragraph that carries several items counts them before giving them, and each reason comes
  before its rule (*"because a minor-league salary does not count against the salary cap, a season outside
  the NHL is not counted"*).
- **The verdict after its evidence.** The paragraph that says which specification wins follows the table; the
  paragraph that interprets a figure follows the figure or the sentence that first cites it; a claim sits in
  the paragraph whose evidence shows it, not in a definition paragraph before that evidence.
- **Detail that does not move the argument leaves the main text.** A count, an equation a table already
  shows, a robustness figure, a worked season: each goes to a table, a caption or an appendix, or is cut.
  A reviewer's question is answered in the main text only where a reader would stop on it there.
- **A chapter's opening** has the shape of the ones Thomas has signed off: no heading, one job a
  paragraph, about 450 words (more only where the chapter introduces a concept the others use). (1) The thesis's goal and why this
  asset comes at this point, then what the asset is, what the club gets and owes, and the obstacle to reading off its value (*"However, when a
  draft pick is traded, the identity of that player is unknown"*), ending on what the method must do because of it. (2) The
  approach, opened by the problem it answers (*"To measure the difference between ..."*), then the steps. Each step has four
  parts in this order: its purpose, what is collected or used, what is done with it, and what comes out. The purpose is the
  plain aim (*"to estimate how the market values performance"*), not a puzzle about units. (3) The running example, with at most one fact, the one that shows the
  obstacle. Eligibility rules, worked numbers and side conditions go to the section that uses them.
- **The conclusion**, where a document has one, restates the findings in plain words with their key numbers,
  then what they imply, then the main caveats and what remains open.

Falls short: a section that starts with a mechanism ("The forecast has three parts...") or opens without
saying what the previous one settled; a closing bridge that repeats the next section's opening; a detail
whose place in the whole has not been given; a verdict stated before its table or figure; a paragraph whose
kind (limitation, choice, evidence) the reader learns only at its end; the main text interrupted by an
answer to a question no reader would ask there.

#### Why this structure works

Applied as a template, the frames above go stale; applied for their reasons, they carry over to any document.

1. **A method is intelligible only as the answer to a problem.** Given without its problem, each step reads
   as arbitrary: points arrive without being set up.
2. **A reader carries one thing across a section break: what was just established.** Opening on that, then
   the question it leaves, joins the sections at the point the reader is standing. A closing preview asks the
   reader to hold a question about material not yet read, and repeats the next opening besides.
3. **Naming a paragraph's kind first lets the reader file each detail as it arrives** (a weakness, a decision,
   a result), and a count tells the reader when the paragraph is done.
4. **Evidence before verdict lets the reader check each claim as it is made**, instead of taking it on trust
   and checking it backwards once the table appears.
5. **Every sentence either advances the chain or supports the link in hand.** Anything else interrupts it,
   however true. Answering every question a reviewer could raise is not flow.

### N2. Every choice carries its reason, its cost, how it was set, and its check

Every modelling choice (a variable, a cutoff, a weight, a window, a functional form, a sample
restriction) is stated in full sentences, in this order:

1. **What** the choice is.
2. **Why** it is made, in hockey or economic terms.
3. **What it costs**: what it may get wrong, or what it gives up.
4. **How the value was set**: from data, from an outside source (cited), or by judgement (said so).
5. **The check**: whether the results change under reasonable alternatives, and by how much in a unit the
   reader understands.

Where the choice cannot be checked, say in which direction a wrong choice would push the results (*"any
larger weight on labour would make the fall in strength larger than reported"*). The start and end of
every sample, period, window, or cutoff are choices too: each end gets its reason, side by side. A start explained
and an end left bare (*"ends with the 2017 draft"*) draws the reader's first question. Competing versions of an assumption may
be laid out side by side, each with what it gets right and what makes it hard to believe, and the results
reported under all of them.

A limitation is part of a choice's cost, so it is stated where the choice is made, with its direction, in the
step's own section after the step has been described: not before the method. It is never held back for a list at
the end of the document; the conclusion recalls only the main ones (N1).

A cutoff or minimum is the exception to the order: the problem it solves comes before the number (*"WAR per 82 games calculated
from only a few games says little about a player's ability ... A season, therefore, counts only if he played 10 or more games in it"*).
Where two cutoffs differ (10 games here, 20 there), the text says why.

Falls short: a choice stated with only its check ("Any weight from 0.01 to 50 changes no RMSE by more
than 0.13%"), a choice with no reason, a cost left unsaid, or a limitation first stated in a closing list.

### N3. Every regression is set up, shown, and walked through

Each regression is presented in this order:

1. **The question** it answers, and why the model needs the answer.
2. **The estimating equation**, followed by a "where" sentence defining every symbol.
3. **The estimator and the standard errors** (ordinary least squares, logit, Tobit; clustered on what),
   with the reason for each.
4. **The sample** (N4).
5. **The results table.**
6. **A walk through the table, one column or specification at a time.** For each: what was added, the
   reason it might matter and the sign expected (given before its result), the coefficient in numbers,
   and its meaning made concrete from a stated baseline to a new value (*"a player whose share was 10
   percentage points higher plays about 5.5 more games"*; games, wins, dollars, percent of the cap, a
   change in a probability).
7. **What holds across the columns**, and which specification is kept and why.

A regression that only checks settings the model already uses is kept short: the equations with each symbol defined once, the
sample in a sentence or two, the table, one paragraph on what is supported, and one on what is not and the caveat. Counts and
the clustering go in the table note.

Every regression table carries, under its coefficients, R-squared and the number of observations (for a Tobit, the squared correlation
between actual and predicted values; for a logit, McFadden's pseudo R-squared). Before a chapter is handed over, each of its tables is read for
this, not only the tables that changed. Each table has a note saying what it shows and how to read it, so a reader who turns to it knows what to
look for. A variable the reader would expect but does not find is named and its absence explained. A
calculation of several steps is laid out as numbered steps, then shown on one real case. Each robustness
check gets its own short paragraph: what changed, why it might matter, what it costs (fewer observations,
an added assumption), and whether the result held. A check that changes nothing may go in a footnote with
its result. Variants that were tested and rejected get one or two sentences each, with the reason, and
their table goes to an appendix. A result that is implausible is called implausible and explained; a
coefficient that is not statistically significant is said to be so.

Specifications are compared with the tests standard in economics, on the same sample: a t-test or F-test
on the added terms (or a likelihood-ratio test) when one specification nests the other. When neither
nests the other (one variable replaces another), the standard deviation of the error is compared, with the same
number of coefficients in each. AIC and BIC are never used, in any document: Thomas has not learned them. Out-of-sample comparison (RMSE on observations the estimation did not use)
is not standard in the discipline. It appears only beside the standard tests, with a stated reason why
they do not settle the question, and never as the only basis for choosing a specification.

Falls short: a table introduced in one sentence ("Table 6 builds the regression up one term at a time")
and left for the reader to interpret; results stated without what they mean; an equation without its
definitions; any regression the reader cannot recreate from the text; a specification chosen by
out-of-sample RMSE alone.

### N4. The sample is built step by step

The data behind every estimate are described as a sequence: the full source (who produces it and why it
is credible), then each restriction in turn with its reason and the number of observations left after it,
ending at the estimation sample, with its unit of observation (player-season, contract, decision) and its
period stated. Where the sample is a subset, say how much of the whole it covers (*"the contracts cover
94% of cap dollars"*) and why what is missing should not change the answer.

Falls short: a sample that appears only as a count in a table caption; a restriction with no reason;
a count with no unit.

### N5. Identification is argued in words

For each estimate that selection, circularity, or look-ahead could bias, the text names the concern,
describes the experiment that would rule it out, says why that experiment is unavailable, and argues
from evidence (the data, the CBA, how clubs behave) either that the data come close to it or in which
direction the bias runs. The same goes for each assumption a method needs: it is stated, and checked
against outside evidence where any exists (a rate compared with a published benchmark, a behaviour the
assumption rules out shown not to occur in the data).

Falls short: a potential bias the reader can see that the text never addresses; a concern dismissed by
assertion.

### N6. Linked prose, one point per paragraph

- Each paragraph makes one point, opens with it, and supports it in sentences joined by transitions
  (*however*, *thus*, *on the other hand*, *therefore*, *as a result*).
- Figures in the text are rounded and interpreted; the full precision lives in the tables. A p-value is
  reported only where a conclusion turns on it.
- No paragraph packs several findings, each with its test and p-value, into consecutive short sentences;
  several tested figures go in a table.

Falls short: a paragraph of short declarative sentences, each carrying its own figure; a paragraph with
two or more points; a figure with no interpretation.

### N7. Expectation and the raw pattern before the regression

- Before any estimate, say what is expected and why: the economics or the hockey that predicts a sign or
  a size (*"a club rarely scratches its best players, so quality should raise the games share"*).
- Show the plain pattern in the data first (a comparison of means, a count, a figure), then the
  regression that conditions on the other factors.
- After the result, say whether the expectation held. A surprise is named as a surprise and given its
  most likely explanation, labelled as a possibility where it is not tested.

Falls short: a regression whose results arrive with no prior expectation to judge them against; an
estimate shown before the reader has seen the simple pattern it refines; a surprising sign passed over.

---

## Pass 1: Structure, Logic, and Evidence

Build the logical skeleton before writing prose. Polished sentences cannot rescue a paragraph with no job.
A document that scores well on sentence-level checks can still be an info dump if it never tells the
reader why each step exists.

### 1.1 The story spine

Outline any section as one-sentence bullets before drafting. If a step's "why" is empty, find the reason
before writing.

**For a method or model component:**
1. **The problem.** What must be estimated, and why it cannot be observed directly.
2. **The idea.** The approach in one sentence, and why it is a sensible way to solve the problem.
3. **The steps, in execution order.** For each step, state:
   - **what** it does in plain words, followed by the formula;
   - **why** it is needed (the problem the previous step left open);
   - **what else was tried and how much it matters** (the test result and its number);
   - **the take-away** (one sentence the reader should keep).
4. **The result.** One worked example on a real case, end to end, with numbers the reader can check.
5. **The limits.** What the method cannot do, and where the work stops. Each limit is stated where it arises
   (N2); here the main ones are recalled in a sentence or two.

**For a judgement call** (a weight, cutoff, or window): N2's five parts, with the risk it guards against as
its reason, plus what the value chosen means in practice and the take-away. An untested value is said to be
untested.

**Write what you say.** Thomas explains a step more clearly aloud than the first drafts did on paper.
Where a meeting transcript or his own explanation exists, start from it and edit it into prose.

### 1.2 Paragraph rules

- **One job per paragraph** (N6). If the reader's one-line take-away cannot be written, merge or cut the
  paragraph.
- **Principle before example.** State the general rule first. Keep an example only when it carries
  something the principle cannot (such as a worked number).
- **Basics before special cases.** Establish the main path before discussing edge cases or exceptions.
- **Nothing argued before it is introduced.** A reason that rests on a later section is moved after it.
- **No "mic dropping."** Never end a paragraph with a standalone fact or number without explaining why
  it matters.
- **Call rejected options rejected first.** Mention a tested alternative only where a reader would wonder about
  it; the default is to cut it, and a choice whose answer is obvious from the setup is not mentioned. Signal that
  an alternative was tested and rejected *before* describing it, so the reader never mistakes it for part of the
  adopted model.
- **Explicitly introduce uniform examples.** If one case (for example, a D+2 prospect) is the running
  example across tables or text, state that up front.
- **Anti-template rule.** Never stamp the same sentence frame across consecutive subsections (for
  example, repeating *"The options were X or Y. Y was adopted..."*). Vary how decisions are introduced:
  lead with the problem, the data, or the rule itself. The hand-off at a section's opening (N1) is the
  exception: its job recurs at every join, though its wording should not.
- **Cut repeats.** When two paragraphs say the same thing, keep the shorter one. A cross-reference to another
  model (*"the same WAR used in the player model"*, *"the same approach"*) is made once, where it first matters,
  and not repeated as a reminder.
- **Each sentence where it does its job.** A sentence that gives the reason for a choice sits in the paragraph
  that makes the choice. *"Club control unfolds over roughly nine seasons, so measuring a draft pick's realized
  value requires drafts whose club control can be observed in full"* is the reason the sample ends in 2017; in
  the data-sources paragraph it explains nothing.
- **Each detail where its context is.** An opening section introduces the concept, why it matters, and how it
  works in general; a detail that only a later section explains goes to that section. A measure, its data
  source, and its figure go where the variable enters the model, and nothing earlier names them. A data
  paragraph says what the data tell before naming where they come from.

### 1.3 Evidence and econometric standards

- **Formulas.** Each symbol is defined once, with *"is"* ("C is his cap hit", never "and C his cap hit"),
  and one real number is walked through each formula (N3 for a regression's equation).
- **Write every value formula in full.** Each season's value and cost in that season's dollars, divided
  by (1.03)^k, the same way for each model; then say in one line where cap growth and discounting cancel.
  Never present the cancelled cap-share sum as the formula.
- **Show the model each time it grows.** Display the updated equation each time a variable or term is
  added, not just once at the end. Every term discussed in the text appears in the equation.
- **Explain regressions by what they compare.** State what is compared with what, not the specification
  (the coefficient's meaning, with one worked number, is N3's walk-through). Where a quadratic term bends a
  curve, state where the curve turns.
- **Dummy variables and interaction terms.** Name the set of dummy variables and its groups, say that
  exactly one is 1 for each row, and say that interacting it with a term gives that term a separate,
  estimated coefficient in each group.
- **Statistical significance.** Report p-values cleanly (the test defined once in a table note). Write
  *"statistically significant at the 5% level (p = 0.03)"*, never *"reliable."* A p-value from redraws is
  reported alone, the redraws defined once in a caption, never beside the redraw count that makes it. Say
  what each p-value tests against (no effect, or the current model). An
  adopted term with p above 0.05 needs a stated reason or a test of dropping it.
- **No claim without its proof.** A claim the document does not show (a figure or a table) is cut or
  shown.
- **A procedure repeated for another group goes in a table.** When a section applies steps already explained to a second
  group (goaltenders after skaters), a table sets each step beside the first group's version, and the text covers only the
  steps that differ and why. The second group uses the first group's names for the same measures (*"trailing WAR"* in both).
- **Tables and figures.** Bold every tie at the precision shown. Draw cumulative shares as a share of
  the whole group so the never-reached share is visible. Name a table's baseline by its terms in the title,
  the row, and the column, never by a shorthand.
- **References.** Cite peer-reviewed sources for non-standard econometric methods. Never invent a
  citation; write `[ref needed]` if a source must be verified. Name each data source with who it is and
  why it is credible. Cite in the economics form: the author and year in the text (*"Skogstad (2021)"*,
  *"Skogstad and Petrunia (2019)"*), with the full reference in a list at the end. A website, database, or
  model without a paper is cited the same way, by its author or publisher and the year of the version used.
- **Cite each outside fact where it is stated.** A CBA rule (with its section, *"(CBA Section 10.1)"*), a
  trade's details, a draft position, the season a data series begins, and an outside model's output each carry
  their citation in the sentence that states them, however well known they are in hockey. A source cited in the
  data paragraph is cited again where a later sentence leans on one of its facts. A citation not yet confirmed
  is written `[ref needed]`, never guessed (the CBA's year and edition included).
- **Define every term at first use, the introduction and the roadmap included.** A term used in the roadmap
  (*"star"*) is defined there, in a clause, even when a later section defines it in full. The glossary helps a
  reader who skips ahead; it never excuses an undefined term in the text. A coined term is announced as a name:
  *"The probability that a draft position produces a star is referred to as its star probability."* A pointer
  to a definition that is not there (*"as the league's rules define them"*) is cut or replaced by the rule.
- **A definition covers every case the document values.** Test each definition, and each step of a roadmap, on the least
  typical case before keeping it: *"the seasons left on his contract"* leaves out restricted free agents, whose clubs hold
  their rights afterwards; *"the seasons in which a club holds his rights"* covers both. An estimated quantity is called
  an estimate where it is defined (*"an estimate of what clubs would pay"*, not *"what clubs pay"*).
- **Say whether each figure comes from the data or the model.** *"Close to the 5.9% who did"* leaves the reader
  unsure whether 5.9% is observed or predicted; write *"close to the 5.9% observed in the data"*, or *"implied by
  the model"*, wherever the two are compared.
- **Say what a measure means before how it is built.** Describe a measure first by what it compares in hockey
  terms, then by its construction.
- **Say what each transformation does to the number.** A division, a restatement, or a discount is explained by
  its effect, in plain words, before or beside its name: *"Dividing each season by its own salary cap does two
  things: it states the season as a share of the salary cap, and it discounts it at the rate the salary cap
  grew, in place of the player model's assumed 3% annual discount rate."*

---

## Pass 2: Voice, Clarity, and AI-Trope Removal

### 2.1 Register and academic terminology

- **No first person, singular or plural.** Do not use *"I"*, *"me"*, *"my"*, *"we"*, *"us"*, or *"our"* in academic writing. Use impersonal
  constructions (*"A separate value was chosen..."*, *"The model estimates..."*, *"Each prospect's
  remaining NPV is regressed on..."*).
- **No personification.** A model, forecast, regression, discount, or market value does not act, know,
  ask, see, read, learn, or treat. Say what is done to what: *"A cap hit is in fixed dollars, so on the
  cost side discounting is present,"* never *"on the cost side only the discount acts."* A section does not act
  either: the roadmap names each step and puts its section in parentheses (*"First (Section 1), each draft pick
  is linked to the player selected with it"*), never *"Section 1 links ..."*.
- **No contractions.** Write *"do not"*, *"cannot"*, *"it is"*.
- **No personality injection.** Do not add humour, tangents, or casual commentary to sound human.
  Precision and directness are the voice.
- **Use standard Master's-level econometric terminology.** Plain English applies to sentence structure,
  *not* to turning technical terms into folk English. Define each term once, at first use:
  - Write **dummy variable** (or **indicator variable**), never *"yes-or-no input."*
  - Write **interaction term**, never *"a slope for defencemen."*
  - Write **regression**, never *"the fit."*
  - Write **RMSE** (root mean squared error); on seasons the estimation did not use, **out-of-sample
    RMSE**, used only as N3 allows. Never *"held-out error."*
  - Name variables accurately (for example, *"year-over-year change"*, not *"trend"*, if it only
    measures two consecutive seasons).
  - Write **z-score**, never only the arithmetic behind it. *"Equal weight"* says in what (*"in the distance between two players"*).
  - Name a coined label by its technical name (a kernel's **bandwidth**, not *"yardstick"*).

### 2.2 Full-sentence flow (anti-"caveman talk")

Do not over-compress prose into telegraphic fragments.

- **Every sentence requires a clear grammatical subject and a main verb.** Never drop subjects or leave
  verbs hanging without a subject.
- **No staccato openers.** Avoid abrupt, choppy, one-clause fragments as opening sentences.
- **Active voice where the actor matters.** "The model fits the curve on seasons before the valuation
  date." Use the passive when the actor does not matter, and for the impersonal register in 2.1.
- **Inanimate possessives.** Prefer a natural noun compound where one exists (*"forecast error"*,
  *"contract length"*, *"pick value"*) over a forced possessive (*"the forecast's error"*). Keep the
  possessive when the compound would be ambiguous or a stack of four or more nouns, and for people
  (*"Pacioretty's contract"*).
- **One fact per sentence, and rarely more than 30 words.** A sentence that joins two separate facts (a data
  source and a modelling rule; a setup and its caveat; a cause and its consequence) is split, and the second
  sentence opens on its connector (*"Therefore,"*, *"As a result,"*, *"Accordingly,"*, *"However,"*). A sentence
  whose clauses are chained by *", so"*, a semicolon, or three or more commas is the usual candidate. The
  mechanical check (2.6) lists every sentence over 30 words; each is split or kept on purpose. Never cram a
  decision, a p-value, a sample size, and a bootstrap definition into one comma-spliced sentence: split it, or
  move the technical definition to a table note.
- **Never drop the noun.** A percentage says what it is a percentage of once in each sentence, and a second figure in the same comparison can then
  leave it out (*"the average cap hit is 4.6% of the salary cap for defencemen and 2.8% for forwards"*). A sentence with no noun at all for its figures
  (*"defencemen average 4.6% and forwards 2.8%"*) is wrong. A sentence also does not lean on *"it"*, *"them"*, *"the two"*, *"the second"*, *"that of"*,
  or a bare possessive (*"partway through his"*) where the noun is a sentence away: repeat the noun. A draft is cut by removing a point, never by removing
  its nouns.
- **Do not shorten past clarity.** The goal is a sentence the reader cannot misread, not the shortest one.

### 2.3 Hard bans and mandatory swaps

The mechanical check (2.6) lists each of these; clear them all before handing a draft over.

- **No deferred explanations.** Never use a later section to excuse a gap here (*"The terminal value is
  explained in Section 4"* when the reader needs it now). Define terms where they first appear. The
  roadmap, the section openings, and the outline of a procedure that N1 requires are not deferred
  explanations: they are required.
- **Zero dev-log leakage.** Never include script filenames (`forecast_term_audit.py`), internal run or
  audit dates, manual data-hygiene checks (for example, *"Ages are complete for goaltenders"*), or
  database export trivia. Write for an academic reader, not for the developer.
- **No earlier versions of the model.** Defend each parameter of the model as it exists. A tested
  alternative may stay, briefly; a superseded version, or anything no longer in the model, is not
  mentioned.
- **Ban `"against"` for numerical comparisons.** Never write *"1.1506 against 1.1525."* Use *"compared
  with"*, *"versus"*, or state the change (*"lowered RMSE from 1.1525 to 1.1506"*).
- **Ban `"if he plays"`.** Remove all instances of *"Forecasted WAR if he plays"* or *"if he plays at all."*
- **No sentence starts with `"And"`.** Use a transition (*"Moreover,"*, *"In addition,"*).
- **No defining by negation.** Define concepts by what they *are*, not what they *are not* (cut *"A draft
  pick has no contract and no player yet"*).
- **Periods over colons for independent clauses.** Do not use a colon to join two complete sentences
  when a period is cleaner. Use *"X, which is Y"* for inline definitions. A colon still introduces a list.
- **Zero em dashes.** Use commas, periods, or parentheses instead.
- **No circular reasons.** The reason for a choice is what makes it right, never that the model makes it.
- **No circular definitions.** A definition states the rule and never repeats the term's own words (*"the valuation season, the season
  in which he is valued"* defines nothing; the dates that decide which season it is do).
- **Be exact with numbers and outcomes.** Write *"-0.5 WAR"* instead of *"0.50 below replacement."*
  Distinguish *"counts as zero"* from *"is excluded / not counted."* Avoid vague shorthand like
  *"zeroing 44% of players."* Name the measure and its unit each time a figure appears (its interpretation is
  N6).

### 2.4 Verified voice habits

- **Oxford comma, always**, in every list of three or more.
- **Cut intensifiers:** remove *"at all"*, *"badly"*, *"genuinely"*, *"deliberately"*, and *"itself"*
  whenever the sentence is true without them.
- **Cut contrastive `"not X"` tags** (*"estimated, not assumed"* becomes *"estimated"*) unless the
  contrast does essential identification work.
- **Semicolon plus connector:** use `"; however,"` and `"; for example,"` to join two closely tied
  clauses. Never use a semicolon to string separate ideas together.
- **Comma-wrap mid-sentence `"therefore"`:** *"is, therefore, aged."*
- **Scope `"each"` properly:** use *"each"* for members of a set treated one at a time, not as a blind
  replacement for *"all"* or plural nouns (*"in all 20 repeats"*, not *"in each of 20 repeats"*).
- **Restart rather than extend:** *"...arrives. This is estimated from..."* over a trailing participle.
- **Keep hedges at their exact strength.** Collapse stacked hedges (*"could potentially possibly"*
  becomes *"may"*), but never upgrade *"may"* to *"does,"* and never remove the last hedge.
- **Heading capitalization:** top-level numbered sections use **Title Case** (`1. Expected Net Present
  Value`); all sub-headings below that use **sentence case** (`The discount rate`). No *"Decision:"*
  headings; name the topic.
- **Inline-header lists:** plain text (not bold), followed by a period (not a colon), carrying
  substantive analytical content.
- **One term per concept.** Never rotate synonyms (for example, *"comparables"* / *"similar players"* /
  *"matches"* / *"the pool"*). Spell out full proper names (*"the Game Value metric"*, *"salary cap
  ceiling"*). Name a model version by its terms (*"linear and squared production"*), never by its shape
  (*"the full curve"*). Where a claim covers a subgroup, use the subgroup's term (*"skaters"*, when goaltenders
  are left out), even beside sentences about all *"players"*.
- **The precise verb over the spoken one.** *"Selected"* (not *"taken"*), *"declines"* (not *"falls"*),
  *"distributed"* (not *"spread"*), *"held constant"* (not *"carried forward"*), *"has the option to retain"* (not *"can keep"*), *"summed"* (not *"added up"*), *"accounted for"* or *"generated"* (not
  *"delivered"*, when it repeats), *"the amounts clubs paid"* (not *"what clubs paid"*), *"are taken from"* or *"are
  obtained from"* (not *"come from"*) for data. Precise is not longer: *"prior to"*, *"utilize"*, and *"in order
  to"* stay out, and the AI checklist (2.5) still applies.
- **Tense.** The present for what the model and the document do (*"Each season is stated as a share of the
  salary cap"*); the past for what happened (drafts, trades, careers) and for the steps taken to build the sample
  (*"Six players who died before their club control ended were excluded"*).
- **Scope each quantifier.** A claim about some members of a group says so: *"some players become eligible
  later in the model than they would in practice"*, not *"players are eligible later than they should be"*.
- **Number parallel items to match their table.** A list of specifications or groups in the text uses the
  numbers its table uses, all the way through; a list that starts numbering and stops is a run-on.
- **A rewording keeps its facts.** After any sentence is reworded, by anyone, each fact in it is checked again
  against the code. A smoother sentence that changes a fact is wrong: *"the value each drafted player provided
  to the club that selected him"* misstates an NPV that counts every season of club control, including those
  after his rights were traded.

### 2.5 Standard AI checklist (always remove)

- **AI vocabulary:** *actually, additionally, crucial, delve, emphasizing, enhance, fostering, interplay,
  intricate, key (adj.), landscape (abstract), pivotal, showcase, tapestry, testament, underscore (verb),
  vibrant.*
- **Copula avoidance:** replace *"serves as"*, *"boasts"*, *"features"* with *"is"*, *"are"*, *"has."*
- **Superficial `-ing` tack-ons:** cut trailing *"...ensuring..."*, *"...highlighting..."*,
  *"...reflecting..."* phrases.
- **Negative parallelisms:** rewrite *"It is not just X; it is Y"* as a direct statement.
- **Filler phrases:** *"in order to"* becomes *"to"*; *"due to the fact that"* becomes *"because"*; *"at
  this point in time"* becomes *"now."*
- **Vague attributions and promotional language:** name the source or cut the claim.
- **Generic closings:** never end with *"Summary:"*, *"In conclusion:"*, or generic positive wrap-ups.

### 2.6 The mechanical check

Two scripts run on every draft. Their output is a list to read, not a score to drive to zero; neither
can see structure.

- **The banned-pattern check.** In the xNPV repository, `python 25_TESTS/doc_check.py FILE` (a .docx or
  a text file; a copy is in this skill's `scripts/`). It lists each hit of the hard bans in 2.3, the
  project vocabulary, first person, contractions, personification, and the AI checklist, with its
  paragraph and context. BAN rules are cleared before a draft is handed over; LOOK rules (a colon, a
  section number, "trend", a sentence over 30 words) are read and decided one by one. Both document builders run it on the file
  they write.
- **The clarity linter.** `python scripts/ste-lint.py --disable semicolon draft.md` (adapted from the
  ASD-STE100 skill, MIT, see `scripts/LICENSE-ste-lint`). It flags long sentences, phrasal verbs, nouns
  made from verbs, synonym rotation, and passives. Always disable its semicolon rule, which conflicts
  with 2.4.

---

## Project-Specific Rules (xNPV Thesis)

- **Read the code first.** Describe each mechanism from the script that runs it, not from memory or old
  explainers, and never an "equivalent" specification: the method the code implements. Label a column or a
  date by what the code puts there.
- **Reader-facing documents stand alone.** Never mention the supervisor, meetings, or prior feedback
  rounds.
- **Values.** An asset's value at a valuation date is its expected net present value (xNPV); a drafted
  player's played career is its net present value (NPV), and a prospect's outcome his remaining NPV; one
  season's value less its cost is its net value. Never *"surplus value."* Values are stated as a share of
  the salary cap.
- **Standard terms** (one term per concept, 2.4): `D` (draft season), `D+1` (seasons are numbered from the
  draft, never from zero, and a measure says once which seasons it reads), *draft position* (never *"the
  slot"*), *star value*, *star probability*, *NHLe*, *terminal value* (the value of the control seasons),
  *performance* (never *"play"*; a forecast of it is *forecasted performance*), *most recent season* (never
  *"last"*), the *market value regression* and the *market value* it gives (never *"the price line"* or
  *"market price"*; code names keep `price_line`), and *RMSE*.
- **Structure from the method flow chart.** Each write-up chunk takes its sections from Thomas's method flow
  chart (`xNPV_All_Files/0 Method Flow.pdf`): one section per box, titled after it, and a roadmap giving the
  same steps in the same order.
- **Hockey sanity check:** verify every number and claim against hockey reality (who reaches the NHL,
  when, and at what age). A figure that looks wrong to Thomas is wrong until shown otherwise.
- **Recount enumerated lists:** verify that *"four decisions"* lists four items. Count before writing
  *"all"*, *"every"*, or *"none."*
- **Simplified walkthroughs drop no step** of the pipeline; discounting is the step that has gone missing
  before.
- **Thomas edits the Word file himself.** When a document is built by a script, carry each of his edits
  into the builder before rebuilding, and keep his commented copy in git. Tracked changes and replies to his
  comments go in the main file, never a separate suggested-edits copy. His notes, sorted into themes, are in
  `40_DOCS/Valuing_Prospects_Feedback.md` (run the checks at its end) and `40_DOCS/Valuing_Players_Feedback.md`.
- **Fewer moving parts.** An added term, parameter, or version is a decision for Thomas, never a side
  effect of a rewrite.
- **A note that comes back twice was answered wrongly in kind.** Change the approach, not the wording;
  offer rewrite options in chat instead of a third guess.

---

## Worked Rewrites

**A. Fixed comparables.** The original:

> The original similarity weights remain fixed as the projection moves forward. At each later age, the
> model uses the subsequent changes observed for those same comparable players. It does not update the
> match using the target player's future performance.

Each sentence is true, and the reader is never told why any of it matters. The rewrite, built from
Thomas's spoken explanation and checked against the code:

> The comparable players and their weights are chosen once, from seasons the player has played. Each
> later year of the projection uses the change those same players made from that age to the next.
> Choosing a new group each year would mean matching historical players to a version of the player that
> the projection invented the year before, so each round would build on the last round's guess. Holding
> the group fixed keeps each step tied to real players at the same age. The cost is that the group thins
> out at older ages; the league-wide average change for the position and age, therefore, carries more of
> the estimate.

**B. A judgement call defended.** The original:

> The broader average receives a fixed weight of ten. The comparable side receives the sum of the
> individual similarity weights.

The rewrite:

> A small or poorly matched group of comparables could produce an extreme estimate on its own. To guard
> against that, the comparables' average is mixed with the league average for the same position and age,
> which counts as ten extra comparables, each an exact match. When the comparables are many and close,
> their weights sum well above ten and they dominate; when they are few or distant, the league average
> takes over. Ten was tested as a judgement call: any value from 0.01 to 20 changes forecast RMSE by less
> than 0.06%.

---

## Process

1. **For a small edit** (a sentence or a paragraph), make the edit with Pass 2 in mind.
2. **For a section or a document:**
   1. Read the code first.
   2. Write the story spine (1.1), and agree three to five take-aways with Thomas. The spine is the N1
      chain: the problem of the whole, then for each section the question it answers, what it settles,
      and the question that leaves for the next.
   3. Draft from the spine, with Pass 2 in mind from the start.
   4. Attach the evidence (1.3).
   5. Run the mechanical check (2.6); clear every BAN hit and decide every LOOK hit.
   6. Read the draft back once and fix what still tags it as AI-written, or as not Thomas's.
   7. Run the section review procedure on every section.
   8. Run the final checklist on every sentence, caption, and table.
   9. For a rebuilt document, count its words against the last version and justify each addition.

## Final Pre-Delivery Checklist

- [ ] **Facts match the code** and the records that apply today.
- [ ] **No first person** (*"I"*, *"me"*, *"my"*, *"we"*, *"us"*, *"our"*) and no personification anywhere in academic text.
- [ ] **The section review procedure run on every section**, so N1 to N7 are met in each and no leftover of a
      structural change remains.
- [ ] **Citations** in the form Author (year), data sources included, with a reference list.
- [ ] **No deferred explanations** (a later section used to excuse a gap here).
- [ ] **No dev-log leakage** (zero script filenames, internal audit dates, or data-hygiene trivia) and no
      earlier versions of the model.
- [ ] **Standard econometric terms used** (*dummy variable*, *interaction term*, *regression*, *RMSE*;
      zero *"held-out error"*).
- [ ] **Hard bans cleared:** zero *"against"* for numerical comparisons, zero *"if he plays"*, zero
      sentences starting with *"And"*, zero em dashes, zero contractions.
- [ ] **The mechanical check is run** and its BAN list is empty.
- [ ] **Full-sentence flow:** every sentence has a clear subject, main verb, and transition; no staccato
      openers or "mic drops."
- [ ] **No copy-paste templates** repeated across consecutive subsections; forced inanimate `'s` cleaned up.
- [ ] **Sentences:** every sentence over 30 words read and split or kept on purpose; one fact per sentence.
- [ ] **Outside facts cited where stated** (CBA rules with their section, trades, draft positions, data start
      dates, outside models); every term defined at first use, roadmap included; both ends of every window
      explained (N2); each figure labelled as data or model; each transformation explained by its effect.
- [ ] **Tense** present for the method, past for history and sample construction; quantifiers scoped; parallel
      lists numbered as their tables; every reworded sentence's facts rechecked.
- [ ] **Equations and evidence:** updated equation shown each time a term is added, written in full with
      discounting; one worked number per formula; rejected options labeled rejected before description;
      ties bolded; each p-value says what it tests against.
