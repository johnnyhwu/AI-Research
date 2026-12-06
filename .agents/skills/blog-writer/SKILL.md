---
name: blog-writer
description: Use this skill whenever you need to write or revise article.md for a topic directory in this repo's blog-writing pipeline (Step 2 -- Writer + Reviewers), triggered by phrases like "開始產生 blog", "generate the blog/post for <dir>", "write the article for <dir>", or "幫 <dir> 寫文章". Transforms a topic directory's discussion notes (never the source PDF, never any image) plus its image-manifest.json's text fields (id/caption/page/type/nearby_text only) into an exhaustive, deeply understandable, logically fluent, platform-neutral article.md in Traditional Chinese (Taiwan usage) that serves as the highest-quality upstream source for downstream bilingual Hugo publishing. Runs a structured 4-stage workflow: Knowledge Inventory & Pedagogical Blueprint, Narrative-First Drafting, Mechanical Verification, and High-Signal Dual Review (Fidelity Auditor + Cold-Reader Comprehension Editor). Self-contained with references/ and scripts/.
---

# Blog Writer (Step 2: Writer + Reviewers)

This skill is the complete, self-contained spec for Step 2 of the `AI-Research`
pipeline (see repo `AGENTS.md`).

## Core Mission

Turn the author's raw paper discussion notes (`note.md` / chatlog) into an
`article.md` that achieves **both**:

1. **Zero-loss depth (巨細靡遺)**: Every mechanism, formula, number, worked
   example, caveat, limitation, and valuable aside in the notes has a clear
   home. Nothing substantive is quietly dropped.
2. **Effortless comprehension (極度好懂)**: A reader who has never seen the
   paper can read straight from top to bottom without jumping back and forth,
   grasping the intuition *before* the math, seeing concrete numbers/examples
   right alongside abstract ideas, and understanding why every figure and table
   is there.

**The #1 anti-pattern to break:** Never mirror the notes' Q&A format or dump
explanations into a `## 概念詳解` / `【概念 1】` warehouse at the end. Dissolve
those explanations directly into the narrative at the exact moment the reader
needs them (see `references/writer-reviewer-spec.md`).

## Hard Rules (Non-Negotiable)

1. **Never read the source PDF or open any image.** Your only sources of fact
   are the notes file and the `id` / `caption` / `page` / `type` / `nearby_text`
   fields of `image-manifest.json` (plus the PDF *filename* to derive an arXiv
   ID if the notes omit the link). If Step 1 ran earlier in the same session,
   never leak remembered details from `dump_blocks.py` or visual-check logs
   into prose, alt text, or captions.
2. **Traditional Chinese, Taiwan usage (台灣繁體中文)** throughout — headings,
   prose, alt text, and visible captions. The sole exception is each
   `figure-map` entry's `references_manifest_caption`, copied verbatim from the
   manifest.
3. **Human Taiwanese engineer voice** (`references/writing-style.md`): write
   directly in Chinese, never translate from an English draft.
4. **Zero prior knowledge assumed.** Explain terms, metrics, and mechanisms
   before or when they first appear — grounded in what the notes say, without
   inventing paper facts.
5. **Honest epistemic boundaries.** Preserve the distinction between paper
   facts, author inferences, illustrative (made-up) examples, and gaps the
   paper leaves unanswered — woven naturally into prose rather than stamped
   mechanically onto every sentence.
6. **Only embed figures and tables the notes mention.** An unmentioned manifest
   entry stays out of the article, no matter how nice its caption looks.

## Inputs & Fallback

In `<dir>/`:
- Notes/chatlog file (`.html` visual study note, or legacy `.md`, `.txt`, `.json` — detect by what's present).
- `assets/image-manifest.json` (read only `id`, `caption`, `page`, `type`,
  `nearby_text`, and `source_pdf`).

### Visual HTML Notes Mode (Decomposition + Diagram Convergence)

When the input note is a standalone `.html` study note:
1. **Extract conceptual SVGs first**: run
   ```bash
   uv run python .agents/skills/blog-writer/scripts/extract_html_svgs.py <dir>/<note>.html <dir>/assets/diagrams
   ```
   This saves standalone desktop/mobile pure-vector SVGs into `<dir>/assets/diagrams/` and harmonizes brand colors.
2. **Decompose to clean Markdown (`article.md`) with zero information loss**:
   - Preserve every mechanism, formula (as standard LaTeX), table, KPI number, worked example, caveat, and epistemic boundary (`原文未說明` / `推論`).
   - Do **not** copy raw HTML layout wrappers (`<div class="callout">`, Tailwind classes, `<style>`, `<script>`) into `article.md`; convert callouts to blockquotes, tables to Markdown tables, and inline SVGs to `![caption](assets/diagrams/<desktop-file>.svg)`.
3. **Diagram Convergence (圖表合流)**:
   - Keep the extracted conceptual/architecture SVGs for explaining *how the method works*.
   - Cross-reference `assets/image-manifest.json` (text fields only, never open the PDF) and embed the key empirical paper figures using their manifest IDs (`![caption](img-NNN)` + matching `figure-map` entries) rather than raw file paths, while keeping conceptual diagrams as `![caption](assets/diagrams/<desktop-file>.svg)`.
4. **Move to `done/unpublished/<TopicDir>`**, rewrite `assets/image-manifest.json` bucket prefixes, and run `verify_manifest.py` (exit 0).

**No manifest but a source PDF exists:** stop and run Step 1
(`pdf-figure-table-parser`) in a dedicated subagent first.

**No PDF, or Step 1 extracted nothing usable:** describe visuals in prose
(never invent an `img-NNN` id), end with an empty ```` ```figure-map\n[]\n``` ````,
and put this exact comment on line 1:
`<!-- NO-MANIFEST: figures referenced descriptively; Step 3 must match manually -->`.
Report which case applied.

### Cross-Paper Synthesis Mode (`wiki-sources.md` + `notes.md`)

When `<dir>/` contains `wiki-sources.md` (cross-paper synthesis assembled from
`datasciocean-concept-wiki`, no source PDF):
- **Primary fact source**: treat `wiki-sources.md` as the primary factual anchor
  (pass it to both reviewers and `coverage_check.py`), and `notes.md` as the
  angle/structure brief. Ignore wiki card slugs and pipeline metadata
  (`front matter`, `synthesis: true`, commit hashes) in coverage reports.
- **Line 1 marker**: use
  `<!-- SYNTHESIS-ARTICLE: no PDF figures; generated from concept-wiki synthesis -->`
  and end with an empty ```` ```figure-map\n[]\n``` ```` (verified by
  `verify_article.py` without `--manifest`).
- **Source line**: list the synthesized site articles in one line:
  `**來源**：DataSci Ocean 跨論文綜述，事實與數據取自站內 N 篇深度解讀：[標題1](url1)、[標題2](url2)…`
- **Narrative spine**: organize by **engineering problem → decision framework →
  approaches ordered by risk/trade-off → hidden traps & boundaries → actionable
  checklist → `## 結論`** (with a `### 延伸閱讀` table inside `## 結論` if
  needed, keeping `## 結論` as the final `##`). Evidence from one paper may
  appear in multiple sections where relevant, without re-explaining the same
  concept twice.
- **Moving the folder**: if the new topic directory is not yet tracked by git,
  use plain `mv` (not `git mv`) to move it to `done/unpublished/<TopicDir>/`,
  and skip `verify_manifest.py`.

## 4-Stage Workflow

### Stage 0: Knowledge Inventory & Pedagogical Blueprint (Before Writing)

Read the entire notes file in full, plus the manifest's text fields. Before
drafting a single paragraph, design the article's architecture:

1. **Shortlist visuals** (Rule 6): list every figure/table explicitly mentioned
   in the notes and match each to its manifest `id` by **caption content**
   (never assume numbers align). Flag any `[embedded content: ...]` or missing
   diagrams from the notes: reconstruct only what the notes explicitly describe
   elsewhere — never guess missing cell values, panel counts, or layouts — and
   record them for PR Notes.
2. **Dissolve Q&A and concept-appendix structures**: if the notes contain
   `[Q1]..[Qn]` sections or a `【概念 1】..【概念 N】` lookup appendix, map each
   item to the exact body section where that concept first arises.
   - Concept explanations that clarify *this paper's* mechanism, math, or
     training setup → **fold inline** into that mechanism's section.
   - Genuinely paper-independent engineering principles (e.g., general lessons
     about loss design, evaluation protocols, or agent architecture that stand
     on their own) → group into one crisp `##` section near the end (e.g.,
     `## 脫離這篇論文也成立的工程原則`), with sub-topics at `###`.
3. **Design a linear Narrative Spine** (not note order):
   - `# <Clear, concrete title>`
   - Source line (for papers): `**來源**：[<paper title>](https://arxiv.org/abs/<id>)（<institutions>，<year/month>）`
   - `## 前言` (concise orientation: problem, core insight, reading map)
   - Core story movement: **Problem & Pain → Core Idea (Big Picture) → Deep Dive into Mechanism → Experiments & Critical Reading → Limitations & Open Questions → Reusable Engineering Takeaways (if present in notes)**
   - `## 結論` (short, sharp recap — always the last `##` before `figure-map`)
   - Trailing ```` ```figure-map ```` block.

### Stage 1: Narrative-First Exhaustive Drafting

Write the full draft following `references/writer-reviewer-spec.md`,
`references/writing-style.md`, and `references/figure-map-schema.md`:

- **Use the Four-Beat Teaching Rhythm** for every non-trivial mechanism:
  1. *Motivation*: what problem forces this design?
  2. *Intuition*: plain-language mental model before symbols.
  3. *Exact mechanism*: full technical detail and LaTeX formulas (never raw
     symbols in prose/tables; never `$$...$$` inside list items).
  4. *Concrete grounding*: worked numerical example or concrete scenario right
     there, plus guided reading of any supporting figure/table.
- **Keep one authoritative home per concept**: never explain the same point in
  full twice, and avoid forcing readers to jump forward/backward. When a rare
  cross-reference is genuinely helpful, use exact heading syntax `〈heading〉`,
  never relative words (`上一節` / `下一節`).
- **Integrate visuals actively**: set up *what question* each figure/table
  answers before embedding it, and unpack *how to read it* and *what stands
  out* right after. Never dump two visuals back-to-back with no commentary.
- **Verify derived arithmetic**: whenever the notes compute a derived number
  (difference, ratio, percentage, total, or unit conversion) from raw numbers
  in the notes, check the math yourself. Never alter raw paper numbers, but if
  a derived number has a clear arithmetic slip (e.g., `0.812 - 0.705` written
  as `.108` instead of `0.107`), use the mathematically correct value and note
  the correction in PR `## Notes`.
- **No Hugo front matter or shortcodes.** Pure, platform-neutral Markdown.

### Stage 2: Mechanical Self-Check

Run both scripts from the repo root using `uv run python`:

```bash
uv run python .agents/skills/blog-writer/scripts/verify_article.py <dir>/article.md --manifest <dir>/assets/image-manifest.json
uv run python .agents/skills/blog-writer/scripts/coverage_check.py <dir>/<notes> <dir>/article.md [--skip-heading 索引]
```

- Fix **every** error and warning from `verify_article.py`.
- Inspect every item reported by `coverage_check.py`: either integrate it into
  the article or record a one-line reason why it was intentionally omitted
  (e.g., reworded as Chinese units, note-taking meta-commentary). Save the
  coverage output to a scratch file for Reviewer B.

### Stage 3: High-Signal Dual Review

Launch two independent, fresh subagents (zero shared conversation history) with
**file paths only** — never paste the article or notes into a prompt. Use the
exact prompts in `references/reviewer-prompts.md`.

- **Phase 1 — Reviewer B (Fidelity & Zero-Loss Auditor), up to 3 rounds.**
  - Round 1 reads: `<notes>`, `<article.md>`, and `<coverage.txt>`.
  - Guards completeness, factual accuracy, and honest epistemic boundaries —
    while explicitly welcoming narrative restructuring, inline concept folding,
    and plain-language teaching bridges grounded in the notes.
  - Stops on `FIDELITY_APPROVED_NO_CHANGES`.
- **Phase 2 — Reviewer A (Cold-Reader Comprehension & Craft Editor), up to 3
  rounds** (a brand-new subagent).
  - Round 1 reads: `<article.md>` **only** (never notes, PDF, or manifest).
  - Evaluates pure human comprehension: linear flow without jumping, intuition
    before math, concrete examples, guided visual reading, and natural
    Taiwanese engineering voice.
  - Stops on `REVIEW_APPROVED_NO_CHANGES`.
- **Final Fidelity Check** (only if edits for Reviewer A deleted or altered any
  fact, number, caveat, or example): generate one combined delta from the
  B-approved version to the final version and send it to Reviewer B. (Does not
  count against B's 3 rounds.)

**Delta workflow for Round 2+:** Before editing, copy `article.md` to
`<scratch>/article.r<N>.md`. After editing, write `<scratch>/responses.r<N>.md`
(one line per finding: `B3 fixed, see Change C`, or why kept, and where any
deleted content moved), then run:

```bash
uv run python .agents/skills/blog-writer/scripts/make_delta.py \
  <scratch>/article.r<N>.md <dir>/article.md \
  --out <scratch>/delta.r<N>.md \
  --responses <scratch>/responses.r<N>.md \
  --manifest <dir>/assets/image-manifest.json \
  [--notes <dir>/<notes>]
```

Resume the same reviewer subagent with the delta path. (If >30% of paragraphs
or any `##` heading changed, `make_delta.py` automatically marks
`FULL RE-READ NEEDED`.)

**Tie-breaking:** Reviewer B governs *what facts are true and complete*;
Reviewer A governs *how clearly and fluently they are organized and taught*.
When fixing a Reviewer A readability issue by adding an explanation, stay
strictly within what the notes support (or explicitly mark an illustrative
example).

**Early stop:** If a round leaves only minor mechanical tweaks, apply them and
stop instead of burning another round, and note it in PR Notes.

**Fallback if subagents are unavailable:** Perform each review yourself from a
fresh read of the files using the same prompts and stop tokens, and note the
deviation in your report.

### Final Verification

Re-run `verify_article.py` (omit `--manifest` only for `NO-MANIFEST` articles)
and confirm zero errors and zero unaddressed warnings.

## Definition of Done

- `article.md` passed both reviewers (or reached round limit), preserves the
  notes' full depth honestly, and reads smoothly from top to bottom without
  Q&A-log fragmentation.
- Every body image `src` is a valid manifest `id` mentioned in the notes (or
  the `NO-MANIFEST` fallback is used consistently), `figure-map` is valid and
  complete, and zero Hugo syntax is present. `verify_article.py` passes cleanly.
- Topic is moved to `done/unpublished/<TopicDir>/`, manifest paths are updated
  and verified with `verify_manifest.py`, and the PR is opened per `AGENTS.md`.
- PR `## Notes` lists: review rounds per reviewer (and any early stop),
  intentionally omitted coverage items with reasons, any arithmetic corrections
  to derived numbers in the notes, any reconstructed non-text elements from the
  notes, unreferenced manifest entries, and whether the paper lacked a source
  link.

## Files

```
blog-writer/
├── SKILL.md
├── references/
│   ├── writer-reviewer-spec.md   pedagogical architecture & quality bar
│   ├── writing-style.md          Taiwanese engineering voice, LaTeX & provenance
│   ├── figure-map-schema.md      visual integration rules + figure-map JSON schema
│   └── reviewer-prompts.md       Reviewer B & A prompts, delta & final-check templates
└── scripts/
    ├── verify_article.py         structural, formatting, LaTeX & anti-pattern checks
    ├── coverage_check.py         notes numbers/terms missing from article.md
    └── make_delta.py             paragraph-level delta generator for review round 2+
```
